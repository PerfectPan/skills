---
name: github-backlog
description: Review cross-repository work, backfill missing issues, file issues or add drafts to the configured GitHub project. Use only for the configured owner.
---

# GitHub backlog

Resolve `owner`, `project` (title), `number` and optional `excluded_repositories` from the user's instructions or `~/.agents/github-backlog.toml`. Verify the target owner and board before writing. For read-only requests report proposed changes.

## Review and plan

1. Run `gh project item-list "$number" --owner "$owner" --format json`. Check `totalCount` and increase `--limit` or paginate with GraphQL to cover every non-archived item.
2. Compare each linked issue's actual state with project status. Flag closed issues with no status and open ones marked Done.
3. Find missing work with `gh search issues --owner "$owner" --state open -- "-project:$owner/$number" archived:false -author:app/renovate`. Add `-repo:OWNER/REPO` for each exclusion. Check truncation and split the search if needed. Skip and report standing bot dashboards.
4. When authorized to reconcile, add actionable missing issues with `gh project item-add "$number" --owner "$owner" --url "$issue_url"`. Recheck membership.

## Record work

For one repository, follow its issue template, title prefix (e.g. `[Task]: `) and labels. Use `gh issue create --project "$project"` there. For cross-repository or unassigned work use `gh project item-create "$number" --owner "$owner" --title "$title" --body "$body"`.
