# Hooks on Windows, macOS, Linux; plugin commands with no sign-in

Claude Code 2.1.357, 2026-12-23. **Observed** = probed on Windows 11 (Git Bash present) only. **Read** = docs, binary or types text. Nothing about Claude Code ran on Linux or macOS: the PC's WSL Ubuntu 26.04.1 has no `claude` (observed), and nothing was installed there.

## 1. Which shell, which PATH

- Read ([hooks](https://code.claude.com/docs/en/hooks.md)): shell form (no `args`) runs `sh -c` on macOS and Linux, Git Bash on Windows, PowerShell on Windows without Git Bash. Binary: "'bash' uses Git Bash on Windows and /bin/sh, which may not be bash, elsewhere". So `"shell": "bash"` is not bash on Linux: no bashisms. Observed: WSL `/bin/sh` -> `dash`.
- Read: "Handlers run in the current directory with Claude Code's environment". "A hook process inherits the parent environment" minus some secrets (OTEL_*, OAuth token, scrub list).
- Inference from `sh -c`: non-login, non-interactive, so no profile file is read on macOS or Linux.
- Observed (Windows): hook shell is `login=no`, `$-` = `hBc`; a marker dir added to the PATH of the `claude` process reached the hooks (shell and exec form). Git Bash adds its own dirs in front.
- Read: the shell snapshot is for Bash tool commands ("Each Bash command first runs a snapshot"); hooks docs name no snapshot.
- So on macOS/Linux a `python` shim in `~/.local/bin` is found only if that dir is on the PATH of whatever started `claude` (or `env.PATH`):
  - Terminal (VS Code's integrated one too): the terminal shell's PATH. Ubuntu's `~/.profile` adds `~/.local/bin` only if the dir exists at login (observed in WSL: lines 25-27; dir absent, not on PATH).
  - VS Code started from Dock/launcher: read ([VS Code FAQ](https://code.visualstudio.com/docs/supporting/faq)): the editor resolves the shell environment by running the shell startup files. Unproven that the Claude extension's process gets it.
  - Claude Desktop: read ([desktop](https://code.claude.com/docs/en/desktop.md)): "check that your shell profile properly sets up PATH, and restart the desktop app". Which files it reads on macOS/Linux: not found.
  - A bare desktop launcher running `claude`: the graphical session's PATH. Unproven.

## 2. Ways to avoid the shim

- Per-platform command in one hook: **not found**. Searched the hooks docs' common and command-hook field tables, `claude-code.d.ts` (`PluginHookEntry` has only `command`, `args`), the binary schema text.
- Exec form (`args`): read: `command` resolved on PATH, spawned with no shell; `shell` ignored; `CLAUDE_CODE_SHELL_PREFIX` not applied. Observed: `${CLAUDE_PROJECT_DIR}` in `args` is substituted, bare `$CLAUDE_PROJECT_DIR` and `$HOME` stay literal (roster frontmatter uses the bare form). `${PROBE_PY}` as `command` is NOT expanded: `Executable not found in $PATH: "${PROBE_PY}"`. No fallback between names.
- `shell` field: only `bash` or `powershell` (needs `pwsh`/`powershell` on PATH).
- **Shell-form fallback** (works without any shim): `"$(command -v python || command -v python3)" -I -S "<script>" ...`
  - Observed, WSL dash with only `python3`: stdin passed through, exit 2 passed through; with neither name, exit 127 (`/bin/sh: 1: : not found`).
  - Observed, Windows, agent hooks via the engine: ran.
  - Limits: POSIX syntax, so fails on Windows without Git Bash. Keep `python` first: on Windows `python3` may be the Store alias (platform scout's area). A system whose `python` is Python 2 would pick it.
- **Per-PC env var**: observed: `env: {"PROBE_PY": "python"}` in `--settings` + shell form `"${PROBE_PY:-nope}" script` ran, in a settings hook and in agent hooks. The installer could write the interpreter into `env`; `${NAME:-python}` keeps a default. Shell form only.
- **Plugin `userConfig`**: observed: exec-form `"command": "${user_config.py}"` ran, value from `pluginConfigs["xprobe@inline"].options.py` in `--settings`. Read: plugin hooks only, exec form only (shell form errors); not for project agent frontmatter. Unset value: not probed.
- `${CLAUDE_PLUGIN_ROOT}`, `${CLAUDE_PROJECT_DIR}`: read: substituted in both forms and exported as env vars; `CLAUDE_PLUGIN_ROOT` only for plugin hooks. On Windows observed 2.1.346 (note 2026-12-13-plugin-hook-shell-and-placeholder).
- **`env.PATH`**: observed: reaches hooks in both forms and **replaces** PATH; `env` values are not expanded (`$PATH`, `${PATH}`, `~` arrive literal, `FOO=$HOME:${PATH}:~`). Exec form resolves `command` on the new PATH (`Executable not found in $PATH: "python"`). Read: same "as written" ([env-vars](https://code.claude.com/docs/en/env-vars.md)); Desktop ignores a settings `env` value for most variables its launch environment already sets ([settings-reference](https://code.claude.com/docs/en/settings-reference.md)). So it needs a full literal per-PC list.
- Plugin `bin/`: read: "on the Bash tool's `PATH`"; docs give no such promise for hooks. A weak probe (`command -v` in a hook found nothing, no control) is not evidence.
- **Agent frontmatter**: read: same hook format as settings ([sub-agents](https://code.claude.com/docs/en/sub-agents.md)); plugin agents' `hooks` are ignored. Observed through `--agents` JSON with `--agent` as main session (not a spawned file-based subagent): exec form with `${CLAUDE_PROJECT_DIR}`, `shell: powershell`, `onFailure: block`, env-var shell form and the fallback all worked. `--settings` `env` reaches them.

## 3. Missing program, PreToolUse

Observed (Windows), matcher on Glob (unset) and Grep (`block`):

| Form | `onFailure` unset | `onFailure: "block"` |
|---|---|---|
| shell: `nope-python3 x.py` | status 127 logged, tool runs | refused: `[nope-python3 x.py]: failed; blocking because onFailure is "block"` + `command not found` |
| exec | `failed to start`, tool runs | refused, same header + `Executable not found in $PATH: "nope-python3"` |

Read: any exit other than 0 or 2, or a failure to start, is a failure; `onFailure` needs 2.1.295+. Same rule documented for `sh -c`; macOS/Linux unprobed.

For this repo (inference from the above and the files):
- `plugins/lead/hooks/hooks.json` ends `; exit 0`: without `python` the merge gate silently passes, and `onFailure: block` would not change that.
- Frontmatter guards have `onFailure: block`, no trailer: on a `python3`-only PC every matched call is refused. `installer-dev`'s `check_edit.py` hook has no `onFailure`.

## 4. Plugin commands with no sign-in

Observed (Windows), scratch `CLAUDE_CONFIG_DIR`, `HOME`, `USERPROFILE`; no `ANTHROPIC_*` or token; `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`:
- `claude auth status` -> `"loggedIn": false` (exit 1).
- `claude plugin marketplace add anthropics/claude-plugins-official` -> exit 0, "declared in user settings".
- `claude plugin install mattpocock-skills@claude-plugins-official --scope user` -> exit 0.
- `claude plugin list` -> exit 0, 1.3.1, user, enabled. `marketplace list` -> exit 0.

So all three work signed out. Read ([discover-plugins](https://code.claude.com/docs/en/plugins/discover-plugins.md)): `owner/repo` clones over SSH if the SSH key authenticates, else HTTPS; a runner with no key falls back. Not run on Linux/macOS or a CI runner; git must be present.

## Probe

`claude -p --model haiku --effort low --permission-mode dontAsk --allowedTools "Bash(echo:*),Glob,Grep" --disallowedTools Agent --debug-file <log>` from the repo root with `--settings` / `--agents` / `--plugin-dir` scratch files, seven runs (a-g). `enabledPlugins` and known marketplaces unchanged afterwards.
