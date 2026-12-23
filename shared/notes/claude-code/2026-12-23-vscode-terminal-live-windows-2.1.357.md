# VS Code and Cursor terminals, live windows (Doofess/better-tui#17, 2026-12-23)

Continues 2026-12-23-vscode-terminal-background-sources-2.1.357.md ("Only a live window can settle").

Versions: Claude Code 2.1.357, VS Code 1.151.1 (5333c1dd67), Cursor 3.32.10, Windows 11 10.0.26300, better-tui at 143bdd2 (a copy of `plugin/`). All **observed** unless marked **read** or **not settled**.

Method: scratch `--user-data-dir` and `--extensions-dir`, `--disable-workspace-trust`, a folder-open task running a Node probe (env names, OSC 11, then claude), settings files edited from outside, CDP for VS Code. Claude ran on the real `~/.claude` (fallback: a scratch config has no login), no prompt sent. Scripts, logs, screenshots: `C:\Users\Home Office\AppData\Local\Temp\claude\s\582186495027\scratchpad\vsc17\` (`out\`).

## 1. storage.json
- A theme or panel-colour change: applied in the window 250-315 ms after the settings write, storage.json written 340-500 ms after it (not 2.5 s; that delay is startup only). Each write is a new file id (replace, not in place).
- First start: first write at 0.8 s has no theme; `themeBackground` at 2.3 s after launch. A terminal task started at about 6 s.
- `terminal.background` alone (user or workspace `colorCustomizations`) causes **no write**: storage never holds it.
- Its `theme` and `windowSplash.baseTheme` are only the base type (`vs`, `vs-dark`). **No theme name or id anywhere in the file** (searched the whole final file).
- Two windows: written; holds whichever window last opened or changed theme (opening window B, Quiet Light: B's colours 1.2 s later; then a user-theme change seen by A: A's; B's workspace change: B's). One entry for the app.
- A new window on a new, empty profile wrote that profile's default (Dark 2026) over the light values.
- Also holds `profileAssociations.workspaces` (folder URI -> profile id or `__default__profile__`), `userDataProfiles` (name, location), `windowsState.openedWindows`.

## 2. What a terminal's process can tell
VS Code task terminal, names: `COLORTERM`, `TERM_PROGRAM=vscode`, `TERM_PROGRAM_VERSION=1.151.1`, `GIT_ASKPASS`, `VSCODE_GIT_ASKPASS_EXTRA_ARGS`, `VSCODE_GIT_ASKPASS_MAIN`, `VSCODE_GIT_ASKPASS_NODE` (the editor's exe), `VSCODE_GIT_IPC_HANDLE`, `VSCODE_NONCE` (value not recorded). No `TERM`, no `CURSOR_*`.
- **User-data folder:** `VSCODE_GIT_ASKPASS_MAIN` = `<user data>\User\globalStorage\vscode.git\askpass\<hash>\askpass-main.js`. This corrects the earlier note (it said `resources\app`).
- **Window:** `VSCODE_GIT_IPC_HANDLE` = `\\.\pipe\vscode-git-<h>-sock`, `<h>` = first 10 hex of sha256(`c:\...\User\workspaceStorage\<id>\vscode.git`), lower-case drive letter. `<id>\workspace.json` names the folder. Matched 3 of 3 windows (**read**: git extension `createIPCServer(storagePath)`).
- **Profile:** not in env; `profileAssociations[folder URI]` gives it. So window -> folder -> workspace settings and profile.
- Terminal location (panel, editor, side bar): nothing in env.
- The pty host's parent chain carries `--user-data-dir=` only because it was passed.
- Cursor task terminal: only `COLORTERM`, `TERM_PROGRAM=vscode`, `TERM_PROGRAM_VERSION=3.32.10`, `VSCODE_NONCE`. No `VSCODE_GIT_*`, no `CURSOR_*`.
- **Not settled:** interactive (non-task) terminals (likely add shell-integration names); `.code-workspace` and no-folder windows; git extension or `git.terminalAuthentication` off (both names would go, **read**); why Cursor lacked the git names.

## 3. True background against the design's rule
Rule tested: `terminal.background` (theme or custom), else panel / editor / side bar colour. OSC 11, the CDP screenshot's commonest pixel and the CSS colour agreed in every case, and the rule predicted each.

| Case | Panel | Editor area | Side bar |
|---|---|---|---|
| Light Modern | #f8f8f8 | #ffffff | #f8f8f8 |
| Quiet Light | #f5f5f5 | #f5f5f5 | #f2f2f2 |
| Light 2026 | #fafafd | | |
| Solarized Light (sets terminal.background) | #fdf6e3 | #fdf6e3 | #fdf6e3 (side bar itself #eee8d5) |
| Dark 2026 (sets it) | #191a1b | | |
| user custom `terminal.background` #ffeedd | #ffeedd | #ffeedd | #ffeedd |

Panel only, all as predicted: user `panel.background`, the `[Light Modern]` form, workspace `terminal.background`, workspace `panel.background`, workspace `colorTheme`, a profile's own theme.
- A folder task followed `terminal.integrated.defaultLocation: editor`. Side bar set by seeding `views.customizations` in the scratch state.vscdb.
- **Not settled:** `window.autoDetectColorScheme` (Windows mode not changed).

## 4. What the user sees today (VS Code, Light Modern, `auto`)
- Claude Code: `systemTheme: OSC 11 response=rgb:f8f8/f8f8/f8f8 detected=light via=direct`.
- Ratio 4.5 (default), `out\q4-code-ratio4.5.png`: xterm darkens the dark palette; bar words 4.71-5.31:1, one icon glyph 4.36:1, separators 1.06:1, meter blocks unchanged.
- Ratio 1, `out\q4-code-ratio1.png`: 1.06-2.97:1; `main`, `-> 23h25m`, `$ 0.00` and the welcome's `Claude Code` are invisible.
- Zoom of both bars: `out\q4-code-bars-zoom.png`. Measured with `contrast.mjs <png> f8f8f8`.
- Icons are boxes: the mod took its font decision from the owner's `%APPDATA%\Code` settings while the scratch window used the default font. `VSCODE_GIT_ASKPASS_MAIN` would point it at the right folder.

## 5. Cursor
- `--remote-debugging-port is not supported in this build. Debugger switches work only in development builds.` (exit 1). So no screenshot and no measured contrast.
- Logged out (`auth_init_timeout ... likely logged out`); whether a sign-in screen covered the window could not be seen. The folder task still ran, 12.6 s after launch.
- `TERM_PROGRAM=vscode`. Claude: `systemTheme: OSC 11 query (via=direct) got no response`, so `auto` does not resolve light. The probe's own OSC 11 got none either.
- storage.json: `themeBackground` 8.5 s after launch, first `vs-dark #1e1e1e` then `vs #ffffff` 0.5 s later; a theme change written after 400-450 ms. `colorInfo` has `sideBarBackground`, no `panelBackground`.
- **Not settled:** Claude's debug log stops 2 s in, before SessionStart hooks, though Cursor's terminal transcript shows the welcome and prompt drawn (no status bar). Cause unknown.

