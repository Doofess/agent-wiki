# Theme and light-mode facts for statusbar.py and session-cards (2.1.337, 2026-12-06)

Engine 2.1.337 (`pwsh engine.ps1`). The installed d.ts is the 2.1.332 one ("Written by Claude Code 2.1.332"); the binary is 2.1.337. No live probe: all **read** from the binary (`rg -a`) and the d.ts, except where marked **observed**.

## 1. How a statusLine command learns the theme
- **The stdin JSON carries no theme or colour field** (read). The object builder lists: session/model/cwd/workspace, version, `output_style`, `cost`, `context_window`, `exceeds_200k_tokens`, `prompt_cache`, `fast_mode`, `effort`, `thinking`, `rate_limits`, `vim`, `agent`, `remote`, `pr`, `worktree`. No `theme`.
- **The theme is the `theme` setting**, resolved through the merged settings sources (`resolveSetting("theme","dark")`), default `"dark"` (read). It is NOT in `~/.claude.json` (observed: no key containing "theme" there). Observed: `~/.claude/settings.json` line 253 holds `"theme": "light"` on this PC today. The repo template `settings.json:5` has `"theme": "custom:clear"`. So a subprocess reads `theme` from user `~/.claude/settings.json`, then project `.claude/settings.json` and `settings.local.json` (project/local win), plus managed settings. Note the statusLine's cwd is the session cwd, so a project override is findable.
- **Values** (read, `XNt = ["auto", ...six]`, labels from the /theme picker): `auto` ("Auto (match terminal)"), `dark`, `light`, `dark-daltonized`, `light-daltonized`, `dark-ansi`, `light-ansi`, and `custom:<slug>`. A custom or plugin theme whose slug is unknown falls back to dark (`gIa(t)||"dark"`).
- **`auto` resolves in memory only:** `cachedSystemTheme() ?? i() ?? "dark"`. The cache is filled by an OSC 11 query of the terminal background (debug text "systemTheme: OSC 11 query ... got no response"; luminance `0.2126r+0.7152g+0.0722b > 0.5` => light); `i()` is the fallback from `COLORFGBG` (the var is in the engine's env-name list). The resolved value is written to no file and is on no stdin field. A subprocess can only repeat the guess: read `COLORFGBG` if the terminal sets it (Windows Terminal does not, as far as known; not probed), or query OSC 11 itself on a tty (a statusLine child has no tty: not probed). Practical: treat `auto` as unknown and pick a safe default, or avoid auto-dependence.
- Custom `custom:<slug>`: its `base` (see 4) decides; `light`-family bases make the resolved scheme light.

## 2. When the statusLine re-runs
- Class `ioe` (read). `setInputs` re-runs (300 ms debounce, `pBo=300`) when any of these changes: `tokenUsage, permissionMode, vimMode, mainLoopModel, runningRecipes, fastMode, effortValue, thinkingEnabled, prStatus, remoteSessionName, remoteSessionUrl, remoteSessionCostUsd, autoCompactWindow, remoteAutocompactState, flagsVersion, columns, rows, cwd, sessionName`, or a new `lastAssistantMessageId`. Plus a timer every `refreshInterval` seconds (min 1), plus a timer at the earliest rate-limit reset / prompt-cache expiry (+1 s).
- **`theme` is not in that list**: `/theme` alone does not re-run it (read). The new theme shows at the next trigger: an assistant message or the 60 s `refreshInterval`.
- **Each run is a fresh process** (`this.#e.execute(command, signal)` per run; read, not probed with a pid log). **Overlap:** `#k()` first calls `this.#c?.abort()` on the previous run's AbortController, so a new run supersedes (aborts) the running one; it does not queue or skip. A command started with `statusLine.command` change also resets the first-run flags. Not killed-tree behaviour on Windows: not probed.
- Workspace trust: the command is skipped with a warn when the folder is not trusted.

## 3. The mod API and colours (d.ts 2.1.332, read)
- `Color = ThemeKey | (string & {})` (d.ts:2238): "a theme key, which **follows the person's theme**, or any other string, a raw color (a name such as "red", or hex)". Used by `Text` `color`/`backgroundColor`, `Box` borders and background, `Button`, caret styles, `hover`.
- `ThemeKey` (d.ts:18027): `text, inverseText, inactive, subtle, suggestion, remember, success, error, warning, merged, claude, permission, planMode, autoAccept, promptBorder, bashBorder, ide, diffAdded, diffRemoved, diffAddedDimmed, diffRemovedDimmed, diffAddedWord, diffRemovedWord`. There is no `secondaryText`; use `inactive`/`subtle` or `dimColor` ("drawn in the theme's dim color", d.ts:17648).
- `dimColor` follows the theme too. Hover/Text styling can use keys, so a mod that uses only keys adapts to light and dark with no code.
- **No current-theme property, no theme-change event** found. What exists:
  - `$.config.list()` returns `ConfigRow[]`; `.find(r => r.key === "theme").value` reads the current theme setting string (d.ts:4116 example). It gives the string (`light`, `custom:clear`, `auto`), not the resolved scheme.
  - `on("config.set", { key: "theme" }, ...)` fires when the row is about to change from the /config menu or `$.config.set` (d.ts:5838). Unproven whether the `/theme` picker raises it (it is a local-jsx command).
  - `$.theme.set({ overrideColorScheme: 'light'|'dark', colors, backdrop })` is the mod's own theme layer (a backdrop, palette); not a reader. `overrideColorScheme` is readable only by the plugin that set it (d.ts:14666).
  - `RenderViewport` / `isColorless` (`NO_COLOR`) exist; no scheme field found (grep: `colorScheme|isDark|darkMode` only hit `overrideColorScheme`).
- A mod that needs light/dark can read the `theme` row once (and on `config.set`), but `auto` stays unresolved there as well.

## 4. Custom themes (`themes/clear.json`)
- **Surface:** `~/.claude/themes/<slug>.json`, selected by `"theme": "custom:<slug>"` (read: `INn() = <config dir>/themes`; `install.ps1:4104-4109` copies `themes/*.json` there). A plugin can also ship themes (manifest `themes`, `<plugin>:<name>`).
- **Schema** (read, loader): `{ "name"?: string, "base"?: one of the six built-ins, default "dark", "overrides": { <token>: colour } }`. An override key must exist in the base's palette, and the value must be `rgb(r,g,b)`, `#rrggbb`/`#rgb`, `ansi256(n)` or `ansi:<name>`; others are dropped silently. File size cap 262144 bytes.
- **Can it be light?** Yes: `"base": "light"` (or `light-ansi`/`light-daltonized`). Observed: `themes/clear.json` is `{"name":"Clear","base":"dark","overrides":{"userMessageBackground":"#0c0c0c","background":"#F2F2F2"}}`, a dark base with a light `background` override (a mixed theme). Whether a light-mode scheme is "light" for statusbar purposes then depends on the base AND overrides; the file's `base` is the only machine-readable hint.
- **Effect on 1 and 3:** (1) stdin still carries nothing; the subprocess sees only `custom:clear` and must read `~/.claude/themes/clear.json` itself to learn `base`. (3) ThemeKey colours resolve via `g9o(basePalette, overrides)`, so keys follow the custom theme automatically. `$.config.list()` returns the `custom:clear` string.
- Unknown: whether `clear.json`'s `background: #F2F2F2` with a dark base means dark text keys stay light-on-light (the `text` key is the dark base's near-white): that is the installed look and a likely hazard for any light-mode work. Not probed.

