---
name: release-setup
description: Set up, migrate or audit npm releases using Changesets, a draft version PR and Trusted Publishing. Use only when explicitly invoked.
disable-model-invocation: true
---

# Changesets releases

Use only when the user names `release-setup`. Read the target's contribution rules, the [pnpm template runbook](https://github.com/PerfectPan/project-template-pnpm/blob/main/docs/development/release.md) and the [shared workflow runbook](https://github.com/PerfectPan/gh-repo-checks/blob/v1/docs/npm-release.md). Respect the requested scope. Audits are read-only. Repository settings, npm configuration, merges and publication each require authorization.

## Map the current flow

- Identify every package, version, private flag, ignored package and fixed or linked group. Check pending changes, existing version PRs, old release branches, tag consumers and custom build steps.
- Verify npm names, first-publish state, repository visibility and each trusted publisher's **calling** workflow filename. Keep that filename unless the binding changes too.
- Check the toolchain, release gates, permissions for Actions to create PRs and CI on `ready_for_review`. Resolve uncertainties affecting package selection or authorization before changing the flow.

## Migrate

1. Adapt the template's [config](https://github.com/PerfectPan/project-template-pnpm/blob/main/.changeset/config.json), exact dependencies, `changeset` and `version-packages` scripts. Preserve bump policy and post-version work.
2. Use the [caller workflow](https://github.com/PerfectPan/project-template-pnpm/blob/main/.github/workflows/publish-npm.yml) and its shared jobs. Preserve branch restrictions and concurrency. Run the target's release gate and production audit before publishing packed artifacts. Only the publish job needs OIDC. Keep npm tokens out of the repository.
3. Migrate pending records and their producers. Remove obsolete release machinery, checks and tests. Update recovery instructions and tag consumers. A pnpm workspace uses `<name>@<version>` even with one public package. A standalone root uses `v<version>`.

## Verify

- Run `pnpm changeset status --verbose`, `gh repo-checks release-plan` and the repository gates. Check skipped-package records, including `none`. First-publish checks should block affected new names, allow unrelated packages and surface registry errors.
- Preview versioning only in a disposable checkout. Verify each expected bump and changelog. Local GitHub changelogs require `GITHUB_REPOSITORY` and `GITHUB_TOKEN`.
- For a real release, verify the draft PR, its changelogs and actual CI jobs. After publication check each exact npm version, latest tag, Git tag, GitHub Release and applicable public provenance. Report incomplete stages separately.
