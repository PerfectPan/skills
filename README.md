# skills

Agent skills shared across PerfectPan repositories. Each skill lives in `skills/<name>/` with a `SKILL.md` and the supporting resources it points to.

| Skill | Use |
| --- | --- |
| [release-setup](skills/release-setup/SKILL.md) | Set up or audit Changesets and npm Trusted Publishing. Explicit use only. |
| [nyx-mode](skills/nyx-mode/SKILL.md) | Evaluate projects, review redundant tests and consolidate repeated code. |
| [diagram-style](skills/diagram-style/SKILL.md) | Create or revise technical illustrations on request, including style and palette choices. |
| [technical-design-docs](skills/technical-design-docs/SKILL.md) | Draft or review Chinese technical designs. Explicit use only. |
| [herdr-dispatch](skills/herdr-dispatch/SKILL.md) | Supervise visible Herdr workers and verify their results. |
| [rex-dispatch](skills/rex-dispatch/SKILL.md) | Supervise visible Rex workers on local or remote hosts and verify their results. |
| [github-backlog](skills/github-backlog/SKILL.md) | Reconcile issues with a GitHub project for the configured owner. |
| [setup-repository](skills/setup-repository/SKILL.md) | Audit GitHub repository settings against the owner's policy. Explicit use only. |
| [sync-dotfiles](skills/sync-dotfiles/SKILL.md) | Reconcile a chezmoi checkout and its installed software with the current machine. |

Install one skill with the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add PerfectPan/skills --skill release-setup
npx skills add PerfectPan/skills --skill nyx-mode
```

Nyx Mode works on its own. Ask “Is this worth building?” or “Which of these tests can we safely remove?” Audits are read-only. Ask for implementation to apply changes. Explicitly invoke Nyx Mode for other engineering tasks.

A request for a technical illustration can trigger `diagram-style` without naming it. A simple Mermaid diagram stays in text. For manual skills, name the skill directly, for example `$release-setup` in Codex or `/release-setup` in Claude Code.

Instructions are in English. The design template, terminology data and diagram aliases support Chinese output. Keep local policies, project IDs and agent aliases outside installed skill folders.

Add a skill after its practice has been proven in a real repository, and keep it in step with the canonical source it names.
