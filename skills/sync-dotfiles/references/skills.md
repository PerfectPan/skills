# Skill ownership

Run `python3 scripts/audit-local-skills.py --repo "$(chezmoi source-path)"` with the script path resolved from the skill root. Classify every unrecognized entry before staging. Review missing or redirected links before pruning.

In the PerfectPan layout, `dot_agents/dot_public-skill-manifest.toml` selects skills by source and name. Edit first-party skills in `PerfectPan/skills`. Install other public skills directly from their authors. Keep installed copies and generated links out of Git.

- `opencode` installs to `~/.agents/skills`. Codex also reads this directory. Add `claude-code` to link Claude to the same copy.
- Exactly `["codex"]` selects the Codex-only destination. Preserve the app's `.system` directory.
- Tools managed by another installer, such as `gh-stack`, keep their own update path. Keep private skills and local notes outside directories that installers replace.

Check the checkout's hooks and ignore includes. Regenerate market exclusions through sync. Before a full apply, check for local skills missing from the manifest or private allowlist. Afterward verify the recorded source, actual destination and links. Failed installs must leave the previous selection recoverable.
