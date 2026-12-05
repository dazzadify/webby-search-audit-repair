# Audit modules

Run only modules supported by scope and evidence. Mark a module `not tested` rather than converting unavailable evidence into a failure.

## Crawl and index foundation

- Resolve preferred HTTPS host, redirect chains/loops and important HTTP statuses.
- Read live `robots.txt`; distinguish crawling controls from indexing controls.
- Inspect HTML robots meta and HTTP `X-Robots-Tag`.
- Parse XML sitemap/index availability, canonical host consistency, status/indexability of a sample, and declared `lastmod` only as publisher-supplied metadata.
- Compare canonical tags, redirect destinations, sitemap URLs and internal links for conflicts.
- Treat a `site:` query as a rough observation, never an index count.

## Raw and rendered pages

- Compare raw HTML with rendered DOM when JavaScript may supply critical text, links, metadata or schema.
- Record title, description, canonical, language, viewport, heading outline, semantic main content, link destinations and image alternatives. Empty alt can correctly identify a decorative image; check purpose before flagging it.
- Check duplicate or missing signals across the sampled set; length guidelines are display heuristics, not ranking rules.
- Identify orphan/deep pages only from a crawl or reliable graph, not a single page.

## Content and intent

- State the intended task/query and whether the page answers it directly.
- Separate observable coverage from quality judgment. Check accuracy, dates, ownership/authorship, primary evidence, methodology, limitations and useful original contribution.
- Do not equate word count, keyword density, schema or heading count with quality.
- Compare against current search results only when current SERP access exists; record market, language, device and date.

## Structured data and entities

- Parse JSON-LD and map each claim to visible or verified page facts.
- Use a type appropriate to the page. Check required/recommended properties against current Google and Schema.org documentation before implementation.
- Schema can clarify entities and eligibility; it does not guarantee rich results or AI citations.
- Treat `llms.txt` as an optional publisher aid, not a standard that guarantees discovery, crawling or citation.

## Performance and experience

- Prefer current field data such as CrUX/PageSpeed when available; label Lighthouse and local measurements as lab/synthetic.
- Report LCP, INP and CLS with page/device/collection date and population coverage. Do not diagnose root cause from a metric alone.
- Inspect implementation evidence before recommending image, JavaScript, CSS, font, caching or server changes.
- Include mobile parity, accessibility obstacles and layout/interaction issues when observed; do not call every usability issue a ranking penalty.

## Site types and specialised modules

Add only when applicable: ecommerce faceting/product availability, local entity/NAP, international `hreflang`, news dates, video, migration mappings, pagination, JavaScript frameworks, or user-generated content. Record current platform documentation used for volatile rules.

## Severity

- **Critical:** confirmed broad loss of access/indexability, security-sensitive leakage, or a production regression affecting essential pages.
- **High:** confirmed material issue on valuable pages/templates with plausible search or answer visibility impact.
- **Medium:** bounded defect or evidence-backed improvement with moderate impact.
- **Low:** enhancement or hygiene item; do not let it displace blockers.

Severity describes impact and scope, not certainty. Record confidence separately through `fact`, `inference` or `unknown`.

## Crawl scope and crawler purpose

Default to a template sample of up to 20 important same-site URLs, including the home page, key service/product pages, a content page and contact/about when present. Record selected URLs before collection; expand only when size and task warrant it. For any automated crawl, use available rate controls, obey scope and robots restrictions, avoid login/logout, search, cart, checkout and mutation URLs, and stop on repeated 429/5xx responses. Never invent crawl completeness from manually inspected links.

Check current operator documentation before changing crawler rules. Distinguish search indexing, AI training and user-initiated retrieval agents: allowing a training crawler is not inherently required for AI search visibility. Preserve the owner's training/content-use preferences; no broad allow-all crawler changes. `noindex` requires a crawler to access the directive and is not an access-control measure.

For local, international or ecommerce sites, inspect the applicable module: NAP consistency and real business facts; reciprocal, valid-language hreflang and canonical alignment; product/variant canonicals, faceted navigation, availability and truthful pricing. Use current documentation before making eligibility claims.
