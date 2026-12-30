# Remove tracked Python cache files and annotate historical records

- **Environment:** DEV (branch `chg/site-scan-backlog`)
- **Pre-change commit:** `d38d36cd2a4e39e740e142637bbdead0830a52b8`
- **Result:** Implemented in development; awaiting approval.

## Files

- `tests/__pycache__/test_health_line_limits.cpython-313-pytest-9.2.0.pyc`: remove the generated Python cache file from version control.
- `.gitignore`: ignore `__pycache__/` and `*.pyc`.
- `changes/RFC-001.md`, `changes/RFC-002.md`, `changes/RFC-003.md` and `changes/RFC-004.md`: append a note dated 30 Dec 2026 stating that some earlier process wording has been superseded. All original lines are retained unchanged.
- `changes/RFC-python-cache-and-historical-records-2026-12-30.md`: record this change.

## What stays

Generated pages, data, tests, workflows and the original contents of historical records remain unchanged. Git history before this change still contains the removed cache file.

## Verification

Run the site repository tests, check the pull request, and scan both the changes and the full repository.

## Rollback

Revert this change with a new commit, which restores the removed file and deletes the added ignore rules and notes, or leave the branch unmerged. Restoring the specified pre-change commit's contents for the files above also returns them to their previous state.

## Ledger

30 Dec 2026 | Remove Python cache and annotate historical records | DEV | Partial: the original wording remains in the historical records | Rollback to `d38d36cd2a4e39e740e142637bbdead0830a52b8`

## Seen, not touched

The next publication may remove a root `.gitignore`, because the current publication script does not list that file among the paths it preserves. The publication script is outside this repository and is left unchanged.
A secret scan also flags a file checksum in `manifest.json`; the manifest is left unchanged.
