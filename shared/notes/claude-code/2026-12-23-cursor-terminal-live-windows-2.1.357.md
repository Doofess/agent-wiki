# Inside a Cursor terminal, second live round (Doofess/better-tui#17, 2026-12-23)

Corrects 2026-12-23-vscode-terminal-live-windows-2.1.357.md sections 2 and 5 for Cursor.

Versions: Claude Code 2.1.357, Cursor 3.32.10 (commit 0d3b96e46c, VS Code base 1.147.0, xterm 6.1.0-beta.304), Windows 11 26300, plugin copy from the main checkout. **Observed** unless marked **read**, **inferred** or **not settled**.

Method: scratch `--user-data-dir` and `--extensions-dir`, `--disable-workspace-trust`, folder-open tasks, no input, no telemetry setting, signed out. From the second run on, Cursor's own `--skip-onboarding` flag (**read**: in its CLI argument table), which hides the sign-in screen without signing in. Pictures by PrintWindow of my own PID. Scripts and output: `C:\Users\Home Office\AppData\Local\Temp\claude\s\582186495027\scratchpad\vsc17-cursor\` (`run.mjs`, `probe.mjs`, `cl.mjs`, `out\`).

## The first round's blind spot
Without the flag, a signed-out Cursor covers the whole window with a Log In / Sign Up screen (`out\p0-late-0.png`). Tasks still run behind it, but the terminal is never put on screen, so nothing answers a colour query.

## 1. Git variables
- **10 of 10 terminals** (8 probes, early and started 50 s later; 2 Claude runs, by their `terminal=cursor`) had `GIT_ASKPASS`, `VSCODE_GIT_ASKPASS_EXTRA_ARGS`, `_MAIN`, `_NODE`, `VSCODE_GIT_IPC_AUTH_TOKEN`, `VSCODE_GIT_IPC_HANDLE`. Also `VSCODE_NONCE`, `COLORTERM`, `TERM_PROGRAM=vscode`, `TERM_PROGRAM_VERSION=3.32.10`. No `CURSOR_*`, no `TERM`.
- The git extension is **on while signed out**: `Git.log` "Using git ... 2.55.0", `exthost.log` "Extension activated success: vscode.git".
- Why round 1 lacked them: **not settled**, not reproduced. Likely a race (**inferred**). **Read** (`extensions\git\dist\main.js`): the variables are set through `environmentVariableCollection` only after activation has found git and made the IPC server, whose token Cursor reads and writes in SecretStorage with a 5 s timeout; a terminal keeps the environment it was created with. Round 1 also set telemetry off, not repeated here.
- **Read:** they are also absent with `git.enabled` false, with no git found, and in an untrusted workspace (`untrustedWorkspaces.supported: false`). `git.terminalAuthentication` or `useIntegratedAskPass` off removes the askpass names; the IPC handle comes from the IPC server and should stay.

## 2. From a terminal to its window
- Chain: probe `node.exe` -> `Cursor.exe --type=utility ... --user-data-dir="..."` (pty host) -> `Cursor.exe` main (has `--user-data-dir` only if passed) -> whatever launched it.
- **User-data folder:** NOT from the askpass variables. In Cursor `VSCODE_GIT_ASKPASS_MAIN` = `<program>\resources\app\extensions\git\dist\askpass-main.js` and `_NODE` = `<program>\Cursor.exe` (VS Code 1.151.1 puts `_MAIN` under user data). Routes: the utility parent's `--user-data-dir` (Electron appends it to child processes even when not passed: **observed** on the Claude desktop app, **inferred** for Cursor), else `%APPDATA%\Cursor`.
- **Window:** `VSCODE_GIT_IPC_HANDLE` = `\\.\pipe\vscode-git-<h>-sock`; `<h>` = first 10 hex of sha256(`c:\...\User\workspaceStorage\<id>\vscode.git`), lower-case drive. Matched (`b5cbfa8439`). Same rule as VS Code (**read**: `createIPCServer(storagePath)`).
- `workspaceStorage\<id>\workspace.json` = `{"folder":"file:///c%3A/..."}`.
- `storage.json`: `profileAssociations.workspaces[folderUri]` = profile id or `__default__profile__`; `windowsState.lastActiveWindow.folder` and `.openedWindows` (empty with one window); `backupWorkspaces.folders`.
- Without the git variables nothing in env names the window or folder but the cwd (`PWD`).
- **Not settled:** hand-opened terminals, several windows, no folder, `.code-workspace`.

## 3. OSC 11
`terminal.integrated.windowsUseConptyDll` defaults **false** in Cursor and **true** in VS Code 1.151.1 (**read**, both workbench bundles). Cursor Light:

| ConPTY | terminal on screen | OSC 11 | DA1 reply |
|---|---|---|---|
| system (default) | yes (2 terminals) | **no reply**, nor OSC 10 | `?61;6;7;21;22;23;24;28;32;42c` |
| bundled dll | yes (2 terminals) | `rgb:fcfc/fcfc/fcfc` | `?61;4c`, **arrives before** the OSC replies |
| bundled dll | no (hidden behind another task) | no reply | `?61;4c` |

- XTVERSION is answered in all (`xterm.js(6.1.0-beta.304)`), after DA1.
- **Read:** xterm's `_handleColorEvent` answers only with a theme service, which exists once the terminal is opened on screen.
- Claude Code got **no reply in both settings** (`systemTheme: OSC 11 query (via=direct) got no response`, `XTVERSION: no reply`). With the dll, the cause is likely the early DA1 reply ending Claude's wait (**inferred**). So `auto` does not learn the background in Cursor.
- The reply `#fcfcfc` equals the theme's `terminal.background`.

