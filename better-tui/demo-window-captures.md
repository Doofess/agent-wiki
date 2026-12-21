> Copied on 2026-12-22 from [claude-setup/demo-window-captures.md](../claude-setup/demo-window-captures.md), when better-tui moved to Doofess/better-tui (spec Doofess/claude-setup#480). Relative links below still point at claude-setup/ pages.

# Capturing a demo Claude Code window

How the lead and its agents learned to screenshot a real Claude Code window, from October 2026 on. Moved here on 2026-11-30 from the lead's auto-memory (entry `demo-session-screenshots`, written 2026-10-23 to 2026-10-24). Related: [session-cards mod](session-cards-mod.md), [sim 0005](../sim/0005-text-guards-get-bypassed.md).

## By hand (2026-10-23, Doofess/claude-setup PR #23, the README pictures)

- **Launch:** `wt -w new --size C,R --title <t> --suppressApplicationTitle -d C:\dev\claude-setup claude.exe "<prompt>"`.
- **Strip the tool shell's environment first,** or the demo is colourless and warns "Transcript saving is off": `NO_COLOR`, `CLAUDECODE`, `CLAUDE_PID`, `CLAUDE_CODE_CHILD_SESSION`, `CLAUDE_CODE_MESSAGING_*`, `CLAUDE_CODE_SESSION_*`, `CLAUDE_CODE_ENTRYPOINT`.
- **Capture with `PrintWindow(h, dc, 2)` after `ShowWindow(h, 4)`,** never `SetForegroundWindow` plus `CopyFromScreen`. The user may be in a fullscreen game, and a screen grab once caught the game instead.
- **Find the window with `EnumWindows` plus `GetWindowText`.** From PowerShell, `FindWindow($null, …)` passes "" and matches nothing, and `WindowsTerminal.MainWindowHandle` names only one of its windows.
- **Closing (superseded, see below):** kill the demo's `claude.exe`, matched by its command line, then send `WM_CLOSE` to the window. Never kill `WindowsTerminal.exe`: it hosts every window, the user's own session included.

## Through a shell (2026-10-24, the shell-parity check)

To start the demo through a shell (`pwsh -Command`, `cmd /c`, `bash -l -c "claude.exe ..."`), pass `--settings` as its 8.3 short path (`Scripting.FileSystemObject.GetFile(p).ShortPath`). There `GetTempPath()` returns `C:\Users\Home Office\...`, the shell splits it at the space, and the demo opens a "Settings Error, Fix with Claude" turn in bypass mode.

## The live-check skill (since 2026-10-24, PR #45)

The project skill `live-check` (`.claude/skills/live-check/capture.ps1`, `-Out <png> [-Columns N] [-Prompt word] [-Worktree <path>]`) does all of the above. Its SKILL.md holds the current procedure; read it there rather than here.

- Killing a demo during startup sets Claude Code's "fullscreen renderer didn't finish" flag, so the next launch uses the classic renderer once (2.1.31x, October 2026).

## Status bar pictures (October 2026)

- Better rendered from `statusbar.py` output as HTML, screenshotted with Playwright, with the Nerd Font loaded through `@font-face` from `C:/Windows/Fonts` and Campbell colours.
- At the time Playwright MCP blocked `file:` URLs and wrote only under `C:\dev\claude-setup`: serve the HTML (fonts copied beside it) with `python -m http.server`, set `zoom: 2` on the bar for 2x pictures, save the element screenshot straight into the worktree's `docs/images`, and delete `.playwright-mcp/` after.
- On 2026-11-30 setup-review round 1 noted that `statusbar.py --demo` prints the sample bar the docs use.

## Superseded on 2026-11-29: how a demo is stopped

#80 (Doofess/claude-setup@3d1d8a5) replaced "kill the demo's `claude.exe`". A demo is stopped only by `.claude/skills/live-check/stop-demo.ps1` as the whole command, with the literal `livecheck-<32 hex>` token that `capture.ps1 -Keep` prints, and `demo_guard.py` refuses every other way of stopping a process for the agents that preload live-check. Why: [sim 0005](../sim/0005-text-guards-get-bypassed.md), attempt 2. On 2026-11-30 setup-review round 1 found the old line still in the lead's auto-memory, which contradicted this; the memory entry was rewritten the same day.
