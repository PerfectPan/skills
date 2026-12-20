---
name: technical-design-docs
description: Draft, revise, or review a Chinese technical design only when explicitly invoked.
disable-model-invocation: true
---

# Chinese technical designs

Write in Chinese. Use the [writing rules](references/writing-prompt.md) and [terminology dictionary](references/jargon-dictionary.yaml) within the requested scope.

- **Draft** Outline substantial designs first. Choose relevant sections from the [template](assets/TECH-DESIGN.md) for a new system, redesign, or migration.
- **Revise** Read the target and related sections. Preserve structure, comments, anchors and unrelated content. Edit locally.
- **Review** Report findings by location with evidence and suggested wording. Leave the document unchanged unless edits are requested.

## Explain the decision

Identify readers, goals, constraints, boundaries and alternatives. Verify current behavior against implementation, prior decisions and interface definitions. For technology choices, check `~/.agents/tech-stack.md` if present and explain deviations.

Separate facts, proposals, assumptions, open questions and follow-up work. Label proposed interfaces 「目标方案（提案）」. Mark missing owners, dates or definitions 「待确认」 and explain the impact. Ask only if the answer changes scope or design.

Show the main flow, responsibilities, transfers and exceptions. Use diagrams when relationships or state transitions affect review. Label proposed systems. Split dense figures by question.

For migrations include verification, staged rollout, stop conditions and rollback. For shared delivery include owners, dependencies and milestones. Give the assumptions behind estimates and identify confirmed commitments separately.

## Deliver

Apply the [review checklist](references/review-checklist.md) to all relevant sections. Check affected interfaces, diagrams and plans together. Rescan by dictionary category after edits. State the scope actually checked, outstanding issues and unverified assumptions.
