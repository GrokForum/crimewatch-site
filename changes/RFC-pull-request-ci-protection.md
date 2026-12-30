# RFC-pull-request-ci-protection: Check pull requests and protect main

**Status:** DEV implementation proposed in a draft pull request; pending review.
**Date:** 30 Dec 2026 (Africa/Johannesburg).
**Environment:** DEV.
**Pre-change SHA (rollback base):** bbeec60471bba8f148a3ea30b3213ea7cf363c0e (origin/main).
**Mandate:** the repository owner's standing decision of 29 Dec 2026 to require a read-only pull-request check and protect every repository.

## Goal

Find build, test and local-only-file problems before a change reaches main, and define the protection for main and .github/.

## Files

- .github/workflows/pr-check.yml: new workflow, including the PEM and private-data checks; checks the DRAFT banner and manifest hashes.
- .github/CODEOWNERS: assigns /.github/ to @GrokForum.
- tests/test_pull_request_ci.py: tests the workflow and the local-only-file check, including uppercase and mixed-case paths, the DRAFT banner and manifest hashes.
- changes/RFC-pull-request-ci-protection.md: this record.

## Design

The workflow runs on every pull request to main, without a path filter, and can be run manually. It starts with a fresh checkout and fails if environment files, local-only files, drafts-local/, private evidence or secrets/ are present. The job pr-check / build-and-test has a 20-minute timeout. A new run for the same pull request cancels the superseded run. Permissions are contents: read. The workflow does not deploy and uploads no artifacts.

GitHub Pages builds and publishes this repository directly from main; the repository has no deployment workflow file. The new workflow uses the same actions/jekyll-build-pages action to build the committed site, checks that every committed HTML page is generated with noindex, and runs the full test suite with Python 3.13 and pytest==9.2.0.

The full test suite runs before the Jekyll build, because the existing script test scans the repository for JavaScript files and the build copies those files into the output directory.

## Additional checks

The local-only-file check also fails when a .pem file is present at any depth, regardless of letter case, or when data/private/ or its contents are present at the root or in a nested directory, also regardless of letter case. The only exception is the regular file at exactly ci/certs/saps-chain.pem, a public certificate chain. This repository tracks no PEM files.

After the Jekyll build, the check verifies that every committed and generated HTML page contains the DRAFT banner. The existing commercial licence document, COMMERCIAL.html, remains the only exception. The check also compares the SHA-256 hash of each committed file listed in the files section of manifest.json with its recorded hash. It fails if a listed file is missing or differs, or if an HTML page is not listed. The site builder produces these hashes automatically. Repository and licence files that the manifest does not list are outside this hash comparison.

The tests cover uppercase and mixed-case versions of every guarded pattern, the new patterns and the certificate exception. The commit before these additional checks was 73de121566e5c02dcdbb57b32ca224284f8da309; they can be undone by reverting the commit that adds them.

## What stays

Site content, data, existing workflows, publication settings and indexing are unchanged. All existing files in changes/ remain.

## Repository settings

Currently, main has no classic branch protection and no required status check. The active ruleset main: no force-push or deletion blocks force pushes and deletion without bypass. Fork pull-request approval is first_time_contributors. The default workflow token permission is read, and workflows cannot approve pull requests.

This pull request changes no repository settings. The following settings are planned, not yet applied. They are to be applied only after two passing reviews on the same commit and after this change is merged.

Create the active ruleset below and set fork pull-request approval to all_external_contributors. Keep the existing ruleset main: no force-push or deletion unchanged.

```json
{
  "name": "main: required pull-request check",
  "target": "branch",
  "enforcement": "active",
  "conditions": {
    "ref_name": {
      "include": [
        "refs/heads/main"
      ],
      "exclude": []
    }
  },
  "bypass_actors": [
    {
      "actor_id": 5,
      "actor_type": "RepositoryRole",
      "bypass_mode": "pull_request"
    }
  ],
  "rules": [
    {
      "type": "required_status_checks",
      "parameters": {
        "strict_required_status_checks_policy": false,
        "do_not_enforce_on_create": false,
        "required_status_checks": [
          {
            "context": "pr-check / build-and-test",
            "integration_id": 15368
          }
        ]
      }
    }
  ]
}
```

Integration 15368 is GitHub Actions. Repository administrators (role 5) may bypass only the required-check ruleset, and only through a pull request. No approving pull-request review is required, because that would prevent the single repository account from merging its own changes. No one can bypass the restrictions on force pushes and deletion of main.

After applying the settings, read the rules for main, the rulesets, the fork approval setting and the CODEOWNERS errors through the GitHub API, and confirm that a normal pull-request merge still succeeds. Record the actual settings and verification in a follow-up change record.

## Success criteria

The full test suite passes and pr-check / build-and-test succeeds on the pull request.

## Rollback

Revert the merge with a forward commit. If the required status check has already been added, remove that requirement first so that pull requests are not blocked. If reverting the settings, restore fork approval to first_time_contributors and preserve any protection that existed before this change.

## Seen, not touched

Jekyll also renders the existing COMMERCIAL.md as COMMERCIAL.html, which has no noindex meta tag; robots.txt still disallows all crawling. A compiled Python cache file under tests/__pycache__/ is tracked; it is left unchanged.
