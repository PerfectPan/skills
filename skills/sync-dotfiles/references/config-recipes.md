# Config recipes

- For static files, put shared settings in a template and include local fragments conditionally. Keep personal shell setup, Git identity overrides and signing configuration local.
- For files the tool rewrites, use a `modify_` script. Read the current target on stdin and emit only the merged file on stdout. Apply shared keys, merge local overrides, preserve unknown keys and use backup runtime values only on first install. Check empty input and a second pass.
- For Claude settings preserve local permissions and hooks. For Codex preserve runtime trust, marketplace and client state. Keep generated agents and prompts out of the repo.
- Inspect rendered JSON with `chezmoi execute-template < <template> | jq empty`. Use a TOML parser for TOML. Verify modes separately. The `private_` prefix sets file permissions but leaves the source visible in Git.
- Put bootstrap steps in `run_once_`, preflight in `run_before_` and generated resources or runtime snapshots in `run_after_`. Order dependent hooks by numeric prefix. Keep template inputs stable throughout an apply.
