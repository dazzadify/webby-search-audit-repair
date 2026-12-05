# AEO, GEO and AI-answer visibility

AI-answer outputs vary by product, account, location, language, prompt, retrieval mode and time. A sample is a dated observation, not a rank tracker or guarantee.

## Define the panel first

Build a reusable panel from actual audience tasks:

- 5–10 branded/entity fact questions;
- 10–20 non-branded discovery questions across learn, compare, choose and act intent;
- 3–5 freshness-sensitive questions when relevant; and
- 3–5 risk questions that could expose harmful hallucinations about the brand.

Record panel version, exact prompt, market, language, date, product/mode and whether the answer used web retrieval. Do not silently change prompts between baseline and retest.

## Sample available products

Use only products reachable in the current environment or user-supplied exports/screenshots. For every query, record:

`query_id | product/mode | answer date | brand mentioned | site cited | cited URL | citation supports claim | competitor sources | observed error | evidence link/file`

Absence in one answer is not proof of exclusion. If a product is unavailable, mark it `not sampled`; do not simulate its answer with another model. Search snippets alone cannot prove what an answer engine cited.

## Diagnose the evidence chain

Check, without claiming causation:

1. **Access:** public status, robots controls for relevant search/retrieval crawlers, raw HTML, canonical/indexability.
2. **Answer fit:** direct response, clear definitions, useful structure, task completion and unambiguous facts.
3. **Evidence:** sources for consequential claims, methodology, dates, authorship, limitations and original data/experience.
4. **Entity consistency:** organisation/person/product facts agree across owned pages and credible external sources.
5. **Machine clarity:** semantic HTML, accurate schema and stable URLs. `llms.txt` is optional and never a substitute for indexable pages.
6. **Search visibility:** current SERP and first-party performance evidence when available, kept separate from answer-engine sampling.

## Retest

After an authorised repair, re-run deterministic page checks immediately and the identical query panel when the relevant product can be sampled. Report propagation lag as unknown. Compare citations and claims, not just mention counts. Never promise a citation or infer that a change caused an answer shift from a single before/after observation.

If there was no observed baseline, report the first valid sample as a baseline established now. Do not report a before/after improvement, decline or causal effect. Keep earlier products marked not sampled.
