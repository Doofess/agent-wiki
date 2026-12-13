# Refresh before the status-bar port: mod StatusLine, live reads, theme, overflow sharing (engine 2.1.346, 2026-12-13)

Engine 2.1.346 (`engine.ps1`, binary `C:\Users\Home Office\.local\bin\claude.exe`, builtAt 2026-12-11T11:58:12Z). Re-checks the four 2026-12-06 notes (2.1.337). Marks: **observed** = a probe ran on 2.1.346; **read** = d.ts or binary text only.

Sources. The d.ts that `engine.ps1 -Types` printed was 2.1.341's (the engine writes a version's d.ts when the plugin-authoring skill first loads). A dontAsk `claude -p` probe loading that skill wrote the real one: `%TEMP%\claude\bundled-skills\2.1.346\c4851b548031a41b799bb1381c6f6fef\plugin-authoring\types\claude-code.d.ts` (header "Written by Claude Code 2.1.346"). I diffed 337 (`...\2.1.337\126d28b0...`) -> 341 -> 346. Probe files: `...\scratchpad\sbprobe\` (plugin `plug/`, outputs `out*/`, a Shift+Tab sender `shifttab.py`); the config.set probe ran with `CLAUDE_CONFIG_DIR` pointed at a scratch folder, so `~/.claude/settings.json` was not touched (mtime checked, `theme` still `custom:clear`). The wiki's Changelog fetch (WebFetch of CHANGELOG.md, first 100 kB only, summarised by a model) covers 2.1.339-2.1.346.

**Binary note.** In 2.1.346 `claude.exe` the JS functions are not searchable text: `rg -a` finds only string constants and a property-name table (`cachedSystemTheme`, `setSystemTheme`, `commitUserThemes` at 106706654 are names in that table, with no code beside them). The 337 function offsets (`eXl`, `ZU`, `Mii`...) cannot be re-read; every item below leans on the d.ts, string constants and probes.

## What changed since 2.1.337

1. **A live permission-mode reader exists, and the 337 notes missed it** (it is in the 337 d.ts too: `EngineState`, d.ts 346 line 7312). `$.state.get({ plugin: 'engine', key: 'mode' })` -> `{ value, version }`. **Observed** in a window demo (probe mod with a StatusLine hook, `capture.ps1 -Keep`, then my own script writing Shift+Tab key events to the demo console):
   - `on('state.set', { plugin: 'engine', key: 'mode' }, ...)` fired on each Shift+Tab with `{ plugin, key, value, previous }`: bypassPermissions -> auto -> default -> acceptEdits -> plan -> bypassPermissions -> auto (values are settings spellings: `default acceptEdits plan auto dontAsk bypassPermissions`).
   - A StatusLine hook that did `await $.state.get(...)` inside `ui.render` was re-drawn by itself: the render log was written 4 ms after each event (`t` 1797178249463 vs event 1797178249459). No timer, atom or `invalidate`. d.ts: "A `get` made while a `ui.render` hook draws subscribes that instance".
   - At start-up `-p` also answers (`dontAsk`, version 1). The label width table (bypass 27 cells and so on) can now be keyed off this value instead of the transcript's last `permission-mode` line.
   - Same `EngineState` also has `focus` ('focused'|'blurred'|'unknown'; observed `focused` in the window demo, `unknown` in another), `plugins`, `rules`, `servers`, and new in 341-346 `cellPixels` (cell size in pixels as the terminal last said it, `undefined` in tmux). No effort, model, theme or colour key in it.
2. **BaseHookInput (`classic.*` hooks) gained `model` and `context_window.context_window_size`** (346 d.ts 1242-1254, absent in 341). **Observed** on `classic.Stop`: `{"perm":"dontAsk","effort":{"level":"medium"},"model":"claude-haiku-5-5","cw":{"context_window_size":1000000}}`.
3. **`PromptHint` gained read-only `isShellMode?: true`** (prompt in `!` mode; d.ts 15749, new after 341). The `StatusLine` entry (d.ts 15752-15800) is word-for-word as in 337/341: props `text, isManaged, isWorking, maxRows, columns`. `Welcome.model` "empty at start-up until the session's model is known" is new text.
4. **Mods run with no JIT (2.1.339 changelog "A mod's own code runs without a JIT").** d.ts `HookBudget`: hook budget "40 seconds in a build with no JIT ... otherwise 10"; `catchMs` 15 s instead of 1 s. **Observed** here: `next.budget = { ms: 40000 }` (so this build is a no-JIT one), and 2,000,000 iterations of `Math.cbrt(i%977)*Math.sin(i)` took 419 ms in a hook against 129 ms in node. A per-draw OKLCH conversion of a handful of colours is microseconds either way; compute the palette once per background change, not per draw.
5. **2.1.346 changelog, mods:** "floating boxes no longer cover warnings and queued messages" (d.ts `Placed`/floating text now says it may sit over a turn's warnings, queued lines and card rows above the prompt); a `Box overflowY="scroll"` in a `Pane` shows a scrollbar on hover. Nothing on StatusLine, PromptHint, themes or `themes/` in 338-346 (changelog fetch: "not found"; d.ts diff agrees).
6. **Effort.** 2.1.340 `lockedEffortLevel` (managed), 2.1.346 organization effort cap: `turn.step`'s `effort` is "absent ... if `CLAUDE_CODE_EFFORT_LEVEL` is `unset` or `auto` with no `maxEffortLevel` cap or organization cap below `high`". No new live reader (see fact 2).

## 1. StatusLine hook: rows, command set or not, data (all as in 337 unless noted)

- **Rows:** d.ts: "five at most, fewer where more would push the hint line off the screen, none where no row is to spare"; "in fullscreen it is cut lower while a task list or a notice needs the rows"; a command's own output passed on unchanged is not cut; "In fullscreen a command keeps one row, blank where nothing is drawn". **Observed** `maxRows` 5 in a 120x30 demo. The 337 formula (`ZU`, `min(5, rows/2 - 7 - rowsAbove)`) can not be re-read in 346 (bytecode); take the d.ts wording.
- **Width:** `columns` 116 at a 120-column demo (observed again; d.ts: the footer's row, padding included).
- **Placement:** below the prompt box, above the engine's mode/hint row (observed, screenshot `shot2.png`: probe row, then `bypass permissions on · shield (shift+tab to cycle) · PR #307 ...`).
- **With a `statusLine` command set (was unprobed): observed.** The demo ran with the user's template `statusLine` (statusbar.py), so `props.text` was a 541-char string (`hasText=set:541`) and `isManaged=false`. A hook that returned its own Box/Text tree **replaced the command's whole output**: only the probe's row drew, none of statusbar.py's rows. To keep the command's rows, return `next(e)` or rewrite `text`.
- **A tree refuses escape sequences (observed, new):** a Text child holding the command's `text` (it carries SGR) made the hook "skipped: returned the wrong shape (a tree StatusLine refuses: a text child holds a control character (an escape sequence))". Only `text` itself may carry SGR/OSC 8 (d.ts: "It alone may hold escape sequences"). So a mod that draws the bar as a tree must build spans from colours (`color` hex props), not from `statusbar.py`'s SGR strings; a mod that rewrites `text` may use SGR.
- **Data (all observed in `turn.complete` on 2.1.346):**

