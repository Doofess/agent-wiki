# From a window's settings to its terminal background, outside VS Code (Doofess/better-tui#17, 2026-12-23)

Continues 2026-12-23-vscode-terminal-background-sources-2.1.357.md and -live-windows-2.1.357.md.

Versions: Claude Code 2.1.357, VS Code 1.151.1 (5333c1dd67), Cursor 3.32.10 (base 1.147.0), Windows 11 10.0.26300, engine facts dated 2026-12-23. No editor window was opened.

Marks: **observed** = a file on this PC was read or a probe ran; **read** = minified workbench bundle / xterm / d.ts text; **not settled**.
Bundle: `<app>\out\vs\workbench\workbench.desktop.main.js`; minified names below are 1.151.1's.

## 1. Default theme

- **read** (VS Code bundle): `Mu.COLOR_THEME_DARK="Dark 2026"`, `COLOR_THEME_LIGHT="Light 2026"`, `HC_DARK="Default High Contrast"`, `HC_LIGHT="Default High Contrast Light"`. `workbench.colorTheme` default = `Yt?LIGHT:DARK`, `Yt` = running in a browser, so desktop = **Dark 2026**. `preferredDarkColorTheme` = Dark 2026, `preferredLightColorTheme` = Light 2026, HC ones the two HC ids.
- **read**: `window.autoDetectColorScheme` default false; `window.autoDetectHighContrast` default **true** (an OS high-contrast mode picks the preferred HC theme).
- **observed**: `product.json` declares no default. VS Code's has `onboardingThemes` (Dark 2026 first): a picker list, not a default. Cursor's has no theme key at all.
- **read** (Cursor bundle): `Cursor Dark`, `Cursor Light`, same two HC ids.
- **Across versions**: no file declares the default. Only the bundle constant does (27-32 MB; `$.fs.read` caps at 4 MiB a call). Practical rule (inference, older versions not examined): by product and by which ids `theme-defaults` contributes (`Dark 2026` present -> it; else Dark Modern). `colorThemeData.settingsId` (section 6) is what was actually applied.
- **read**: configured theme not found -> VS Code falls back to the default of the current type (Light 2026 / Dark 2026).

## 2. Setting value -> theme file

- **read** (`fromExtensionTheme`): the setting holds the **settings id** = `contributes.themes[].id`, else `label` (after NLS substitution), else the file's basename. `uiTheme` (missing = `vs-dark`) gives the base type: `vs` light, `vs-dark` dark, `hc-black` hcDark, `hc-light` hcLight. `path` is relative to the extension folder.
- **read** (`findThemeBySettingsId`, `z9t`): old values are mapped first: `Default Dark Modern`->`Dark Modern`, `Default Light Modern`->`Light Modern`, `Default Dark+`->`Dark+`, `Default Light+`->`Light+`, `Experimental Dark`/`VS Code Dark`->Dark 2026, `... Light`->Light 2026. First match wins.
- **observed**: every built-in theme has an `id`; labels are `%key%` (resolve via `package.nls.json`; matters only for a theme with no id, e.g. ms-vscode.powershell's `PowerShell ISE`). A translated label for an id-less theme under a language pack would be the value (**read**; not tested).
- **observed** built-ins: VS Code `<exe dir>\<commit>\resources\app\extensions\theme-*`; Cursor `<exe dir>\resources\app\extensions\theme-*` (no commit folder). The exe is `VSCODE_GIT_ASKPASS_NODE` (live note). With two commit folders (mid-update), pick the one whose version matches `TERM_PROGRAM_VERSION` (inference).
- **observed** extensions: `~/.vscode/extensions/extensions.json` (Cursor `~/.cursor/extensions`), entries with `relativeLocation` and `location`. Folder name = `product.json` `dataFolderName`.
- **read** profiles: `<user data>\User\profiles\<location>\settings.json` and `extensions.json`, each replaced by the default profile's when `useDefaultFlags.settings` / `.extensions` is set. `storage.json` `userDataProfiles` has `{location, name, useDefaultFlags?}`, `profileAssociations.workspaces` maps folder URI -> location or `__default__profile__` (**observed** on the first round's copy).
- Gaps: a disabled extension still sits in extensions.json (its theme is not registered by VS Code); `--extensions-dir`, portable mode and remote windows move the folders.

## 3. Theme file forms and fallbacks

