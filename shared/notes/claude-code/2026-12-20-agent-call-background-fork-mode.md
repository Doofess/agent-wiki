# Why Agent calls in a demo run in the background (Claude Code 2.1.353, 2026-12-20)

Answer: fork mode, on by default, drops `run_in_background` from the Agent tool's schema and starts every non-`web-fetch` subagent the main conversation spawns in the background. The model's "no run_in_background setting" is true. The agent file's `background: false` cannot override it. Fix: `CLAUDE_CODE_FORK_SUBAGENT=0`.

## Evidence
- **read** docs sub-agents ("Run subagents in foreground or background"): "With nothing configured, a subagent other than web-fetch that Claude spawns from your main conversation starts in the background." Interactive terminal: "to let Claude wait for a subagent, turn off fork mode, which is on by default". "Let Claude wait": `{"env":{"CLAUDE_CODE_FORK_SUBAGENT":"0"}}` in settings.json. Frontmatter `background` only keeps a subagent in the background ("true"); false does not force foreground.
- **read** docs env-vars: CLAUDE_CODE_FORK_SUBAGENT "Set to 0 to turn fork mode off". CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1 also removes `run_in_background` from Bash/PowerShell/subagent tools and Ctrl+B (heavier: also affects shells).
- **read** binary, byte 118838705: "Spawns by the run_in_background value the model passed; all count as unset while the parameter is not offered (background tasks disabled, or subagents forced into the background: in a terminal, the desktop app or the VS Code extension, or with CLAUDE_CODE_FORK_SUBAGENT=1)". Byte 113366870: "In this session the tool has `run_in_background` always on, so it isn't listed as a parameter." (The binary's code is not greppable as source; only string tables.)
- Not the cause: the template `C:\dev\claude-setup\settings.json` env (only CLAUDE_CODE_NATIVE_CURSOR, ..._PROMPT_SUGGESTION) and `~/.claude/settings.json` env set none of these; capture.ps1 strips CLAUDE_CODE_* from the env and sets no fork or background var.

## Probe (observed)
Copy of the live-check folder in the scratchpad, patched with one line after `$cfg['remoteControlAtStartup'] = $false`: `$cfg.env.CLAUDE_CODE_FORK_SUBAGENT = '0'` when `$env:PROBE_FORK0` is set. Project folder `C:\dev\livecheck-scratch\scout-fork\proj` with `researcher` (`background: false`, haiku, Read). Same capture both times: `-Tools -Lead scout-fork -Project proj -Rows 40 -Wait 30 -Prompt "Use the Agent tool in the foreground (not in the background), with run_in_background set to false, to start the researcher agent, then say what it answered."` (dontAsk, default).
- Control (no env): `Ran Subagent -> researcher ... done 0s 4k` then `Backgrounded agent (down to manage - ctrl+o to expand)`, model: "the Agent tool here has no run_in_background setting". Then a later `Agent "Run researcher agent" finished` row.
- With `CLAUDE_CODE_FORK_SUBAGENT=0` in the demo's `--settings` env: `Ran Subagent -> researcher ... done 0s 4k` then `Done (3.9k tokens)`, answer "pong" in the same turn, no Backgrounded line.
Pictures: scratchpad `fork-probe\control.png`, `fork-probe\fork0.png`.

## Smallest demo-only change
In capture.ps1, put `CLAUDE_CODE_FORK_SUBAGENT = '0'` in the demo's settings `env` (the same `$cfg['env']` mechanism as TERMINAL_BACKGROUND/NO_COLOR), for `-Tools` demos or a new switch; a process env var does not work, as capture.ps1 strips `CLAUDE_CODE_*`. Note: a launcher's `env` is dropped when `$cfg` already has an `env` key (merge is per top-level key), so put it in `$cfg.env` itself. A demo that wants a background row keeps today's default.

## Unknown
Whether `Agent` with `run_in_background: true` reappears in the schema under fork-off (not probed; docs imply yes). Hold behaviour (`hold.py`) in a foreground agent not probed.
