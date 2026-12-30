# Repository protection settings applied on 30 Dec 2026

- **Repository:** `GrokForum/crimewatch-site`
- **Environment:** repository settings (applied); DEV documentation branch `chg/repo-protection-settings-applied`
- **Base commit for this record:** `d38d36cd2a4e39e740e142637bbdead0830a52b8`
- **Result:** SUCCEEDED. The settings were applied after the pull-request check was merged (`b49c2294ff315fd0304d2b3518aded38763fa66d`) and were verified through the GitHub API on 30 Dec 2026 (South African Standard Time).
- **Follows:** [RFC-pull-request-ci-protection.md](RFC-pull-request-ci-protection.md)

This pull request adds only this record.

## Settings

| Setting | Before | Applied on 30 Dec 2026 |
|---|---|---|
| Workflow runs from fork pull requests | Approval required for first-time contributors (`first_time_contributors`) | Approval required for all external contributors (`all_external_contributors`) |
| Force pushes and deletion of `main` | Active ruleset [28832720](https://github.com/GrokForum/crimewatch-site/rules/28832720) | Same ruleset retained unchanged; no duplicate created |
| Required status check on `main` | None | None; see the exception below |
| Classic branch protection | None | None (unchanged) |

Ruleset 28832720 applies only to `refs/heads/main`, with no excluded branches, and has no bypass actors. It blocks only force pushes and deletion. Normal fast-forward pushes to `main` by GrokForum, which has administrator access, remain possible.

## Exception for the published site

`GrokForum/crimewatch-site` has no required status check on `main`. Its pull-request check still runs, but it is not a merge or push requirement. Publishing currently writes directly to `crimewatch-site` `main`, and a required check would block those direct pushes. This temporary exception continues until publishing goes through pull requests, matching the exception approved for another website.

## Unchanged

No approving reviews are required. Repository visibility (public), default workflow permissions, workflows and site content are unchanged. Earlier change records are unchanged.

## Rollback

Restore fork pull-request workflow approval on `GrokForum/crimewatch-site` to `first_time_contributors`. Keep the pre-existing ruleset 28832720.

The documentation can be removed by reverting the commit that adds this record; reverting that commit does not change repository settings.