- **read** (`zBr`): `.json` is parsed as JSONC. `include` (relative to the including file) loads first, the includer's `colors` override. `"default"` as a value deletes the inherited key. A non-string is skipped. A string that is not `#`-hex becomes **red** (`Color.fromHex(x) || Color.red`).
- **read** (`WBr`, `lmn`): a non-`.json` theme is a tmTheme plist. Its scope-less `settings` map `background` -> `editor.background` only (also foreground, selection etc.). A JSON theme with a `settings` array, or `tokenColors: "file.tmTheme"`, goes the same way; the latter runs after `colors` and so can override `editor.background`. **No tmTheme carries terminal, panel or side bar colours.**
- **read** (class `IXe`, the terminal's colour):
  `terminal.background`, else editor area: `editor.background`; panel: `panel.background`; any other place (side bar, auxiliary bar): `sideBar.background`.
  With `workbench.experimental.modernUI` (default **true**) a theme's `modernSideBar.background`, if set, replaces the side bar colour (no built-in theme-defaults file sets it, **observed**).
  Cursor's (class `ZPt`): same, location 0 or 2 -> sideBar, else panel.
- **read** registry defaults (used when theme and custom colours lack the key):

| Key | vs | vs-dark | hc-black | hc-light |
|---|---|---|---|---|
| terminal.background | null | null | null | null |
| editor.background | #ffffff | #1E1E1E | #000000 | #ffffff |
| panel.background | = resolved editor.background (custom included) | same | same | same |
| sideBar.background | #F3F3F3 | #252526 | #000000 | #FFFFFF |

- **observed** built-ins (includes followed; `-` = absent) terminal / panel / editor / sideBar:
  Light 2026 -/#FAFAFD/#FFFFFF/#FAFAFD; Dark 2026 #191A1B/#191A1B/#121314/#191A1B; Light Modern -/#F8F8F8/#FFFFFF/#F8F8F8; Dark Modern -/#181818/#1F1F1F/#181818; Light+ and VS Light -/-/#FFFFFF/-; Dark+ and VS Dark -/-/#1E1E1E/-; HC Dark -/-/#000000/-; HC Light none of the four; Quiet Light -/#F5F5F5/#F5F5F5/#F2F2F2; Solarized Light #FDF6E3/-/#FDF6E3/#EEE8D5; Solarized Dark -/-/#002B36/#00212B; Abyss -/-/#000c18/#060621; Kimbie -/-/#221a0f/#362712; Monokai -/-/#272822/#1e1f1c; Monokai Dimmed -/-/#1e1e1e/#272727; Red -/-/#390000/#330000; Tomorrow Night Blue -/-/#002451/#001c40.

## 4. workbench.colorCustomizations

- **read** (`setCustomColors`, `getThemeSpecificColors`): plain `key: "#hex"` apply first, then every key shaped `[...]` with an object value that matches the theme, on top. So a matching `[Theme]` value beats a plain one, whatever scope each came from.
- A key may hold several `[A][B]`. Each name is matched against the **settings id**: exact; `[Name*]` prefix; `[*Name]` suffix; `[*Name*]` contains (`[*]` matches all). Several matching keys apply in object order, later wins.
- Value `"default"` = the registry default (skips the theme's colour). Invalid hex = red.
- **read** (`mergeContents`): scopes merge **key by key, recursively into `[..]` objects**: default < user < workspace < folder; the more specific wins per leaf. Same for any object setting.
- A non-default profile's settings.json **replaces** the default profile's as "user" (no merge), except application-scoped settings and keys listed in the default profile's `workbench.settings.applyToAllProfiles`, which come from the default profile (**read**).
- Multi-root: workspace settings live in the `.code-workspace` file's `settings` (not tested).

## 5. Colour values and alpha

- **read** (`parseHex`): `#rgb`, `#rgba`, `#rrggbb`, `#rrggbbaa` (short forms double each digit). No `#` or another length = invalid = red. A wrong hex digit counts 0.
- **read** xterm: the background keeps its alpha; `.xterm-viewport`/scrollable element are styled with it, `.terminal-outer-container` paints `var(--vscode-terminal-background, var(--vscode-panel-background))` (side bar variant alike) over the part's own background. An OSC 11 answer **drops the alpha** (`toColorRGB`).
- **Not settled**: the pixel colour on screen with alpha (how many of those layers stack, and the WebGL canvas). Needs a live window. Estimate meanwhile: composite over the place's colour.

## 6. colorThemeData and SQLite

- **observed** (first/second round scratch `vsc17\inst\r2q2\user-data\User\globalStorage\state.vscdb`, copied; 188 KB, journal mode `delete`): table `ItemTable`, key `colorThemeData`, 16 KB JSON: `id` (`vs vscode-theme-defaults-themes-light_modern-json`), `label`, `settingsId`, `colorMap` (panel #f8f8f8, editor #ffffff, sideBar #f8f8f8, no terminal key), `extensionData`, `themeTokenColors`, `semanticTokenRules`.
- **read** (`toStorage`, `internalSetColorTheme`, `applyTheme`): stored at profile scope (default profile = the global db; other profiles their own) on every non-preview theme set, including a restore. `colorMap` is the theme's only, **without** colorCustomizations; a customisation change does not rewrite it. It is the last window's theme for that profile, not necessarily this window's. Flush delay to disk **not timed**. Workspace dbs are not where it goes.
- **observed** probe: `probe-nodesql: hooks module did not load: cannot import "node:sqlite" ...: a hooks module imports its own files by relative path and "claude-code", nothing else`; the same for `bun:sqlite`; `claude plugin validate` fails both the same way. In a loaded mod: `Bun=undefined process=undefined require=undefined` (a worker environment of its own, per the debug log).
- **observed**: `$.fs.read(db, {as:'bytes', offset:0, length:16})` returned `{"base64":"U1FMaXRlIGZvcm1hdCAzAA=="}` ("SQLite format 3"). So a mod can get the bytes (4 MiB a call) and would parse SQLite itself, or call `$.process.run` with an outside tool (not probed).
- Commands: `claude plugin validate <probe>`; `claude -p --model haiku --permission-mode dontAsk --allowedTools Read --disallowedTools Agent --plugin-dir ctl --plugin-dir nodesql --plugin-dir bunsql --debug-file probe.log "reply with ok"` from the repo root.

## 7. Cursor

- **observed**: `%LOCALAPPDATA%\Programs\cursor\resources\app`, `product.json` `nameShort Cursor`, `dataFolderName .cursor`, `vscodeVersion 1.147.0`. Same `contributes.themes` layout. Extra built-in `theme-cursor` (`id` = `label`); its `theme-defaults` still uses ids `Default Dark+`, `Default Light Modern` etc.
- **observed** theme-cursor terminal/panel/editor/sideBar: Cursor Dark #141414/#141414/#191919/#141414; Cursor Light #FCFCFC/#FCFCFC/#FFFFFF/#FCFCFC; Midnight #191c22 (editor #1e2127); Cool #11141A (editor #16191E); HC themes #0A0A0A, #FCFCFC. All set terminal.background.
- Default **Cursor Dark** / **Cursor Light** (read). The z9t-style id mapping differs from VS Code's: do not apply VS Code's to Cursor (`Default Dark Modern` is a real id there).
- Still open from the live note: Cursor's task terminal had no `VSCODE_GIT_*`, so install, user-data folder and window need another route.

## Recommended order

1. `TERMINAL_BACKGROUND`, if set.
2. VS Code terminal: user-data folder from `VSCODE_GIT_ASKPASS_MAIN`, install from `VSCODE_GIT_ASKPASS_NODE`, window folder from `VSCODE_GIT_IPC_HANDLE`, profile from `storage.json`.
3. Merge settings: built-in defaults < profile's (or default profile's) settings.json, with all-profile keys < workspace.
4. Theme id: with `autoDetectColorScheme`, the preferred light or dark one by the OS mode (ask the OS with `$.process.run`, or take `storage.json`'s base type, which follows the last window); else `colorTheme`; unset = product default. Apply the old-id map (VS Code only).
5. Find it in the built-in extensions, then the profile's extensions.json. Not found: the default of the same light/dark kind.
6. Load the include chain (JSONC; tmTheme gives editor.background only); honour `"default"`.
7. Lay colorCustomizations on: plain keys, then matching `[..]` keys.
8. `terminal.background`, else by `terminal.integrated.defaultLocation`: editor.background, panel.background, or sideBar.background, with the registry defaults of section 3.
9. Pass over an unparseable value and fall back (VS Code would show red).
10. `storage.json` and settings files are change signals; `colorThemeData` is not needed (only worth a SQLite reader if themes turn out not to be findable).

## Known gaps
- Terminal's real location (moved terminal, side bar) is unknowable.
- OS high contrast (on by default) and a theme under preview are not followed by the steps above.
- Unsaved/`--extensions-dir`/portable/Insiders layouts, remote windows, disabled extensions, extensions' `configurationDefaults` or theme colour overlays.
- Alpha on screen; follow-system switching live; Cursor's window identity.
- Default theme on other VS Code versions is a hard-coded rule.

## Probe notes
Real config (`~/.claude`), from the repo root; `settings.json` + `known_marketplaces.json` hash identical before and after; repo clean. One headless haiku run left its transcript under `~/.claude/projects/C--dev-better-tui/`. Scratch: `...\scratchpad\vsc17-themes\`.
