#!/usr/bin/env python3
import json
import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path


HTML = """<!doctype html><html lang='en'><head><title>Example service</title>
<meta name='description' content='A clear example service page.'><link rel='canonical' href='https://example.com/service'>
<script type='application/ld+json'>{"@context":"https://schema.org","@type":"Service","name":"Example"}</script>
</head><body><main><h1>Example service</h1><h2>What it does</h2><p>This page explains a useful service with direct, verifiable information for people.</p>
<a href='/contact'>Contact</a><img src='team.jpg' alt='Service team'></main></body></html>"""


def main() -> int:
    script = Path(__file__).with_name("audit_page.py")
    with tempfile.TemporaryDirectory() as tmp:
        fixture = Path(tmp) / "page.html"
        fixture.write_text(HTML, encoding="utf-8")
        run = subprocess.run([sys.executable, str(script), "--file", str(fixture)], capture_output=True, text=True, check=False)
        assert run.returncode == 0, run.stderr
        data = json.loads(run.stdout)
        assert data["title"] == "Example service"
        assert data["h1_count"] == 1
        assert data["canonicals"] == ["https://example.com/service"]
        assert data["jsonld"]["valid"] == 1
        assert data["jsonld"]["top_level_types"] == ["Service"]
        assert data["images"]["missing_or_empty_alt"] == 0
    spec = importlib.util.spec_from_file_location("collector", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cases = [
        ('<meta name="robots" content="index, follow"><meta name="robots" content="noindex">', True),
        ('<meta name="robots" content="noindex"><meta name="robots" content="index">', True),
        ('<meta name="googlebot" content="noindex">', True),
        ('<meta name="bingbot" content="none">', True),
        ('<meta name="robots" content="index, follow">', False),
        ('<meta name="robots" content="notnoindex">', False),
    ]
    for html, expected in cases:
        result = module.analyse(html, "fixture.html", "https://example.com/", {}, None)
        assert result["noindex_observed"] is expected, (html, result)
    result = module.analyse('<h1>Active</h1><template><h1>Inert</h1><a href="/inert">x</a></template>', "fixture.html", "https://example.com/", {}, None)
    assert result["h1_count"] == 1 and result["links"]["internal"] == 0, result
    result = module.analyse('<img src="a"><img src="b" alt=""><img src="c" alt="Useful">', "fixture.html", None, {}, None)
    assert result["images"]["missing_alt"] == 1 and result["images"]["empty_alt"] == 1, result
    result = module.analyse('<script type="application/ld+json">{"@graph":[{"@type":"Organization"}]}</script>', "fixture.html", None, {}, None)
    assert result["jsonld"]["valid"] == 1 and "top-level only" in result["jsonld"]["type_coverage"], result
    result = module.analyse('<script type="application/ld+json">broken</script>', "fixture.html", None, {}, None)
    assert result["jsonld"]["invalid"] == 1, result
    print("PASS: base fixture and 10 regression cases (robots, templates, alt and JSON-LD)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