| Data | Reader | Observed |
|---|---|---|
| model | `$.session.model()` | `"claude-haiku-5-5"` (an id) |
| context | `usage().context` | `{tokens 24857, window 1000000, percent 2}` |
| cost | `usage().cost.usd` | `0.00028025` |
| plan rate limits | `usage().rateLimits` | `[{kind:"seven_day", percentUsed:41, resetsAt:"2026-12-17T13:00:00.000Z"}]` (only what the last response reported; no `five_hour` came) |
| session start time | `usage().startedAt` | epoch ms 1797178301828 (d.ts 18488: "as the status line"; missing from the 337 table) |
| prompt cache | `usage().promptCache` | `{isWarm, expiresAt, ttl:"1h", recacheTokens}` |
| cwd, project root | `$.session.cwd()`, `root()` | the folder |
| git | `$.vcs.detect({path:'.'})` | `null` in a non-repo (branch/revision/remote in a repo, per 337) |
| permission mode | `$.state.get({plugin:'engine',key:'mode'})` | live, see above |
| session id, transcript | `$.session.id()`, `info().transcriptPath` | ok |
| version | `$.session.version()` | `{version:"2.1.346", base, builtAt}` |
| turn state | `info().state.status`, StatusLine `isWorking` | `busy` |
| agent name | `info().agentType` | absent with none |

