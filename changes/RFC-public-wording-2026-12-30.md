# RFC-public-wording-2026-12-30: Use reader-facing wording in site documentation

- **Environment:** DEV (branch `rfc/public-wording-2026-12-30`)
- **Pre-change commit:** `bbeec60471bba8f148a3ea30b3213ea7cf363c0e`
- **Result:** Implemented in development; awaiting approval.

## Goal and files
- `README.md`: retain the explanation of AI assistance, sourced figures and arithmetic; remove descriptions of working arrangements.
- `changes/RFC-001.md`: replace a name-bearing test-path label with a neutral description. The historical test itself remains recorded.
- `tests/test_health_line_limits.py`: remove an unnecessary comment about a decision; test behaviour is unchanged.
- `tests/test_public_documentation_wording.py`: check the documentation wording.

## What stays
Generated pages and data are produced by GrokForum/crimewatch-sa and will be updated through the normal publication of its corresponding change. Figures, citations, privacy rules, indexing controls and all records in `changes/` are retained.

## Verification
Run the site repository tests and the repository wording and privacy scan.

## Rollback
Revert this change with a new commit, or leave the branch unmerged.

## Other existing wording left unchanged
Other historical process descriptions in `changes/` remain for a separate documentation change.
