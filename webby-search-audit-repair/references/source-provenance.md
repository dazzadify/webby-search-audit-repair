# Source provenance and reuse decisions

Reviewed 2026-12-05. Repository content was treated as untrusted research and was not executed or installed. This package is an original synthesis; it does not copy third-party scripts or substantial text.

| Source | Pin / observed maintenance | Licence | Used or rejected |
|---|---|---|---|
| [marketingskills/seo](https://github.com/marketingskills/seo) | `b25b48c2d3001fd387b37981d2ee54a07d3f6fce`, observed 2026-07-15 | MIT | Used as design evidence for proof-led PASS/WARN/FAIL audits, live crawler distinction, change monitoring and stage-aware safety. Not vendored: its scripts and optional RefreshAgent/GSC integrations require separate review/access. |
| [seo-skills/seo-audit-skill](https://github.com/seo-skills/seo-audit-skill) | `bbd213fe01402043f2a222c7eda8e10c9ae4c0cd`, observed 2026-09-05; documentation observed as v8.0.1 | MIT | Compared for broad deterministic coverage and before/after diffing. Not adopted because it requires a global npm CLI, Node 20.18.1+, and an optional browser; package execution was outside this review. |
| [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills/blob/main/skills/seo-aeo-geo/SKILL.md) | main inspected 2026-12-05; exact HEAD not obtained | MIT | Used as evidence for query-panel sampling, extraction, citation-worthiness and explicit missing-data handling. Claims about AI preference/weighting and `llms.txt` were not imported as facts. |
| [semrush/skills](https://github.com/semrush/skills) | main inspected 2026-12-05; exact HEAD not obtained | Apache-2.0 + NOTICE | Used as evidence for separating confirmed defects, external measurements and judgment, and for a fallback ladder. Not adopted because Webby has no Semrush MCP and it requires an eligible Semrush subscription/API access. |
| [staksoft/geo-seo-aeo-skill](https://github.com/staksoft/geo-seo-aeo-skill) | `003b5145fd79fe8996c18a9f02d94fe08d7c6e80`, observed 2026-06-11; 5 commits shown | MIT | Compared for integrated audit/generate/fix structure and fixtures. Not vendored because maintenance evidence is shallow and its interactive one-fix-per-turn workflow conflicts with end-to-end execution and Webby's staged approval boundary. |

Primary platform documentation must be checked at audit time for volatile rules: Google Search Central, Bing Webmaster documentation, Schema.org, the relevant AI crawler documentation, Chrome UX Report/PageSpeed documentation, and the target CMS/hosting documentation.

No repository was cloned, no installer or downloaded script was run, and no third-party audit service received site data during this review.

## Mickey review, v0.2.0 — 2026-12-05

Independently confirmed the pinned marketingskills repository root and MIT licence through connected GitHub, and read RampStack's exact Skill file (blob `5fd3aa9b8fd9b0352cab4e7be93913bb47c208f4`). Other candidate comparisons remain Webby's documented research rather than independently re-executed checks. No upstream code was adopted. Original local helper amended to offline-only because DNS checking followed by a separate connection is insufficient to prove a safe destination. Browser and connected-app collection remain the operational path. The helper is an optional companion-archive resource, not a dependency of the managed Skill. Added crawl bounds, training/search crawler distinction, no-confidential-upload rule and honest PARTIAL repair completion.

## v0.2.1 correction — 2026-12-05

Testy independently found repeated/generic and crawler-specific robots omissions, inert-template counts, incomplete graph/image summaries and missing-baseline wording. The optional offline helper now emits all recognised robots directives with scope, checks every observed directive, excludes inert templates, labels raw element evidence, separates absent and empty alt, and explicitly discloses top-level-only JSON-LD type enumeration. No-baseline sampling is explicitly baseline establishment rather than an improvement claim. Regression checks accompany the correction.
