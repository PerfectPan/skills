# skills

Agent skills shared across PerfectPan repositories. Each skill lives in `skills/<name>/` with a `SKILL.md` and the supporting resources it points to.

| Skill | Use |
| --- | --- |
| [code-cleanup](skills/code-cleanup/SKILL.md) | Audit low-value tests and duplicated implementations, then apply evidence-backed cleanup when requested. |
| [release-setup](skills/release-setup/SKILL.md) | Set up or migrate an npm repository's release flow to Changesets with a draft version PR and Trusted Publishing. |
| [nyx-mode](skills/nyx-mode/SKILL.md) | Test a project's premise, compare alternatives and decide whether to invest. |
| [diagram-style](skills/diagram-style/SKILL.md) | Create or edit a technical diagram with a chosen style and palette. Explicit use only. |
| [technical-design-docs](skills/technical-design-docs/SKILL.md) | Draft or review Chinese technical designs. Explicit use only. |
| [herdr-dispatch](skills/herdr-dispatch/SKILL.md) | Supervise visible Herdr workers and verify their results. |
| [github-backlog](skills/github-backlog/SKILL.md) | Reconcile issues with a GitHub project for the configured owner. |
| [setup-repository](skills/setup-repository/SKILL.md) | Audit GitHub repository settings against the owner's policy. |
| [sync-dotfiles](skills/sync-dotfiles/SKILL.md) | Reconcile a chezmoi checkout with the current machine. |

Install one skill with the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add PerfectPan/skills --skill code-cleanup
npx skills add PerfectPan/skills --skill release-setup
npx skills add PerfectPan/skills --skill nyx-mode
```

Nyx Mode works on its own. Ask “Is this worth building?” or “What do existing tools already cover?” Routine lookups and agreed implementation work stay outside that workflow.

Instructions are in English. The design template, terminology data and diagram aliases support Chinese output. Keep local policies, project IDs and agent aliases outside installed skill folders.

Add a skill after its practice has been proven in a real repository, and keep it in step with the canonical source it names.