## 2. Effort and permission mode, live
- **Permission mode: yes** (above).
- **Effort: still no live reader.** Sources: `turn.step` input `effort` (observed `"medium"`, per model request, so it moves at the next request after `/effort`); `classic.Stop` `effort.level` (observed) and every classic tool hook (`PreToolUse`...); `Welcome.model` carries it once at start. `$.config.list()` has no effort row (its keys, observed: `autoCompact ... thinking ... permissionMode ... theme ... outputStyle ... editor ... model ...`, no `effort`; `permissionMode` row is the DEFAULT setting, `bypassPermissions` here, not the live mode). Fast mode, thinking level: no reader found. Vim mode: row `editor` is the setting only.
- Row `model` exists (`haiku`, with `options`): the setting, not the live model id; `$.session.model()` is the live id.

## 3. Theme (read, with two probes)
- **Light/dark and theme keys:** no reader. d.ts 346 has no resolved-scheme field: greps for `colorScheme`, `isDark`, `resolvedTheme`, `systemTheme`, `OSC 11` hit only `overrideColorScheme` (of `$.theme.set`, desktop/mobile) and `isColorless` (NO_COLOR). `$.config.list()` row `theme` gives the setting string (observed `custom:clear`; options `["auto","dark","light","light-daltonized","dark-daltonized","light-ansi","dark-ansi"]`).
- **Terminal background RGB:** unreachable, unchanged. Binary 2.1.346 constants still read `systemTheme: OSC 11 query (via=` (offset 115521477), `systemTheme: OSC 11 response= detected=` (115538362), `themeNotify` (115538338, 115788440) and `COLORFGBG` (66816712, 106333851); the RGB is kept nowhere a mod sees (code unreadable here; the d.ts offers no field; the 337 reading stands). Still no API to write a raw OSC; an escape in a StatusLine tree text is refused (observed, fact above) and `text` drops all but SGR and OSC 8.
- **`$.config.set({key:'theme', value:'custom:<plugin>:<name>'})`: observed, refused.** `{ deny: "takes one of: auto, dark, light, light-daltonized, dark-daltonized, light-ansi, dark-ansi" }`. So a mod cannot switch to a plugin theme. `value:'light'` was accepted (`{ value:'light' }`) and wrote `{"theme":"light"}` to the config dir's `settings.json` (the USER settings file), but a `$.config.list()` read in the same hook still said `dark`, so redraw/refresh timing is unknown. It would overwrite the user's own choice in `~/.claude/settings.json`.
- **Plugin themes: observed still working.** `plug/themes/probe-t.json` (`{"name":"Probe Light","base":"light",...}`) with a project `.claude/settings.local.json` `{"theme":"custom:sbprobe:probe-t"}` drew the light base (black bullets and text, dark red mode label) on the dark terminal in a window demo (`shot3.png`); keys follow the base, so `text` goes near-black on a dark terminal (the 337 hazard stands). Manifest `themes` field: string 108401041 "List of theme directory or file paths. When set, the themes/ directory is not auto-loaded" (read, unchanged).
- Colour model, unchanged and read: `Color` = a theme key or raw `#hex`/`rgb()`/`ansi256()`/`ansi:name`; truecolor on this Windows build. Hex needs the background known some other way (installer reads the Windows Terminal scheme, a user pick, or a custom theme whose `base` the mod reads from the file).

