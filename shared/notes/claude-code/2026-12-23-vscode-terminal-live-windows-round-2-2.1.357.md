# VS Code terminals, live windows, round 2 (Doofess/better-tui#17, 2026-12-23)

Continues `2026-12-23-vscode-terminal-live-windows-2.1.357.md` (round 1) and `2026-12-23-vscode-terminal-background-sources-2.1.357.md`.

Versions: VS Code 1.151.1 (5333c1dd67), Claude Code 2.1.357, Windows 11 10.0.26300 in dark mode (`AppsUseLightTheme=0`), no contrast theme. All dated 2026-12-23. **observed** = a probe ran; **read** = shipped source text only.

Method: round 1's, with scratch `--user-data-dir`, `--extensions-dir`, `--disable-workspace-trust` and also `--shared-data-dir` (read in `mainImpl.js`, `appSharedDataHome`; observed: the owner's `~/.vscode-shared` state did not change). No telemetry setting. Terminals opened with CDP Input keys (Ctrl+Shift+`), a probe typed into them. Scripts and logs: `C:\Users\Home Office\AppData\Local\Temp\claude\s\582186495027\scratchpad\vsc17\` (`r2*.mjs`, `envprobe.mjs`, `out2\`). `VSCODE_PORTABLE` does nothing on an installed build (observed: argv.json was still the owner's; **read**: a product with `target` never counts as portable).

## 1. Which theme the window takes with "follow the system"

Renderer's rule (**read**, `getPreferredColorScheme`; **observed** as below):
1. `window.autoDetectHighContrast` (default **true**) and the app sees high contrast: `preferredHighContrastColorTheme` or `preferredHighContrastLightColorTheme`.
2. else `window.autoDetectColorScheme`: `preferredDarkColorTheme` or `preferredLightColorTheme`.
3. else `workbench.colorTheme`.
The chosen setting is then resolved as usual, so a workspace value of **that key** wins.

Observed (user: colorTheme Quiet Light, preferred light Solarized Light, dark Monokai, HC Red, HC light Tomorrow Night Blue; theme told by the workbench's CSS colours):
- auto on, system dark: Monokai.
- auto on + workspace `colorTheme`: ignored. Workspace `preferredDark/LightColorTheme`: wins.
- `autoDetectColorScheme` set in workspace settings only: honoured.
- app told it is light: Solarized Light; with workspace `preferredLightColorTheme`: that one.
- `window.systemColorTheme: light` with auto on: no effect (`themeSource` stays `system`). With auto off: `themeSource=light`, workbench theme unchanged (still `colorTheme`). In workspace settings: ignored (`themeSource` stayed `system`). So it cannot be used to flip the theme. **read**: `updateSystemColorTheme` forces `system` when auto is on.
- High contrast (faked): HC wins with auto on **and** off; with `autoDetectHighContrast: false` the normal rule applies.
- On Windows, under high contrast, dark or light is **not** the apps mode: it is `nativeTheme.shouldUseInvertedColorScheme` (**read**: `getColorScheme`; **observed**: inverted true gave Red, false gave Tomorrow Night Blue).
- Defaults when unset (**read**): `Dark 2026`, `Light 2026`, `Default High Contrast`, `Default High Contrast Light`.

The light and contrast sides were faked in the scratch instance's main process only (`--inspect`, `Object.defineProperty` on `nativeTheme`, then `emit('updated')`). Setting `themeSource` does not hold: VS Code resets it on the next theme change.

For an outside process: `HKCU\...\Themes\Personalize\AppsUseLightTheme` (0 = dark, observed) and `HKCU\Control Panel\Accessibility\HighContrast\Flags` bit 0 (**read**: Windows' HCF_HIGHCONTRASTON). `storage.json` `theme` (`vs` / `vs-dark`) followed every case above, for whichever window wrote last.

**Not settled:** that registry 1 gives the light theme (Windows not switched); how a contrast theme maps to "inverted".

## 2. What a hand-opened terminal's process has

Default shell pwsh. Names added over the environment VS Code was started with (all observed):

| Case | GIT_ASKPASS + three `VSCODE_GIT_ASKPASS_*` | `VSCODE_GIT_IPC_HANDLE` |
|---|---|---|
| shell integration on / off | yes | yes |
| multi-root `.code-workspace` | yes | yes |
| no folder | yes | yes (random, matches nothing) |
| `git.terminalAuthentication: false` | **no** | **yes** |
| `git.useIntegratedAskPass: false` | **no** | **yes** |
| `git.enabled: false`, git never on in that workspace | no | no |
| `git.enabled: false` after it was on there | no | **yes** (persisted) |

- Always: `COLORTERM`, `LANG`, `TERM_PROGRAM`, `TERM_PROGRAM_VERSION`; `CHROME_CRASHPAD_PIPE_NAME` while the crash reporter was on.
- Shell integration on: `VSCODE_INJECTION`, `VSCODE_PYTHON_AUTOACTIVATE_GUARD`. Off: `VSCODE_NONCE` instead. Neither says anything about the window.
- This corrects round 1's read that both git names go with terminal authentication off. **read** (git extension `getTerminalEnv`): the IPC server's variable is unconditional.
- The persisted case: the git extension's environment collection is kept per workspace; with git off at start it is never cleared (**read**, inferred). The hash still names the right folder.
- Hash check (first 10 hex of sha256 of `c:\...\workspaceStorage\<id>\vscode.git`) matched every folder and multi-root case, including two windows at once. No-folder: no match.

When the handle is missing, or useless:
- cwd: the folder (observed); multi-root: the folder picked in the quick pick; no folder: the home folder. A user can change it.
- Parent chain: node, pwsh, a `Code.exe` utility (pty host), main `Code.exe`. **One pty host served all four windows** (same PID), so the chain names no window. Both `Code.exe` command lines carry `--user-data-dir`, but it was passed here (**not settled** for a default install).
- `storage.json` `windowsState`: `openedWindows` listed every open window's folder or workspace once a second window opened; after only the first window opened it was absent, and after a restart it holds the earlier run's. It can be matched against cwd, no more.
- No other variable led to the window (values holding the scratch path: `PWD`, and the askpass two).
- So with git off and never on: **nothing** reliably identifies the window.

## 3. Multi-root and no-folder windows

| Window | `workspaceStorage\<id>\` | `profileAssociations` |
|---|---|---|
| folder | `workspace.json` = `{"folder": "file:///..."}` | `workspaces[<folder URI>]` |
| multi-root | `workspace.json` = `{"workspace": "file:///...code-workspace"}` | `workspaces[<.code-workspace URI>]` |
| no folder | only `state.vscdb`, **no `workspace.json`** | `emptyWindows[<id>]`, `<id>` also the `Backups\` folder name (13 digits) |

Values: `__default__profile__` or the profile's `location` (e.g. `-677dbf6e`), with names in `userDataProfiles`. All observed.

**In a multi-root window a folder's `.vscode/settings.json` `workbench.colorTheme` is ignored; the `.code-workspace` `settings` block's wins** (observed: Solarized Light in the folder did nothing, Monokai in the workspace file applied).

## 4. Watches and profile switch

SessionStart hook returning `watchPaths`, FileChanged matcher `settings.json|storage.json`. Claude ran on the real `~/.claude` as `-p --input-format stream-json` with nothing written to stdin (no prompt, no model turn), in an untrusted scratch folder with `--settings`, `--permission-mode dontAsk --disallowedTools Agent`. Not an interactive session: that would have stopped on the trust dialog. All observed; events came about 0.7 s after the write.

| Change | Fired |
|---|---|
| workspace settings alone (in place) | change |
| profile settings, not yet existing, created | add |
| profile settings alone, changed | change |
| `terminal.background` alone, user settings / workspace settings | change / change (`storage.json` not written) |
| file replaced by rename, then changed in place | change / change |
| deleted, then created again | unlink / change |
| file absent at start, its folder present | add |
| **file whose folder was absent at start**, created, then changed | **nothing** |
| VS Code's own write (Toggle light/dark) | settings file, then `storage.json` |
| window switches profile, either way | **`storage.json` only** |

A profile switch changed exactly two files in user data and shared data (caches and logs left out): `User\globalStorage\storage.json` (`profileAssociations`, `themeBackground`) and that window's `workspaceStorage\<id>\state.vscdb`. No settings file.

**Not settled:** a watch on a `.code-workspace` file; a profile that uses the default profile's settings (`useDefaultFlags`).

## What the design gets wrong
1. "The light or dark theme the system's mode picks" is incomplete: high contrast comes first (on by default), and there the dark/light choice is not the apps mode.
2. With follow-system on, `workbench.colorTheme` at every level is ignored; the preferred keys are resolved, workspace first.
3. "Workspace settings" in a multi-root window is the `.code-workspace` file's `settings`, not a folder's `.vscode/settings.json`.
4. `VSCODE_GIT_ASKPASS_MAIN` as the way to the user-data folder fails with `git.terminalAuthentication` or `useIntegratedAskPass` off, while the pipe handle stays. The hash can then be tried against each known editor's `workspaceStorage` (it covers the full path).
5. A no-folder window has a handle that matches nothing: fall back to the user or profile settings; with several empty windows on different profiles it is a guess.
6. A watch on `<folder>/.vscode/settings.json` sees nothing when `.vscode` does not exist at session start.
7. `storage.json` must stay watched: it is the only file a profile switch touches that a watch can use.

## Left on the PC outside the scratch folder
- `~\.vscode\argv.json`: before the first launch `"enable-crash-reporter": false` (round 1's side effect); after the last, `true`. Rewritten once, at 16:04:48 local, by the first scratch launch. The crash reporter id is unchanged.
- VS Code's taskbar jump list (`%APPDATA%\Microsoft\Windows\Recent\CustomDestinations\1ced32d74a95c7bc.customDestinations-ms`) was rewritten by the scratch instances and names scratch folders, not the owner's recent ones. **read**: VS Code rebuilds it from its own recent list at its next start. `8346f26264213ffa.customDestinations-ms` also changed and names the scratch path; its app was not identified. Round 1 changed the jump list too, most likely.
- `~\.claude\projects\C--Users-Home-Office-AppData-Local-Temp-claude-s-582186495027-scratchpad-vsc17-cc-q4\` (an empty `memory\`). No project entry in `~\.claude.json`. The installed mods ran in that session (one telemetry POST in the debug log).
- Unchanged (hashes or content compared): `~\.claude\settings.json`, `known_marketplaces.json`, the two better-tui theme files, `%APPDATA%\Code` user settings and `storage.json`, `~\.vscode-shared` state.
- The scratch instances ran with VS Code's default telemetry level, as no setting was given.
- No process left running. Two instances with `--inspect` did not end on `Browser.close`; their own main PIDs were stopped.
