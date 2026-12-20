# Ownership

- Share portable defaults, templates, tool choices and timeouts. Read the checkout's current agent configuration for the split between shared roles and machine-specific models.
- Keep credentials, company data, private endpoints, absolute home paths, shell extensions, local hooks and runtime state off Git. Inspect staged additions for tokens, cookies, auth files, logs, sessions, caches and SQLite files.
- Check the destination before collecting settings, permissions or local fragments. Use the checkout's existing private fragments for local overrides.

Git ignores affect tracking. Chezmoi ignores affect deployment. Verify Git exclusions with `git check-ignore -v <path>`. Use `.git/info/exclude` for local Git exclusions and `.gitignore` for shared ones. Use `.chezmoiignore` for shared deployment exclusions and its local include (usually `~/.config/chezmoi/ignore.local`) for machine-only paths. Confirm ownership before changing ignore rules.

Review targets with changes in both status columns. In unattended runs these can interrupt the apply. Preserve unsynced local edits before resolving conflicts.
