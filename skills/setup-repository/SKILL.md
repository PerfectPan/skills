---
name: setup-repository
description: Audit GitHub merge settings, default-branch protection and private-repository CI. Report drift without applying changes. Use only when explicitly invoked.
disable-model-invocation: true
---

# Repository setup audit

Use only when the user names `setup-repository`. Stay read-only. Use existing access. Leave settings, credentials, tools, workflows and deployment untouched.

1. Verify the exact repository, visibility and default branch with GitHub. Use a supplied policy or the owner's local `~/.agents/repo-settings-policy.json`. If neither applies, report evidence without assuming defaults.
2. Inspect workflows and successful PR checks. Set exact required job contexts and CI paths in a temporary policy. Check matrix, reusable, conditional and external jobs. Leave unresolved fields `null`.
3. Check classic protection, active inherited and repository rules, and the exact scope of each bypass. Use the [audit reference](references/audit-contract.md) for snapshots, owner exceptions and manual checks.
4. Verify `gh repo-checks settings --help` before running the command below. If unavailable, report the gap and compare read-only GitHub responses directly. Never fall back to applying protection.

```sh
gh repo-checks settings --repo OWNER/REPO --policy audit-policy.json --json
```

For offline evidence, replace `--repo OWNER/REPO` with `--snapshot evidence.json`. The checker uses Python 3 and optional PyYAML. Read all findings. Exit codes indicate pass (0), drift (1), or unknowns/invalid input (2). Denied requests, hidden actor lists and unsupported rules stay unknown.

For private CI, check draft skips, non-draft `opened`, `synchronize`, `ready_for_review`, any existing `reopened` handling, and direct default-branch pushes. Compare policy with jobs actually run at the exact commit.

Report the branch, drift, unknowns and evidence links. Separate configuration from observed behavior.
