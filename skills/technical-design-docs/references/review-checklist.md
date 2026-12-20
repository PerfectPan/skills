# Technical design review

Check every applicable item for a full design. For a limited review or edit, check the affected parts and their dependencies. Skip unrelated sections.

## Scope and evidence

- Can reviewers identify the decision, goals, exclusions, and measurable success criteria?
- Does a new design explain where the need came from? Does a redesign or migration open with the cost, risk, failure, or limitation motivating the change?
- Do current, authoritative sources support claims about behavior, capabilities, interfaces, and owners?
- Can readers distinguish the current system, proposals, assumptions, open questions, and later work? Are unsettled interfaces marked 「目标方案（提案）」 and missing facts marked 「待确认」 with their impact?

## Design

- Can readers understand the main flow, system boundaries, responsibilities, and ownership changes from the overview alone?
- Does each major choice explain the relevant alternatives, constraints, and trade-offs?
- Do the details cover the relevant entry points, interface definitions, calling conventions, state transitions, ownership of data, concurrency, idempotency, retries, failures, and recovery?
- If versions can coexist, are compatibility and migration behavior explicit? Do security, privacy, and observability measures match the risk?

## Figures

- Does each figure answer one question? Use architecture or boundary diagrams for responsibilities, sequences or flows for interactions, and state diagrams for transitions.
- Are complex flows split into an overview and readable details? Do groups reflect real systems, domains, or owners?
- Does a before-and-after comparison affect the decision? Keep the current state neutral and mark changes and proposals clearly.
- Can readers follow labels and connectors at normal size? Check colors, legend, and labels against the text. Remove prose that only repeats the figure.

## Delivery and verification

- Does the plan identify each component or domain, deliverable, owner, and prerequisite? Do integration, release order, and milestones respect dependencies and compatibility?
- Do effort ranges or person-days include the scope, basis, assumptions, and dependencies? Keep tentative owners and dates distinct from commitments.
- Are the rollout stages, entry criteria, expansion limits, and stop conditions actionable? Identify owners and alerts for success, failure, latency, and quality metrics.
- Can the team execute rollback from the stated triggers and steps? Describe effects on data and expected recovery time.
- Does verification cover relevant functional, failure, retry, compatibility, and end-to-end cases? Keep release, recovery, and verification plans proportionate for local tools and low-risk changes.

## Final pass

- Apply the [writing rules and dictionary scan](writing-prompt.md) throughout the agreed scope. Check paragraph focus, actors, terminology, headings, and the evidence for numbers.
- Match the contents list to the retained sections. Remove stale placeholders, irrelevant history, and duplicate conclusions. Move lengthy evidence and rejected alternatives to an appendix when they interrupt the argument.
- State remaining risks and evidence gaps. Match the delivery summary to the work actually completed and checked.
