# Rex dispatch local notes

Copy this file to `~/.agents/rex-dispatch.local.md` and fill in the host,
session and agent details for this machine. Keep the filled file out of Git.

## Hosts and sessions

- `<host alias>` → Rex host label `<label>` (`ssh://<user>@<host>`).
  `rex hosts check --json` reports reachable; `rex -S <label> client ls` shows
  the user's Rex app client.
- Default remote session: `<session label>` on `<host>`.

## Agent launch commands (interactive TUI only)

Pass the full command after `--`; `rex split` does not load shell aliases.

- `<agent alias>`: `<interactive command and arguments>`
  <first-run prompt or trust note>
- `claude`: `claude`
- `codex`: `codex` (append `-c 'mcp_servers={}'` only if startup stalls; never `codex exec`)