## 5. Sharing the overflow in memory
- **Two hooks modules in one plugin: refused (observed).** `hooks.json` `{ "modules": ["./a.ts", "./b.ts"] }` -> `[ERROR] Failed to load hooks for sbprobe: modules: hooks.json 'modules' names one hooks module per plugin; a second entry is refused`. And inside one module, a second `on("session.start")` with no matcher is refused (`registered twice without a matcher`, names the first site).
- **So "two modules" means one of:**
  1. **One hooks module that imports helper files (observed works).** An imported file's top-level object is one shared instance: `a.tsx` and `b.ts` both imported `shared.ts`; `a` wrote `box.n`, `b` read it (same number) and a `globalThis` marker set in `register` was visible later in a hook. The status bar's compute and the PromptHint/cards read the same variable, which is what `overflowText`/`overflowRecord` in `register.tsx` already are. Needs one hook per event/matcher: merge the two `ui.render` StatusLine and PromptHint handlers by matcher (they are different components, so fine).
  2. **Two plugins sharing `$.state`.** `declare module "claude-code" { interface PluginState { <plugin>: {...} } }`; the owner `$.state.set`s, any plugin `$.state.get`s, and a `get` inside `ui.render` subscribes (observed for the engine's values; d.ts for plugin values). `$.state.set` is refused while a `ui.render` hook draws (d.ts), so compute and write from a timer or event, not from the StatusLine draw. Costs a second plugin and the install's `CLAUDE_CODE_PLUGIN_DIRS` list.
- **Redraw coupling (read, not probed):** a `read($, atom)` in both hooks plus one `update($, atom, ...)` from a `$.clock.every` timer or an event redraws only those sites (what `overflowTick` does today). A render hook cannot write the atom itself (refused while drawing). Whether a draw can queue a later `update` via `$.clock.after` was not tried.
- Today's files (`~/.claude/statusbar-overflow/<session id>.json`, read each minute by `$.fs.read`) exist because `statusbar.py` is a separate process; once the bar is a mod they are not needed.

## What still holds from 337 (not re-probed unless marked)
- `ui.render` is not raised in `-p`; the StatusLine surface is terminal only; the StatusLine first draw is blank until the first answer. Hook budget: `ui.render` `$` calls 30 s in all per draw (d.ts `HookBudget` text unchanged).
- `PromptHint` keeps pills clickable only while the hook returns `next(e)` with `tail` (d.ts unchanged).
- Window-width redraw, timers (`$.clock.every`, 10 redraws/s cap), `FileChanged` through `watchPaths`: d.ts unchanged, not re-run.
- A mod cannot pass `$` to helpers (load error text still current, seen again as the "spelled at the call site" rule in the d.ts).

## Not found / unknown
- The 346 binary's function code (StatusLine `maxRows` formula, `eXl`'s luminance test): bytecode, not searchable. Assumed unchanged; the d.ts and changelog show no change.
- Whether a draw can bump an atom via `$.clock.after`; resize redraw; `FileChanged` latency (not re-run).
- Whether `/theme` raises a mod's `config.set` (needs the picker, a driven arrow-key session); whether `$.config.set('theme','light')` redraws at once and which settings file it targets when a project/local file also sets theme (seen only against a scratch config dir: user `settings.json`).
- Live effort, fast mode, thinking level, vim state: no reader found in the d.ts (searched `effort`, `vim`, `fast`).
- Windows Terminal's own scheme file as an installer-side background source (platform-scout question, not checked).
- Leftover: the engine wrote `%TEMP%\claude\bundled-skills\2.1.346\` (its own cache, other versions' folders sit beside it); `C:\dev\livecheck-scratch` emptied.
