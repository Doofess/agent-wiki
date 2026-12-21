> Copied on 2026-12-22 from [claude-setup/session-cards-mod.md](../claude-setup/session-cards-mod.md), when better-tui moved to Doofess/better-tui (spec Doofess/claude-setup#480). Relative links below still point at claude-setup/ pages.

# session-cards mod: loading and live checks

History of how `mods/session-cards` is loaded and checked, October 2026. Moved here on 2026-11-30 from the lead's auto-memory (entry `session-cards-mod-live-check`, written 2026-10-23 to 2026-10-26). The engine facts it found are in [Claude Code engine facts](../shared/claude-code-engine-facts.md), under Mod surfaces. Related: [demo window captures](demo-window-captures.md).

## Loading (from 2026-10-23, PR #17)

- The mod loads from `CLAUDE_CODE_PLUGIN_DIRS` in the installed settings, which `install.ps1` points at `<repo>/mods/session-cards`.
- Running a worktree's `install.ps1` points it at the worktree instead. So after a merge, run main's `install.ps1` again before removing the worktree. As of Doofess/claude-setup@3d1d8a5 CLAUDE.md's Install section still says so.

## Live checks

- **Without restarting (October 2026):** copy `.claude-plugin`, `hooks` and `types` into `~/.claude/dev-mods/<session id>/<mod>/`, the plugin-authoring skill's watched folder. Delete the copy afterwards. As of 3d1d8a5 the live-check skill holds this procedure; read it there.
- **A worktree's bar and mod without merging:** start the demo with `claude.exe --settings <file>` whose `statusLine.command` points at the worktree's `statusbar.py` and `env.CLAUDE_CODE_PLUGIN_DIRS` at the worktree's mod. Since PR #45 (2026-10-24) `capture.ps1 -Worktree <path>` does this, and `engine.ps1 -Pattern <regex>` searches the engine binary.
- **Probing a fresh demo window:** start it with `claude.exe --plugin-dir <probe mod folder>`; the probe can log what `next(e)` returned.

## Changes made because of what the engine allows

- **2026-10-24, the colour round (PRs #24 to #26):** the mod's "You ran" card was removed, because the engine draws its own echo row for a typed slash command whatever the hook returns.
- **2026-10-24, the second-row layout:** the mode is on no event, so `statusbar.py` reads it from the transcript's last `{"type":"permission-mode","permissionMode":…}` line (last 64 KiB) and writes the label width into the overflow record (`label`). After Shift+Tab it lags until the turn ends.
- **2026-10-25, PR #54:** the mod draws the turn-end line's ` · N shell(s) still running` itself, ending a shell on its task notification (`prompt.submit` origin `task-notification`).
- **2026-10-26:** the user asked why cards don't always appear. The README then listed which commands raise `CommandOutput` (see the engine facts).
- **The user's question about the agent list:** they asked whether the mod's agent rows could replace the background-agent list under the prompt. The API's `RenderComponent` has no entry for it (2.1.308). Before answering again, check `RenderComponent` in the current build's `claude-code.d.ts`.
