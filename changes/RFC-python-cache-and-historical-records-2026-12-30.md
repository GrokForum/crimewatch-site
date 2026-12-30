# Remove tracked Python cache files and reword historical records

- **Environment:** DEV (branch `chg/site-scan-backlog`)
- **Pre-change commit:** `d38d36cd2a4e39e740e142637bbdead0830a52b8`
- **Result:** Implemented in development; awaiting approval.

## Files

- `tests/__pycache__/test_health_line_limits.cpython-313-pytest-9.2.0.pyc`: remove the generated Python cache file from version control.
- `.gitignore`: ignore `__pycache__/` and `*.pyc`.
- `changes/RFC-001.md`, `changes/RFC-002.md`, `changes/RFC-003.md` and `changes/RFC-004.md`: replace internal process wording with neutral wording, retaining the facts, dates and reasons. Forward edit only; previous text remains in Git history.
- `.gitleaks.toml`: allow the secret scan to ignore only the existing SHA-256 checksum of `assets/station-keys.json` in the root `manifest.json`, because that checksum is not a secret.
- `changes/RFC-python-cache-and-historical-records-2026-12-30.md`: record this change.

## What stays

Generated pages, data, tests and workflows remain unchanged. Unrelated content in historical records remains unchanged. Git history before this change still contains the removed cache file.

## Verification

Run the site repository tests, check the pull request, and scan both the changes and the full repository.

## Rollback

Revert this change with a new commit, which restores the removed file and deletes the added ignore rules and restores the original wording, or leave the branch unmerged. Restoring the specified pre-change commit's contents for the files above also returns them to their previous state.

## Ledger

30 Dec 2026 | Remove Python cache and annotate historical records | DEV | Cache cleanup and initial annotations implemented; subsequently followed by rewording | Rollback to `d38d36cd2a4e39e740e142637bbdead0830a52b8`

30 Dec 2026 | Reword historical records and allow one checksum in the secret scan | DEV | Implemented in development | Rollback by reverting the corresponding commit


## Seen, not touched

The publication script at the pre-change date does not preserve root `.gitignore` or `.gitleaks.toml`, so the next publication may remove them. Preserving `.gitignore` is being handled separately in the generator repository. The publication script is outside this repository and is left unchanged.
The manifest itself is left unchanged.