## 5. Mod runtime cost
- **Not the main heap:** a mod's hooks run in a separate "hooks worker" (binary: `HOOKS_WORKER_URL .../hooks-worker/hooks-worker.js`; errors "the hooks worker was replaced; the plugin stays loaded for its .catch", `unloadCrashed`; d.ts `HookFailure`: "its hooks worker ended under it"). Thread vs OS process not determined (no `new Worker(` match found with the URL; not probed).
- **Limits** (d.ts:7140-7210, `HookBudget`): a hook's own code time 10 s per dispatch; `ui.render` and `tool.list` `$` calls total 30 s per draw; `.catch` grace 1 s; linger 5 s after abort. A failing hook is skipped, reported by name; a throw or wrong shape in some events unloads the plugin (d.ts:6377-6381). `$.clock.every` stops at hot reload; `after` loops run until the old copy unloads (d.ts:4520-4530).
- **Memory:** "Locally nothing caps memory" is stated only for WebAssembly (set `maximum`); no documented JS heap limit for a mod found. A WASM loop that never calls an import "holds a processor core until Claude Code exits" (d.ts:4917).
- Relevant guidance for this repo: keep `ui.render` hooks cheap, avoid growing state copied per draw (the wiki's `promptTimes` hazard in engine facts), prefer `ThemeKey` colours over a computed palette.

## Not found / unknown
- Whether `/theme` picker raises `config.set` for a mod. Not probed (needs a live interactive session).
- Whether Windows Terminal sets `COLORFGBG` for the statusLine child, and whether the child inherits it.
- Whether a statusLine run's process tree is stopped on abort on Windows.
- The docs (code.claude.com statusline page) were not fetched; the binary is the stronger source.

## Follow-ups (2.1.337, 2026-12-06)

### A. How the statusLine command is launched on Windows
- **Through the MSYS bash, observed (hook proxy).** The statusLine runs through the same command-hook function as a `SessionStart` command hook (read: `Soi` calls `HX(statusLine, "StatusLine", ...)`; a `command` hook with no `shell` field defaults to `bash`: `(hook.shell ?? "bash")`). A probe project hook (`claude -p`, scratch folder `p1`) wrote `0=/usr/bin/bash`, `tilde=/c/Users/Home Office`, `$(echo hi)` expanded, `BASH_VERSION=5.3.15`, `MSYSTEM=MINGW64`, `SHELL=/bin/bash.exe`. So `claude.exe -> bash.exe -c <command>`. The statusLine itself was not run in a window (print mode never draws it), so this rests on the shared code path.
- **No launch-direct lever for statusLine.** Its schema is only `type, command, padding, refreshInterval, hideVimModeIndicator` (no `shell`). The env var `CLAUDE_CODE_<...>_BASH_PATH` (the one the engine's own error text names, "Or set ... to your bash.exe location") picks which bash.exe. Hooks have a `shell` field (bash default); `defaultShell` (`bash|powershell`) is only for `!` commands ("no Windows auto-flip"). Not found: any setting that spawns the statusLine command without a shell.
- **`~` depends on the shell:** bash expands an unquoted `~` to the MSYS path `/c/Users/Home Office` (observed). `python -I -S ~/.claude/statusbar.py` works because bash expands it first and the Windows python accepts the MSYS-style path.
- Cost: the ~33 ms audit figure was not re-measured here.

### B. Does `/theme` raise a mod's `config.set`?
- **Unproven; the binary suggests no.** The theme provider's default saver is `Wke("theme", value, storage)`, called directly (`onThemeSave` prop: `o = (l) => a ? a(l) : Wke("theme", l, s)`), not through `$.config.set` (which dispatches `config.set` with origin `{kind:'plugin'}`). The d.ts says `config.set` fires "from the menu or a plugin's `$.config.set`" (the /config menu). No dispatch from the picker's saver was found.
- **No live probe:** `capture.ps1 -Then` refuses every slash command but `/context`, and a picker needs arrow keys. It would need an interactive session with a logging mod on `config.set`, a `/theme` pick, and a read of the log.

### C. `auto`'s resolved value
- **In memory only** (read): `cachedSystemTheme()` is set by `setSystemTheme` from the OSC 11 reply (debug log text `systemTheme: OSC 11 response=... detected=light|dark`) and re-set on a terminal theme-change subscription (`subscribeThemeChange`). Resolution: `auto` -> `cachedSystemTheme() ?? COLORFGBG-derived ?? "dark"`. Never written to settings, `~/.claude.json` or env.
- **Not exposed to mods:** `$.config.list()` returns the setting (`"auto"`); the d.ts has no resolved-scheme reader, no key-to-colour lookup, no theme-change event (greps for `resolvedTheme|currentTheme|systemTheme|themeColor` find nothing for mods; `ThemeColorName`/`ThemeColors` belong to `$.theme.set`, a write). A mod cannot read a resolved hex for a key; it can only paint with a key and let the engine resolve it.
- Only side channel: the OSC 11 line in a `--debug-file` log (not a stable API; not probed in a window).
