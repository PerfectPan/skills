# Audit evidence and integration

## Collect evidence

Use GitHub REST GET requests and URL-encode branch names. Repository metadata permissions alone do not establish access to administrative details.

| Evidence | Source |
| --- | --- |
| Identity, visibility and default branch | `/repos/OWNER/REPO` |
| Classic protection | `/repos/OWNER/REPO/branches/BRANCH/protection` |
| All active rules, including inherited rules | Every page of `/repos/OWNER/REPO/rules/branches/BRANCH` |
| Scope and bypass actors | `/repos/OWNER/REPO/rulesets/ID` for each applicable ruleset |
| Static CI configuration | Workflow YAML pinned to the audited branch or commit |
| Observed CI execution | Workflow jobs and check runs at the exact commit |

Effective rules exclude disabled and evaluate-only rulesets. Keep inaccessible sources and omitted bypass actors unknown. Consult GitHub's [rules API](https://docs.github.com/en/rest/repos/rules), [branch protection API](https://docs.github.com/en/rest/branches/branch-protection) and [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) for current definitions.

## Build a snapshot

For `--snapshot`, supply JSON with `repo`, `branch` and the fields below. Wrap each API response in `{"state":"ok","data":...}` or `{"state":"unknown","reason":"..."}`. Never turn a denied read into an empty success.

- `metadata` and `classic` wrap the repository and classic protection responses respectively. Use `ok` only for verified successful reads.
- `rules` wraps the concatenated array of all effective rule pages.
- `rulesets` maps each string ruleset ID to its wrapped response.
- `workflows` lists entries such as `{"path":".github/workflows/ci.yml","state":"ok","text":"..."}`. Mark unreadable entries `unknown`.

Include collection time and commit or source links alongside shared snapshots. Keep private material in the authorized conversation or private working copy. Never store raw CLI stderr, tokens, cookies or credentials.

## Interpret comparisons

- Establish `required_checks` per repository as the exact union of configured context names. Verify app bindings where applicable. `strict=false` still requires checks.
- The static checker recognizes a limited set of job-level draft guards, tags-only pushes and explicit other branches. Leave complex globs and unsupported expressions unknown. Never execute expressions to evaluate them. Check actual runs for triggers and dependencies the checker cannot prove.
- `enforce_admins` compares source configuration. Classic settings may fail while effective rules still block the actor. Check classic PR and CI requirements independently because a ruleset bypass leaves both in force. Report overlaps without layering or replacing protections.

## Approved owner exceptions

Only apply an exception when the policy names the exact repository and actor. Verify the owner ID, every active ruleset, inherited rules and classic protection. Compare expected actors per rule with `ruleset_bypasses`. An empty list allows nobody. A missing or unreadable list remains unknown.

For an owner-only PR and CI exception, check these boundaries.

| Rule | Required scope |
| --- | --- |
| `pull_request` | Zero approvals. Only the exact owner User may bypass with `bypass_mode: always`. PR-only bypass still requires a PR. |
| `required_status_checks` | Separate CI ruleset with actual checks and `strict=false`. The same owner may always bypass, including on PR merges. CI remains required for others. |
| `deletion`, `non_fast_forward`, `required_linear_history` | Keep outside every bypass-bearing ruleset with explicit `bypass_actors: []`. |

Discussion resolution is a parameter of `pull_request`. An independent classic requirement could enforce it, but the overlap needs explicit review. Keep the pending marker until the enforcement design or bypass consequence is approved.

Check exact User support against the [REST schema](https://docs.github.com/en/rest/repos/rules), [ruleset UI guide](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository), target plan and permissions. If the API cannot express or expose that identity, report unknown and stop dependent changes. Never broaden the exception to Admin or another actor.

## Separately authorized integration

1. Compare patches with current upstream heads and preserve unrelated work. For changes to `PerfectPan/gh-repo-checks`, keep `settings` additive and preserve `protect` behavior. Verify strictness against the supplied policy. Test on Linux and macOS and run ShellCheck before publishing an authorized draft PR.
2. Verify the reviewed command is released before integrating the skill and policy. Keep skill publication, installation, releases and repository changes separately authorized. A source merge does not authorize deployment.
3. Before changing settings, privately retain all current classic and effective rules. Resolve check names, actor support and discussion enforcement. Review a minimal delta that preserves unrelated and inherited protections. Never apply an audit policy as a settings payload.
4. After an authorized change, reread every changed field and applicable rule. Verify the exact user, empty bypass lists for protected updates and CI at the exact commit. Stop and report missing permissions or unknown outcomes without creating credentials or expanding exceptions.
