---
name: sync-dotfiles
description: Apply a chezmoi checkout, collect local changes, reconcile machines or installed software, or audit installed agent skills. Use for dotfiles sync, software channels and ownership decisions.
---

# Sync dotfiles

Start in `$(chezmoi source-path)`. Read the checkout's instructions and [ownership rules](references/ownership.md). On a new machine or when both sides changed, inventory both before choosing a direction.

```sh
git status --short --branch --untracked-files=all
chezmoi status --exclude externals
chezmoi diff --exclude externals
```

## Collect local changes

Inspect relevant `chezmoi unmanaged` entries. For skills, [audit every installation](references/skills.md), including ignored directories. For templates or runtime-written files, use the [merge recipes](references/config-recipes.md).

Classify each path before staging. Prefer editing the source directly. Use `chezmoi add` or `chezmoi re-add` only on named, reviewed paths. Inspect the diff and rendered output without printing private values. Stage explicit paths by owner, scan the index for sensitive data and run repository checks. Commit or push only as authorized.

## Apply shared changes

On a clean checkout, switch to the agreed branch and pull with `--ff-only`. Recheck the diff. Resolve targets changed on both sides before applying. Merge valuable local changes. For a deliberately removed target, clear only its stale record after checking its path:

```sh
chezmoi state delete --bucket=entryState --key="<absolute target path>"
```

Force a single reviewed target only with explicit overwrite approval. For a full sync, run `chezmoi apply --keep-going` (add `--no-tty` unattended). Exact archive externals can reset local edits. Use `--exclude externals` only during inspection.

Check the exit status even if later hooks ran. Resolve failures, rerun and verify rendered files, links and the remaining diff. Report changes to Git and to the machine separately.

## Installed software

Apply writes `~/Brewfile` and runs the bootstrap script, and leaves the remaining entries to `brew bundle`. When the task installs or updates software, brings a machine's tools in line with the Brewfile, audits which installed tools to keep or remove, or moves a tool between Homebrew, cargo and its own installer, follow [software channels](references/software.md).
