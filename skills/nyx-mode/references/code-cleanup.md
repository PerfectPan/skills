# Code cleanup

Start with the requested scope, base revision, existing changes and repository checks. A request to find, review or recommend cleanup authorizes an audit. Edit only when asked to implement. Keep the user's checkout and other workers' processes intact. Wait for conflicting tests or use an isolated copy. Stop only runs you started.

## Decide what to keep

For each candidate, identify the behavior, callers, credible regression and overlapping proof. Check history when the obligation is unclear. Choose **keep**, **repair**, **combine** or **remove**. Retain uncertain cases and explain why. No deletion target.

### Tests

- Read each assertion and the exercised code. A title, a passing suite or an unchanged coverage percentage cannot establish redundancy. Trace each removed assertion to the surviving check or show why its obligation expired.
- Preserve independent API, security, persistence, migration, packaging and lifecycle checks. A happy-path integration test can miss unit edge cases. A unit test can miss transport wiring.
- Check what fixtures and mocks supply. A negative case must reach the intended guard. Preserve missing versus malformed inputs, key order, identity, failure injection and restart behavior. A round trip between independent implementations can protect a real format.
- Repair a vacuous assertion when the obligation is valid. Record unrelated coverage gaps separately. Move unique proof before deleting its old home.

### Repeated implementations

Read both implementations, callers and tests. Note detector exclusions and thresholds. Compare exact bytes, defaults, object identity, mutation, error capture time and order, cancellation and resource lifetime. Similar code can enforce different policies.

Prefer an existing owner both callers can import. Trace imports both ways, including dynamic and configured entry points. Keep separate implementations if sharing would create a cycle, expose private APIs or add more complexity than it removes.

## Verify

For an audit, report locations, decisions, evidence, uncertainty and unexamined scope. Separate checks run from checks proposed.

For edits, capture baseline failures, work in small groups, verify test discovery and run affected suites and required gates. Keep thresholds intact. For uncertain coverage, introduce a deliberate fault in a disposable copy and verify the surviving assertion fails for the intended reason. Review the diff for lost behavior and orphaned support. Distinguish moved checks from removals, measured costs from estimates and pre-existing failures from regressions.

Test-review guidance draws on OpenClaw's [test-audit](https://github.com/openclaw/openclaw/blob/main/.agents/skills/test-audit/SKILL.md) and [checklist](https://github.com/openclaw/openclaw/blob/main/.agents/skills/test-audit/references/audit.md).
