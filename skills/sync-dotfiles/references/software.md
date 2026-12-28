# Software channels

The checkout's `AGENTS.md` states which channel each group of tools takes and why, and its Brewfile header lists the current assignment. This reference carries what neither file holds: running `brew bundle`, and auditing, adding, moving or removing a tool.

| Channel | Declared in | Reaches the machine through | Updated by |
| --- | --- | --- | --- |
| Homebrew formulae and casks | `Brewfile`, which apply writes to `~/Brewfile` | `brew bundle`, run by hand | `brew bundle` or `brew upgrade` |
| VS Code extensions | `vscode` entries in `Brewfile` | `brew bundle`, run by hand | `brew bundle`, or VS Code itself |
| Rust tools installed with cargo | `cargo` entries in `Brewfile` | `cargo install <crate>`; `brew bundle` fills in missing ones when it can see cargo | `cargo install <crate>` |
| Tools the bootstrap script owns | `.chezmoiscripts/run_once_install-deps.sh` | The script, on first apply and again whenever its content changes | Each tool's own update command |
| Tools the bootstrap script installs only when its command is missing | `Brewfile`, plus the command check in the script | The script, or `brew bundle` | `brew upgrade`, or the tool's own updater when it ships one |
| Tools set up by their own installer, such as autojump under `~/.autojump` | The shell configuration that loads each layout | That installer | That installer |

## Run `brew bundle`

1. Preview: `brew bundle check --file=~/Brewfile --verbose` changes nothing and lists the formulae, casks and cargo entries it would install or upgrade. Read three things in its output. When this shell cannot see cargo (`command -v cargo` prints nothing), every `cargo` entry shows as missing and step 2 would install the `rust` formula, so confirm with `command -v cargo` before reading the list as real misses. Formulae from a tap that is not trusted still appear in the list, and the warning names the `brew trust` command to pass on to the user. Installed VS Code extensions always show as satisfied, even though step 2 would reinstall them.
2. Install from the file: `brew bundle --file=~/Brewfile`. Without `--file`, Homebrew reads `Brewfile` in the current directory only, and `--global` reads `~/.Brewfile`, which apply does not write.
3. Add `--no-upgrade` to install missing entries only. It also leaves already installed VS Code extensions alone; without it, `brew bundle` reinstalls every listed extension.
4. Skip by name the entries the machine already has through another channel: `HOMEBREW_BUNDLE_BREW_SKIP="herdr autojump"` for formulae, `HOMEBREW_BUNDLE_CASK_SKIP=rex-app` for casks. `brew bundle` goes by Homebrew's install records, so a copy from an official installer is invisible to it. For a formula the result is a second copy. For a self-updating cask the existing app is adopted into Homebrew's management, which silently moves the tool to a new channel.
5. Report what was installed, skipped and failed. A warning that a `cargo` entry cannot be checked for upgrades leaves the installed version in place, and the failed command printed under the warning shows the cause.

## `brew bundle cleanup`

It removes installed entries the Brewfile does not declare, across formulae, casks, taps, VS Code extensions and cargo crates, and keeps libraries that declared entries depend on. It then resets Homebrew's trust store to the `trusted:` entries in the Brewfile, so trust the user granted by hand is lost, and finally runs `brew cleanup` for old versions and caches.

Run it only on the user's explicit request. Without `--force` it prints "Would uninstall" lists and exits with status 1 when there is anything to remove; on a terminal it asks instead. Show the lists to the user before adding `--force`.

## Audit, add or move a tool

- Audit: before treating a tool as absent, look on every channel: `brew list`, `code --list-extensions`, `cargo install --list`, the tool's own install directory, and the shell configuration that loads it. A tool missing from one list is often present through another.
- Remove an entry from the Brewfile only with the user's confirmation, since the file is shared by every machine and another one may rely on the entry.
- Add or move: declare a tool on the channel it arrived on, a `cargo` entry for a crate installed with cargo, a `brew` entry for a Homebrew package.
- Cargo is not declared. On a machine that manages Rust with rustup, install rustup before the first `brew bundle`, because step 2 would otherwise install the `rust` formula beside it.
- When an install fails, report the error from its log and leave the tool on its current channel.

Done when every Brewfile entry resolves to an installation on the machine through the channel it declares, and each entry that does not is listed with its reason.
