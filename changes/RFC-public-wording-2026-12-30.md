# RFC-public-wording-2026-12-30: Use reader-facing wording in site documentation

- **Environment:** DEV (branch `rfc/public-wording-2026-12-30`)
- **Pre-change commit:** `bbeec60471bba8f148a3ea30b3213ea7cf363c0e`
- **Result:** Implemented in development; awaiting approval.

## Goal and files
This pull request changes documentation only, together with the tests that check that documentation. The generated-page fix lands when the generator change in `GrokForum/crimewatch-sa` is merged and published.

- `README.md`: retain the explanation of AI assistance, sourced figures and arithmetic; remove descriptions of working arrangements.
- `changes/RFC-public-wording-2026-12-30.md`: record this change.
- `tests/test_health_line_limits.py`: remove an unnecessary comment about a decision; test behaviour is unchanged.
- `tests/test_public_documentation_wording.py`: check the wording of every tracked public documentation Markdown file, except historical records in `changes/`, including wording split by markup.

## What stays
Generated pages and data are produced by GrokForum/crimewatch-sa and will be updated through the normal publication of its corresponding change. Figures, citations, privacy rules, indexing controls and all records in `changes/` are retained.

## Verification
Run the site repository tests and the repository wording and privacy scan.

## Rollback
Revert this change with a new commit, or leave the branch unmerged.

## Seen, not touched
Internal wording in historical records in `changes/`, including `changes/RFC-001.md`, was seen, not touched. Those records remain exactly as previously recorded.
