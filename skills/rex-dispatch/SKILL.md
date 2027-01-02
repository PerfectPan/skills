---
name: rex-dispatch
description: Supervise visible Rex panes for delegated work, parallel agents or cross-model review when running inside Rex (REX_BLOCK is set) or targeting a Rex host. Skip ordinary single-agent tasks or one-off opinions.
---

# Supervise Rex agents

Inside Rex (`REX_BLOCK` is set), use this as the default workflow for delegated work, parallel agents, or cross-model review; the user does not need to name Rex or a panel. Outside Rex, use explicit `-s`/`-S` targets only when the user asks to work on a Rex host; otherwise work normally. For a one-off opinion without visible supervision, prefer an authorized subagent.

Load the `rex` skill for CLI details. Check `~/.agents/rex-dispatch.local.md` for private host names, session names and agent launch commands; if it is missing, copy `references/local-notes.example.md` there and fill it in. Keep notes outside the replaceable installation.

## Target and connect

- **Local**: default to the window holding this conversation. `rex block inspect "$REX_BLOCK" --json` gives its `window_id`; anchor on that window's focused block. Use another tab or `active_window_id`, or create a window/session, only when the user asks.
- **Remote**: resolve hosts from `rex hosts --json` or local notes; `rex hosts check --json` must report reachable. Put `-S HOST` before every command; a one-off SSH host is `-S ssh://user@host`. Do not invoke `ssh` yourself. If unreachable, show the detail and ask; install a server only after the user agrees.
- A host is a separate Rex server: `$REX_BLOCK` does not apply. Default session is `agent_workspace`; use another only when the user names it. Target that session's `active_window_id`, or an explicit `-s`/`--window`/`-b`. Confirm the user's Rex app is attached to that host with `rex -S HOST client ls`.

## Dispatch

- Assign one related change per 30–60 minute task. Use separate worktrees for concurrent writers. Ask before exceeding four helpers.
- **Open a TUI**: launch the interactive agent CLI directly as the pane's program (`claude`, `codex`, `agy --dangerously-skip-permissions --mode accept-edits`; local notes have the user's aliases). Print/exec/one-shot modes and commands that exit are wrong. Split in the target window: `rex split -b ANCHOR --split=right --ratio 50 --focus=false -c DIR --label NAME --json -- <agent...>` (remote: add `-S HOST -s SESSION`). Verify the returned block's `window_id` matches the target and `rex block call -b BLOCK modes` shows `screen: alternate` (or capture shows the TUI prompt).
- **Layout**: split the target window's focused pane right; for each further helper split the rightmost tiled pane right. Rebalance the horizontal run via `rex api call -s SESSION session.resize_pane ...` (for N panes p0…pN−1, set each border pi|pi+1 to ratio 1/(N−i) using the two block IDs). Keep panes ≥ ~40 columns; when the rightmost pane is under ~80 columns, split the tallest right pane down (`--split=below`) instead. Only resize the run you are extending.
- Put longer briefs in a file on the worker's host; for remote copy it there first (`rex cp brief HOST:path/`). Send one short kickoff line pointing at the brief, then Enter. Handle startup prompts (agy trust folder: Enter selects Yes; Claude trust prompt only for user-owned directories) with `capture`, `send`, and `send-key`.
- **Follow-ups**: reuse the same pane; read its `capture` first. While it is `working`, wait for `idle` or `blocked` before sending another prompt (answer a `blocked` prompt right away). Send one line with `rex send -b BLOCK 'TEXT'` then `rex send-key -b BLOCK enter` (same `-S`/`-s`); `send` adds no newline. Keep long or multi-line follow-ups in the brief file on the worker's host and send a one-line pointer instead of opening a new pane.

## Monitor

- After the kickoff, poll `rex block call -b BLOCK program_status` (with the same `-S`/`-s`): wait for `working`, then for `idle`, `done`, `blocked`, or `error`. When a worker reports no status, read `rex capture -b BLOCK --trim --unwrap` and inspect the pane. `rex wait` waits for process exit, not for a finished turn.
- Read the pane on every wake-up. Handle `blocked` prompts; Claude can look done while waiting for delegates, so check the pane and wait again. Report stalls, plan changes and finished batches. Never silently take over. Log failures in `/tmp/dispatch-<repo>-<topic>/ledger.md`. Stop after two with the same cause. Clarify misunderstandings once with the same worker. Retry missed boundaries once at higher effort. For a flawed approach, get an independent diagnosis before redispatch. Never silently downgrade.

## Verify and integrate

Inspect actual files, diffs and stray artifacts. Rerun checks and reproduce regression failures in a copy. Challenge findings once and report confirmed failures or withdrawal reasons.
Follow repository rules and publication scope. Review worker commits, rebase owned branches, rerun lint, types and full checks after conflict resolution. Fast-forward where permitted or submit a complete PR and wait for checks.
Stop helpers once finished. Close only the panes you created (`rex block close -b BLOCK`, with the same `-S`/`-s`), after integration. Leave the Rex session and server running.