## 6. File watch
SessionStart `watchPaths` on storage.json + FileChanged matcher `storage.json` (VS Code): fired `event=change` for 3 of 3 theme changes, 1.06-1.13 s after the settings write, the new colour readable.

## What the design gets wrong
1. "storage.json when it holds that same theme" cannot be done: the file names no theme. Options: always work from settings + theme file; or use storage.json only when its colours equal the theme file's. **Not settled:** the global `state.vscdb` key `colorThemeData` holds `settingsId` and the theme's colours (seen, 16 KB), but it is SQLite.
2. "Theme changes follow" needs more than storage.json: a `terminal.background`-only change never writes it. Watch user, profile and workspace settings too. And another window's change also fires the watch: recompute for this window, never copy storage.
3. "Which theme this window has" can be exact: hash `VSCODE_GIT_IPC_HANDLE` against `workspaceStorage`, then `profileAssociations`. The session's cwd is not needed.
4. The terminal's location stays unknowable: the colour is a guess between panel, editor and side bar (built-ins differ little: #f8f8f8/#ffffff, #f5f5f5/#f2f2f2; Solarized's `terminal.background` removes the difference).
5. Cursor: no panel colour in storage.json and no git names in the task terminal, so window and user-data folder need another route (`TERM_PROGRAM_VERSION` differs from VS Code's).

## Side effects on the real config
- `~/.claude` settings.json, themes, known_marketplaces.json: identical before and after.
- `~/.vscode/argv.json` rewritten by the first scratch launch: now `"enable-crash-reporter": false`, from the scratch `telemetry.telemetryLevel: off` (**read**: `updateCrashReporterEnablement`). The owner sets no telemetry level, so it was most likely `true`; VS Code re-syncs it at his next start (**read**, not observed).
- `~/.vscode-shared\sharedStorage\state.vscdb`: shared across user-data dirs in 1.151; 6 scratch folders now in the recently-opened list, plus `chat.sandbox.sourceId:` keys for the scratch settings paths.
- `~/.cursor\projects\c-Users-Home-Office-AppData-Local-Temp-claude-s-582186495027-scratchpad-vsc17-ws-cursor3-w\` left behind.
- Scratch probes: pass a telemetry level matching the owner's, or none, next time.
