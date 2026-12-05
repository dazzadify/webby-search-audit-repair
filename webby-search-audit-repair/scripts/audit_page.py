#!/usr/bin/env python3
"""Offline-only raw-HTML collector. No HTTP, rendering, scoring or site mutations."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
import json
import re
import sys
from urllib.parse import urljoin, urlparse


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_parts: list[str] = []
        self.headings: list[dict[str, str]] = []
        self.meta: list[dict[str, str]] = []
        self.links: list[dict[str, str]] = []
        self.images: list[dict[str, str]] = []
        self.canonicals: list[str] = []
        self.jsonld: list[str] = []
        self.text_parts: list[str] = []
        self._title = False
        self._heading: str | None = None
        self._heading_parts: list[str] = []
        self._jsonld = False
        self._jsonld_parts: list[str] = []
        self._ignored_depth = 0
        self._template_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {k.lower(): (v or "") for k, v in attrs}
        tag = tag.lower()
        if tag == "template":
            self._template_depth += 1
            return
        if self._template_depth:
            return
        if tag in {"script", "style", "noscript"}:
            self._ignored_depth += 1
        if tag == "title":
            self._title = True
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self._heading = tag
            self._heading_parts = []
        if tag == "meta":
            self.meta.append(values)
        if tag == "link" and "canonical" in values.get("rel", "").lower().split():
            self.canonicals.append(values.get("href", ""))
        if tag == "a":
            self.links.append({"href": values.get("href", ""), "rel": values.get("rel", "")})
        if tag == "img":
            self.images.append({"src": values.get("src", ""), "alt": values.get("alt", ""), "alt_present": "alt" in values})
        if tag == "script" and values.get("type", "").lower() == "application/ld+json":
            self._jsonld = True
            self._jsonld_parts = []

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "template" and self._template_depth:
            self._template_depth -= 1
            return
        if self._template_depth:
            return
        if tag == "title":
            self._title = False
        if self._heading == tag:
            self.headings.append({"level": tag, "text": " ".join(self._heading_parts).strip()})
            self._heading = None
        if tag == "script" and self._jsonld:
            self.jsonld.append("".join(self._jsonld_parts).strip())
            self._jsonld = False
        if tag in {"script", "style", "noscript", "template"} and self._ignored_depth:
            self._ignored_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._template_depth:
            return
        clean = " ".join(data.split())
        if not clean:
            return
        if self._title:
            self.title_parts.append(clean)
        if self._heading:
            self._heading_parts.append(clean)
        if self._jsonld:
            self._jsonld_parts.append(data)
        if not self._ignored_depth:
            self.text_parts.append(clean)


def first_meta(meta: list[dict[str, str]], key: str, value: str) -> str | None:
    value = value.lower()
    for item in meta:
        if item.get(key, "").lower() == value:
            return item.get("content") or None
    return None


def analyse(html: str, source: str, final_url: str | None, headers: dict[str, str], status: int | None) -> dict:
    parser = PageParser()
    parser.feed(html)
    jsonld_valid = 0
    jsonld_invalid = 0
    jsonld_types: list[str] = []
    for block in parser.jsonld:
        try:
            data = json.loads(block)
            jsonld_valid += 1
            nodes = data if isinstance(data, list) else [data]
            for node in nodes:
                if isinstance(node, dict):
                    types = node.get("@type")
                    if isinstance(types, str):
                        jsonld_types.append(types)
                    elif isinstance(types, list):
                        jsonld_types.extend(str(item) for item in types)
        except (json.JSONDecodeError, TypeError):
            jsonld_invalid += 1
    robots = first_meta(parser.meta, "name", "robots")
    robot_directives = [{"scope": item.get("name", "").lower(), "content": item.get("content", "")}
                        for item in parser.meta if item.get("name", "").lower() in
                        {"robots", "googlebot", "googlebot-news", "bingbot"}]
    def blocks_indexing(value):
        return bool(re.search(r"(?:^|[\s,:;])(?:noindex|none)(?=$|[\s,;])", value, re.I))
    x_robots = next((v for k, v in headers.items() if k.lower() == "x-robots-tag"), None)
    base = final_url or source
    internal = 0
    external = 0
    for item in parser.links:
        href = item["href"]
        if not href or href.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue
        resolved = urlparse(urljoin(base, href))
        origin = urlparse(base)
        if resolved.hostname == origin.hostname:
            internal += 1
        else:
            external += 1
    words = " ".join(parser.text_parts).split()
    return {
        "tool": "audit_page.py",
        "version": "0.2.1",
        "scope": "single raw HTML document; template content excluded; element counts are not rendered visibility; no JavaScript rendering, crawl, SERP, field CWV or AI-answer sampling",
        "source": source,
        "final_url": final_url,
        "status": status,
        "title": " ".join(parser.title_parts).strip() or None,
        "meta_description": first_meta(parser.meta, "name", "description"),
        "meta_robots": robots,
        "x_robots_tag": x_robots,
        "robots_directives": robot_directives,
        "noindex_observed": any(blocks_indexing(item["content"]) for item in robot_directives) or blocks_indexing(x_robots or ""),
        "noindex_observation_scope": "any observed generic or recognised crawler-specific directive; inspect robots_directives for applicability; false does not prove indexability",
        "canonicals": parser.canonicals,
        "headings": parser.headings,
        "h1_count": sum(1 for item in parser.headings if item["level"] == "h1"),
        "visible_word_count_estimate": len(words),
        "links": {"internal": internal, "external": external},
        "images": {"total": len(parser.images),
                   "missing_alt": sum(not item["alt_present"] for item in parser.images),
                   "empty_alt": sum(item["alt_present"] and not item["alt"].strip() for item in parser.images),
                   "missing_or_empty_alt": sum(not item["alt"].strip() for item in parser.images)},
        "jsonld": {"blocks": len(parser.jsonld), "valid": jsonld_valid, "invalid": jsonld_invalid, "top_level_types": sorted(set(jsonld_types)), "type_coverage": "top-level only; @graph and nested entities are not enumerated"},
    }


def main() -> int:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--file", required=True, help="local saved HTML; this helper has no network access")
    cli.add_argument("--base-url", help="original public page URL for relative links; never fetched")
    args = cli.parse_args()
    try:
        with open(args.file, "rb") as handle:
            raw = handle.read(2_000_001)
        if len(raw) > 2_000_000:
            raise ValueError("file exceeds 2 MB limit")
        result = analyse(raw.decode("utf-8", errors="replace"), args.file, args.base_url, {}, None)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
