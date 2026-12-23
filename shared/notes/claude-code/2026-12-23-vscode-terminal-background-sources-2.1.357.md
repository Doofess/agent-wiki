# Can a mod learn VS Code's terminal background at session start? (Doofess/better-tui#17, 2026-12-23)

Versions: Claude Code 2.1.357, VS Code 1.151.1 (commit 5333c1dd67), Cursor 3.32.10 (base 1.147.0), Windows 11 10.0.26300. Windsurf not installed. Marks: **observed** = a probe ran or a file on this PC was read; **read** = source, binary or d.ts text; **documented** = vendor or third-party page. Builds on 2026-12-13-mod-bg-colour-sources-2.1.346.md and windows/2026-12-06-light-backgrounds-and-bg-query.md.

## Answer
1. Yes, more exactly than light/dark: VS Code writes its current theme's colours to `%APPDATA%\Code\User\globalStorage\storage.json`. It is an internal, undocumented file.
2. The engine gives a mod nothing new: with `auto` it has no resolved scheme or RGB.
3. With `/theme` Auto in a default VS Code, Claude Code resolves the real light/dark; better-tui falls back to dark. They disagree.

## The engine
- **observed** (headless ConPTY from VS Code's own node-pty, `ELECTRON_RUN_AS_NODE`, no window; the host answered `ESC]11;?` with `rgb:f8f8/f8f8/f8f8` as xterm would; `--settings {"theme":"auto"}`, TERM_PROGRAM=vscode, repo root):
  - bundled conpty.dll (`useConptyDll: true`, VS Code's default): `systemTheme: OSC 11 response=rgb:f8f8/f8f8/f8f8 detected=light via=direct`.
  - Windows' own ConPTY (`useConptyDll: false`): `systemTheme: OSC 11 query (via=direct) got no response`; the query never reached the host. A plain child confirmed it: DA1 answered, OSC 11 not.
- **read**: `terminal.integrated.windowsUseConptyDll` schema default is `true` in VS Code 1.151.1, `false` ("preview") in Cursor 3.32.10. Neither user settings file on this PC sets it. So in a default Cursor, `auto` most likely gets no answer and draws dark.
- **read**: VS Code's xterm answers OSC 11 with its theme background (`_handleColorEvent`, `themeService.colors.background`), which is the location-aware terminal background below. So the 2026-12-06 "VS Code answers OSC 11" claim holds in source.
- **read** (2.1.357 d.ts): no resolved theme or background field. Greps for `systemTheme`, `colorScheme`, `resolved theme`, `light or dark` found only `$.theme.set`'s `overrideColorScheme` (the app's look, not the terminal). `$.config.list` theme row is the setting string (observed on 2.1.346, not re-probed).
- **read** (mod): `TERM_PROGRAM` set, so `readBackground` returns undefined unless `TERMINAL_BACKGROUND` is set; `themeBackground('auto')` = `#0C0C0C`. `light*` or a light-base custom theme = `#f6f5f3`. No mismatch hint either (`hintTheme` needs a read background). This PC's theme is `custom:better-tui-dark`, so both draw dark here.

## Sources a mod could read
All through `$.fs` (absolute paths, observed 2.1.346) and `$.env`.

### A. storage.json (VS Code's own cache)
- **observed** here: `theme: "vs-dark"`, `themeBackground: "#002451"`, `windowSplash: {baseTheme, colorInfo: {editorBackground, sideBarBackground, panelBackground, ...}}`. Matches the user's `workbench.colorTheme` (Tomorrow Night Blue). 4 KB, mtime 2026-12-19.
- **read** (`PartsSplash._savePartsSplash`): written 2.5 s after startup and after a theme change or layout change; colours come from `getColor`, so built-in and extension themes, `colorCustomizations` and `autoDetectColorScheme` are already applied.
- Terminal background (**read**, `getBackgroundColor`): `terminal.background` (theme or `colorCustomizations`), else by where the terminal sits: editor area = editor background, panel = `panelBackground`, side bar = `sideBarBackground`. `terminal.background` is **not** in storage.json (Solarized Light sets it, equal to its editor colour; 2026 Dark sets it).
- Wrong or missing: one entry for the whole app, so the last window to save wins (windows with different workspace themes); the terminal's location is not knowable for certain (`terminal.integrated.defaultLocation` says only the default); undocumented keys that can change; VS Code's state write is deferred (timing not tested); Remote-SSH/WSL/containers have no client file; Insiders, VSCodium, portable and `--user-data-dir` use other folders.
- Cursor **observed**: `theme`, `themeBackground` `#181818`, `colorInfo` with editor and side bar colours but no `panelBackground`; mtime 2026-11-30.

### B. User settings.json
- `workbench.colorTheme` (a settings id, not a path), `window.autoDetectColorScheme` (default false, **read**), `workbench.preferredLightColorTheme` / `preferredDarkColorTheme` (defaults "Light 2026" / "Dark 2026"), `workbench.colorCustomizations` (global or per `"[Theme]"`).
- Unset `colorTheme` = default "Dark 2026" (**read**). With autoDetect on, the OS mode picks, and no env var or file gives a mod the OS mode (`$.process.run` of `reg query ...Themes\Personalize` could; not tried).
- **observed** here: VS Code sets `colorTheme` only, plus `minimumContrastRatio: 1`; Cursor sets `autoDetectColorScheme: true` only.
- Profiles keep their own `User\profiles\<id>\settings.json`; which one the window uses is not in env.

### C. Workspace settings
- `.vscode/settings.json` (or a `.code-workspace`) can override theme and `colorCustomizations` (**read**: window-scoped keys; not tested). The session's cwd need not be the opened folder; a `.code-workspace` path is not in env.

### D. Theme files
- Built-ins: `<install>\<commit>\resources\app\extensions\theme-*\`; extensions': `~/.vscode/extensions/<id>/`, listed in each `package.json` `contributes.themes`. Files are JSONC with `include` chains (Light 2026 > light_modern > light_plus > light_vs); some extension themes are tmTheme XML.
- A mod can find the install: in VS Code's terminal `VSCODE_GIT_ASKPASS_MAIN` points inside `resources\app` (**read**, git extension; absent when `git.terminalAuthentication` or `git.enabled` is off). Without it the commit-named folder must be listed.
- Theme values with no `panel.background` take registry defaults the mod would have to hardcode.

## Contrast with light/dark only (#f6f5f3)
**observed** by calculation with `plugin/hooks/colour.ts`'s `palette()`, all 46 word and mark roles (chips left out). Theme backgrounds **read** from 1.151.1's theme files (includes followed).

| Terminal background | Where | Light fallback: lowest | Under 4.5 | Dark fallback: lowest |
|---|---|---|---|---|
| #ffffff | Light+, VS Light, HC Light | 4.91 | 0 | 1.00 |
| #fafafd | Light 2026 (default light) | 4.71 | 0 | 1.04 |
| #f8f8f8 | Light Modern panel | 4.62 | 0 | 1.06 |
| #f5f5f5 | Quiet Light panel | 4.50 | 0 | 1.09 |
| #f2f2f2 | Quiet Light side bar | 4.38 | 23 (marks and `claude`) | 1.12 |
| #fdf6e3 | Solarized Light | 4.55 | 0 | 1.08 |

- A neutral grey of #f4f4f4 is the first to fail (4.46). So light/dark only is enough for every built-in light theme with the terminal in the panel; third-party themes greyer than #f5f5f5 were not surveyed.
- Under the dark fallback all 46 are under 4.5 on every light background, as sent.
- **read**: VS Code and Cursor default `terminal.integrated.minimumContrastRatio` to 4.5, and xterm applies it to truecolor foregrounds too (half the ratio for dim; some block and powerline glyphs excluded). So a default user likely sees the dark-fallback text darkened and legible; with ratio 1 (this PC) it is unreadable. Meter blocks may stay as sent.
- Claude Code's own light theme colours were not measured here.

## Cursor and Windsurf
| | TERM_PROGRAM | User settings (Windows) | Evidence |
|---|---|---|---|
| Cursor 3.32.10 | `vscode` | `%APPDATA%\Cursor\User\settings.json` | **read** bundle (`e.TERM_PROGRAM="vscode"`); path **observed** |
| Windsurf, now Devin Desktop | `vscode` (third party only) | `%APPDATA%\Devin\User\settings.json`, legacy `%APPDATA%\Windsurf\User\` | path **documented** (docs.devin.ai/desktop/devin-desktop-faq); TERM_PROGRAM only from a third-party PR (github.com/fcreme/TerminalStyles/pull/108); vendor docs silent |

- `TERM_PROGRAM` alone does not tell the forks apart. `VSCODE_GIT_ASKPASS_NODE` holds the editor's exe path (**read**), so it can; `CURSOR_TRACE_ID` is Cursor's (name in the Claude Code binary; not checked live). The mod's `vscodeFont` reads only `Code\`, so in a fork today it reads VS Code's font setting.
- A window opened from a VS Code terminal may inherit `TERM_PROGRAM=vscode` (not tested).

## Only a live window can settle
- Claude Code in a real VS Code terminal resolving light (the probe stood in for xterm).
- What the screen shows with contrast ratio 4.5.
- How soon storage.json updates after a theme switch or an OS mode flip, and its content with two windows.
- Cursor: whether `auto` gets an OSC 11 answer; its real `TERM_PROGRAM`. Windsurf: both, on a PC that has it.

## Options (choice open)
1. **Theme setting only, say so.** Keep the code; the docs and a VS Code hint tell the user to pick Light or Dark in `/theme`, not Auto (or set `TERMINAL_BACKGROUND`). Gaps: manual; does not follow OS switching; a hand-picked theme can be wrong. Cost: a hint line and docs.
2. **Draw with theme keys when VS Code plus `auto`.** Claude Code resolves the scheme, so both agree with no file reads. Gaps: no RGB; nothing where ConPTY drops the query (Cursor by default); the mod's own colours have no key; built-in light contrast not measured. Cost: a second colour table and its tests.
3. **Read storage.json** (plus `terminal.background` from user settings). Exact RGB, covers extension themes and autoDetect, can reuse the FileChanged watch. Gaps: those listed under A. Cost: one parser and fork folder detection, small; also a decision on whether a VS Code read may rewrite the shared `better-tui-light`/`dark` theme files, which Windows Terminal sessions use too.
4. **Settings plus theme files.** Documented keys and theme format. Gaps: OS mode under autoDetect, workspaces, profiles, registry defaults. Cost: largest (theme lookup, includes, defaults).

## Probe notes
- Real config (`~/.claude`): theme, `enabledPlugins`, `known_marketplaces.json` and the two generated theme files were identical before and after. Two interactive `claude` runs under node-pty, exited by `/exit`, no prompt sent; no new transcript. Scratch probe files removed. No VS Code or demo window opened.
