# Staged repair and verification

## Authority gate

Write down:

- site and exact environment;
- authorised operation: draft, repository edit, staging deploy or production change;
- approved change set and excluded areas;
- available repository/CMS/hosting access; and
- approver and approval evidence.

A public URL is never mutation authority. Credentials do not broaden the approved scope. If production approval is not exact, stop at a patch or staging result.

## Baseline and rollback

Before edits, preserve the current files/configuration or a version-control reference, page evidence, redirects/status, robots/canonical/indexability and structured-data output for affected URLs. Record how to revert each change. Do not use a destructive reset or overwrite unrelated user work.

## Implement

1. Work in a branch, draft or staging copy when available.
2. Make the smallest coherent fix; do not bundle unrelated redesigns or content claims.
3. Preserve user changes and style. Generate facts only from verified inputs.
4. Show the file/configuration diff and affected template/URL set.
5. Run project tests plus focused checks for the defect.

Examples of focused checks:

- robots/sitemap: syntax, status, representative allow/disallow cases;
- redirects/canonicals: source, hop count, final status and target agreement;
- metadata/headings: rendered output across representative templates;
- schema: JSON parsing, current validator eligibility and visible-fact agreement;
- content: factual source check, links, author/date/method disclosure and answer-first clarity;
- performance: same tool, device/profile and page set; distinguish lab variance from field data.

## Deploy and verify

Deploy to staging first when possible. Production requires the exact approval required by Webby's standing instructions. Immediately after any authorised production change:

- confirm the deployment identifier and files/configuration actually changed;
- run smoke checks on affected and control URLs;
- repeat baseline measurements with the same method;
- check for new `noindex`, robots blocks, canonical shifts, 4xx/5xx, broken navigation, invalid schema and material performance regressions; and
- roll back when a pre-agreed stop condition is met.

Do not treat a successful command as proof the live page changed. Do not submit indexing, change DNS, purge caches, alter analytics or touch unrelated accounts unless separately authorised.

## Completion states

- **COMPLETE:** authorised scope implemented and verified in the named environment; production propagation may still be unknown.
- **PARTIAL:** audit/draft/staging work is complete but deployment or a material evidence source is unavailable.
- **BLOCKED:** no meaningful independent work remains without access, approval or a decision. Name the one minimum action required.