## 4. SessionStart, and the log that stopped
- `claude --init-only` run in the Cursor terminal: SessionStart hooks ran (a user hook, the probe's), better-tui's module loaded, `classic.SessionStart settled`. No prompt.
- Interactive `claude` in the untrusted scratch folder: draws the "Trust this folder?" dialog (`out\c0-first-0.png`); the debug log ends at `showSetupScreens()` and stayed 12251 bytes for 24 s. So hooks there need trust, as anywhere. Trust was not accepted.
- Round 1 ran in a trusted folder, so the dialog does not explain its stop at +0.4 s. **Not settled**: interactive SessionStart in a trusted folder inside Cursor was not rerun.
- With the variables present Claude reports `env: terminal=cursor`; in round 1 without them it reported `terminal=vscode`.

## 5. Telling the editors apart
- `TERM_PROGRAM=vscode` in all (**read**: Cursor's workbench hard-codes it).
- Best: `VSCODE_GIT_ASKPASS_NODE`'s file name (`Cursor.exe`, `Code.exe`; `Devin.exe` for Windsurf), or "cursor" in `_MAIN`.
- Without git variables: the parent processes' exe name. `TERM_PROGRAM_VERSION` (Cursor 3.x, VS Code 1.x) is a weak hint. `PATH` is no help: this PC's PATH holds both editors' `bin` folders.
- `CURSOR_TRACE_ID`: third-party detectors use it; absent from all signed-out task terminals.
- **Windsurf** (all **read**, not installed here): renamed **Devin Desktop** on 2026-06-02 ([FAQ](https://docs.devin.ai/desktop/devin-desktop-faq)). `Devin.exe`; user data `%APPDATA%\Devin\` (legacy `%APPDATA%\Windsurf\`, still read); extensions `~/.devin/extensions/` (legacy `~/.windsurf/extensions/`); shared config `~/.codeium/`. So settings should be `%APPDATA%\Devin\User\settings.json` (**inferred**). Program folder `%LOCALAPPDATA%\Programs\Devin` or a `Windsurf` folder for older installs ([docs](https://docs.devin.ai/desktop/getting-started)). `TERM_PROGRAM`: not in the docs found; `vscode` by inheritance (**inferred**, third-party code agrees). Default theme: **not found**. Claude Code's detection strings say `windsurf`, so it may not know a `Devin` path (**inferred**).

## 6. Files and themes
- `%APPDATA%\Cursor\User\settings.json`, `User\profiles\<id>\settings.json`, `User\globalStorage\storage.json`, `User\workspaceStorage\<id>\`, workspace `.vscode\settings.json`; user extensions `~/.cursor/extensions` (**read** `dataFolderName: .cursor`). Built-in themes: `<program>\resources\app\extensions\theme-cursor\themes\`, plus the usual `theme-*` folders.
- Default `Cursor Dark`; light default `Cursor Light` (**read**: `COLOR_THEME_DARK/LIGHT`).
- **Every Cursor theme sets `terminal.background`, equal to its panel and side bar** (**read**), so the terminal's place does not change the colour:

| Theme | terminal | editor |
|---|---|---|
| Cursor Dark, Dark Classic, Dark Colorblind | #141414 | #191919 |
| Cursor Dark Midnight | #191c22 | #1e2127 |
| Cursor Dark Cool | #11141A | #16191E |
| Cursor Dark High Contrast | #0A0A0A | #0A0A0A |
| Cursor Light, Light Colorblind | #FCFCFC | #FFFFFF |
| Cursor Light High Contrast | #FCFCFC | #FCFCFC |

- `storage.json` holds: `theme` (`vs`/`vs-dark`), `themeBackground` (the **editor** colour, not the terminal's), `windowSplash.colorInfo` (foreground, background, editor, title bar, activity bar, side bar, status bar; **no panel or terminal colour, no theme name**), `layoutInfo`, `profileAssociations`, `windowsState`, `backupWorkspaces`, telemetry ids.

## The check only the owner's signed-in Cursor can settle
Paste into a terminal opened by hand in Cursor (PowerShell):

```powershell
Get-ChildItem Env: | Where-Object Name -match '^(VSCODE_|CURSOR_|TERM_)|^COLORTERM$' | Sort-Object Name | ForEach-Object Name; "TERM_PROGRAM=$env:TERM_PROGRAM"; "TERM_PROGRAM_VERSION=$env:TERM_PROGRAM_VERSION"
```

## Left on the PC outside the scratch folder
- `~/.cursor\projects\c-Users-Home-Office-AppData-Local-Temp-claude-s-582186495027-scratchpad-vsc17-cursor-ws-{c0,c1,o0,o1,p0,s0,s1}\` (7 folders, Cursor's canvas type files). Not removed.
- `~/.cursor\argv.json`: unchanged (same SHA-256 `cf4574f7...`, mtime 2026-10-11, `enable-crash-reporter: true`).
- Unchanged: `%APPDATA%\Cursor` (to depth 3), `~/.vscode-shared\sharedStorage`, `~/.claude\settings.json`, `known_marketplaces.json`, the better-tui theme files (mtimes before today). No scratch project entry in `~/.claude.json`, no transcripts under `~/.claude\projects`.
- Claude ran on the real `~/.claude` (fallback: a scratch config has no login). The user's own SessionStart hook (marshell) ran twice, on the two `--init-only` runs; what it records was not checked.
- `%TEMP%\vscode-typescript` was touched during the round.
- The scratch Cursors had default telemetry (no setting, as asked), so may have sent some (**inferred**).
- No Cursor or probe process left running; only PIDs I started were stopped.
