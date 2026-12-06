# Can a mod replace the statusLine? (engine 2.1.337, 2026-12-06)

Engine 2.1.337 (`engine.ps1`). The installed d.ts says "Written by Claude Code 2.1.332", so it lags the binary: the live probes found fields it lacks (`usage().promptCache`, `info().state`). Marks: **observed** = a probe ran; **read** = d.ts or binary text only. Probe files: `...\scratchpad\engine-scout-2\` (probe mod `probe-mod/`, a patched copy of capture.ps1 in `lc/` adding `--setting-sources local` so no statusLine and no installed mods load; the copy and every probe file stay in the scratchpad, none in the repo).

## Verdict
Yes, a mod can draw the whole status area itself, with no statusLine command set. `RenderComponent` has `StatusLine`: the engine asks the mod hook whether or not a command exists (**observed**: props `text: null`, the mod's 2-row tree drew above the hint row). Not yet matched by the mod: a live permission mode (no event or reader), and a live effort or vim mode (no reader). Everything else has a source (table).

## 1. Render surfaces
- **`StatusLine`** (d.ts:14120, **observed**): terminal only. Props `{text, isManaged, isWorking, maxRows, columns}`. Hook returns a Box/Text/Link tree (or rewrites `text`, or an empty Box to hide). With a command set, `text` is its output; the hook may rewrite or replace it (**read**; not probed with a command). Unset `statusLine` in settings to stop the bash spawn.
- **Rows:** `maxRows = max(1, min(5, (fullscreen ? floor(rows/2) : rows) - 7 - rowsAbove))` (**read**, binary `ZU`); observed 5 at 30 and 40 rows (fullscreen). Fewer on a short terminal, 0 where no row is spare.
- **Width:** `props.columns` = viewport width minus 4 (observed 140 -> 136, 120 -> 116). `e.viewport = {columns, rows, isFullscreen}` too. A width change re-draws every hooked site once the resize settles (d.ts, **read**); a height change alone does not.
- **Placement** (observed): below the prompt box, above the engine's hint row (`accept edits on (shift+tab to cycle)`). The mode label row stays the engine's: not replaceable here. `PromptHint` (hint/tail) is the existing way to add to that row (session-cards' use today). Other bottom sites: `SessionMode` (labels at the footer's right), `AbovePrompt`, `BesidePrompt`.
- Rows draw blank until the hook's first answer; the first draw cost 867 ms (cold `$` calls), later ones 40 to 55 ms.

## 2. Data a mod can read
| Data | How | Live? / redraw | Evidence |
|---|---|---|---|
| model id | `$.session.model()` -> `"claude-opus-5-5"` (an id; derive the display name yourself) | read at each draw; `classic.PostModelSwitch` (`from_model`, `to_model`, `source`) fires on /model, picker, auto fallback: bump an atom there | observed call; PostModelSwitch read |
| effort | none on `$.session`. `classic.Stop` input `effort.level` (observed `medium`); `UserPromptSubmit` effort was `undefined`; `turn.step` input has `effort` per request (generator hook, not tried) | lags: after a /effort change it shows at the next request or turn end (the engine's own statusLine reads it live) | observed Stop; step read |
| context used/size/% | `$.session.usage().context {tokens, window, percent}` | absent until first response; a draw at turn start and end (isWorking flip) picked up the new value (tokens 39503, 4%); mid-turn updates need a timer or atom bump | observed |
| session cost | `usage().cost.usd` (estimate; `hasUnknownPrice`) | as above | observed (0.0424) |
| rate limits | `usage().rateLimits [{kind: five_hour/seven_day/spend_limit, percentUsed, resetsAt ISO}]` | what the last API response reported; this run only `seven_day` (59%, resets 2026-12-10T13:00Z) came; empty before the first response | observed |
| prompt cache | `usage().promptCache {isWarm, expiresAt, ttl, recacheTokens}` (not in d.ts) | after a response | observed |
| session id | `$.session.id()` | stable | observed |
| transcript path | `$.session.info().transcriptPath` | stable | observed |
| cwd / project dir | `$.session.cwd()`, `$.session.root()` (`/cd` moves root); `classic.CwdChanged` | read per draw | observed calls |
| git branch/revision/remote | `$.vcs.detect({path:'.'})` -> `{branch, revision, defaultBranch, remote, root, mainRoot}` | 182 ms cold, 3 to 6 ms warm; or `$.fs.read('.git/HEAD')` 1 to 13 ms | observed |
| permission mode | NO live reader. `permission_mode` on classic hook inputs (`UserPromptSubmit`, `Stop`, PreToolUse...: observed `dontAsk`), so it lags like the transcript line. `$.config.list()` row `permissionMode` is the DEFAULT setting (said `auto` while the session ran `dontAsk`). The engine fires an internal `notifyPermissionModeChanged` (SDK status message) that no mod event exposes | Shift+Tab not visible until the next hook event | observed; binary read; no `ModeChanged`-like mod event in the d.ts (hook-event list read) |
| output style | `$.config.list()` row `outputStyle` (`"default"`) | value is what the row holds now | observed |
| vim mode | row `editor` = `normal` or vim (the setting); the INSERT/NORMAL state is not exposed | n/a | observed row; state not found |
| added dirs | `classic.DirectoryAdded {directory, source}` (read); settings' `permissions.additionalDirectories` via `$.settings.read` | event | read |
| session name/title | `classic.SessionStart` input `session_title` only; no reader | n/a | read |
| agent name | `$.session.info().agentType` | stable | observed key list read from binary |
| turn state | `info().state.status` `idle`/`busy`; StatusLine `isWorking` | draw fires at each flip | observed |
| version | `$.session.version()` -> `{version:"2.1.337", builtAt}` | stable | observed |
| theme setting | `$.config.list()` row `theme` (string; `auto` unresolved) | see the 2026-12-06 theme note | observed |
Not found: fast mode, thinking level beyond the `thinking` toggle row, PR status, worktree name (other than `$.vcs.list`), remote-session fields, `exceeds_200k_tokens`.

## 3. Files, processes, timers
- `$.fs.read` (UTF-8, ranges, 4 MiB cap), `$.fs.write`, `stat`, `list`, `exists`, `ancestors`: absolute paths fine (observed read of `.git/HEAD` 1 to 13 ms; writing the probe log worked). Read the transcript tail with `{offset,length}`.
- **Watch API:** none in `$`. But a mod hook on `classic.SessionStart` returning `{...r, watchPaths:[abs path]}` makes `classic.FileChanged {file_path, event}` fire on change (**observed**: change at about 14:55:19 reached the hook at 14:55:22, with the second row of `.git/HEAD`-style watching therefore possible). Not probed: directories or globs, and latency under load.
- `$.process.run(argv)`: no shell, 30 s default timeout, Windows `git rev-parse` took 37 to 39 ms warm (452 ms cold). `$.process.spawn` streams a long-lived child for the session. CLI only.
- Timers: `$.clock.every(ms, fn)` ran every 5 s in the probe (each tick `$.ui.invalidate('ui.render')` redrew the row). Redraw cap 10/s (30/s for pane/band/hint). Each dispatch is an event through the host (`every` stops at hot reload).

## 4. Re-render model
- A `ui.render` hook re-runs on: changed props (here `isWorking`, `columns`, `maxRows`), viewport width, plugin load, `$.ui.invalidate("ui.render")`, and a `$.state` write of a value the hook read while drawing (via `read($, atom)`), "at the redraw rate" (d.ts). All **read**, except invalidate and the isWorking flip (observed).
- `invalidate('ui.render')` re-draws every instance this plugin may draw (all its ui.render hooks), not only readers; an atom tick read only by the StatusLine hook redraws only that site (**read**, same as session-cards' `overflowTick`). Prefer the atom.
- No throttle knob of your own beyond choosing the timer period; the engine folds calls over 10/s.
- Events to bump an atom: `classic.PostModelSwitch`, `classic.Stop`, `turn.start`/`turn.complete`, `tool.call`, `prompt.submit`, `classic.CwdChanged`, `classic.DirectoryAdded`, `classic.FileChanged`, `command.run` (to catch /model, /effort; not probed).
- The engine's own statusLine re-runs (300 ms debounce) on tokenUsage, permissionMode, vimMode, model, effort, cwd, columns and more, plus `refreshInterval`: that is the live behaviour a mod cannot match for permission mode, vim mode and effort.

## 5. Theme
Observed: per-character `<Text color>` spans and theme keys (`claude, success, warning, error, permission, suggestion, inactive, text, subtle`), raw `#ff8800` and `rgb(0,200,255)`, and `backgroundColor="claude"` with `color="inverseText"` all draw in the StatusLine surface (shot2.png, shot6.png). Keys follow the active theme: under a light-base custom theme the `text` key turned near-black on the dark terminal background (shot6), the hazard in the 2026-12-06 theme note.

## 6. Worse than statusLine?
- **Print and non-interactive:** `ui.render` is not raised in `-p` (no surface); the statusLine command does not run there either (theme note). Equal.
- **Startup:** first draw blank until the first answer, 0.9 s cold. The command has the same blank until its first output.
- **30 s budget:** counts the `$` calls of one draw. Steady cost here: 10 calls, 40 to 55 ms total; cold 867 ms. Do not `$.process.run` per draw: use `$.vcs.detect` or a cached value, refreshed from `FileChanged`. No heartbeat verdict seen in these 5 short runs (not a test of the crash noted in the 2026-12-04 note, which needs long sessions).
- **Hooks-worker crash** unloads the whole mod: if the status bar lives in session-cards, a crash takes the cards and the bar together (a reason to ship the bar as its own module or plugin, sharing state through `$.state`, which any plugin can read but only the owner writes; for two plugins a shared `PluginState` contract).
- **Rules learnt the hard way (observed load errors):** a mod may not pass `$` into a helper ("$ is passed to "note"... $ is always spelled $.noun.event(...) at the call site"; `on` is always `on("<event>", hook)`), so each hook calls `$.x.y()` directly, helpers take plain values or closures that spell it. Module `.tsx` with string `\n` inside a template needs care.
- **Missing vs statusLine:** live permission mode, live effort, vim mode state, session name, fast mode, PR badge, worktree name. The statusbar.py transcript read for the mode lags identically in a mod.

## 7. Plugin themes
Yes, a plugin ships themes with no manifest field: the engine auto-loads `themes/*.json` in the plugin root; the manifest `themes` field (string or array, a file or folder relative to the plugin root) overrides that and then `themes/` is no longer auto-loaded (**read**, schema text: "When set, the themes/ directory is not auto-loaded"). **Observed:** `probe-mod/themes/probe-t.json` (`{"name":"Probe Light","base":"light","overrides":{"userMessageBackground":"#ffeecc"}}`) loaded under `--plugin-dir`, and `settings {"theme":"custom:sbprobe:probe-t"}` drew a cream user-message row on the dark terminal (shot6.png). The slug is `<plugin name>:<file basename>`, so the setting is `custom:<plugin>:<name>`. The `/theme` picker and the `theme` config row's `options` list only the six built-ins plus `auto` (observed `["auto","dark","light","light-daltonized","dark-daltonized","light-ansi","dark-ansi"]`, with a plugin theme and `~/.claude/themes/clear.json` present): custom themes are selected by writing the setting, not from that options list. Folder size cap 256 KB per file (read).

## 8. A mod setting the theme
- `$.config.set({key:'theme', value})` exists ("as if the person did in the menu", `config.set` event with origin `{kind:'plugin', name}`, then the writer; rejects an unknown key; `{deny}` when a hook refuses, the value does not fit, a trusted source (managed settings) owns the row, or only a dialog changes it) (d.ts, **read**). `isLocked:false` observed on the theme row. The row is `kind: "choice"` with only the six built-ins as options, so a `custom:` value will most likely be refused as "does not fit": **not probed** because the writer would change the user's real settings file (I ran probes with `--setting-sources local` and did not call it). The built-in names (`light`, `dark`, `auto`...) are accepted by design.
- Persistence, redraw and fight: the writer is the menu's, so the value goes to a settings file (which one: not read out; not probed). Whether a redraw is immediate and whether it persists across sessions: unknown for the same reason. It fights the user's `/theme` pick: any later `$.config.set` overwrites it; nothing in the d.ts stops a mod doing that on every `session.start`.
- **Guards:** other mods' `config.set` hooks can deny it (the d.ts example `on("config.set",{key:"theme"},() => ({deny:"the theme stays"}))`); managed settings lock the row; a plugin writing `~/.claude/settings.json` itself via `$.fs.write` is not blocked by anything found (the fs hooks decide where a mod may go). No consent prompt found. `$.settings` is read-only.
- `/theme` does not raise `config.set` for a mod (binary suggests, unproven: see the theme note B).
- `$.theme.set({overrideColorScheme, colors, backdrop, style})` is the app theme layer for desktop and mobile; the d.ts says backdrop and style are drawn by those apps, and `isDrawn` only says a client attached. No evidence the terminal paints it; not probed in the terminal (would need a visible effect). Do not rely on it for the terminal.

## 9. Auto light/dark in a custom theme
No. A custom theme file is `{name, base, overrides}` with `base` one of the six built-ins (default `dark`; `auto` is not accepted: the loader checks `mJr(base)` against the six and falls back to `dark`, **read**) and flat `overrides`, validated against that base's palette. No per-scheme overrides, no conditionals. So a custom theme is one fixed base. The only auto route is the built-in `theme: "auto"` (terminal-following, OSC 11), which cannot be a custom theme. A mod could switch between two custom themes only by writing the setting (item 8, unproven for `custom:` values).

## 10. `userMessageBackground` outside a theme
Not as a key: it is a theme palette token (a theme file's `overrides`, observed working). A mod can instead draw the user row itself: session-cards' `UserMessage` hook returns its own Box with `backgroundColor` (a key or a raw colour), which replaces the engine's row (observed in the installed mod). `$.theme.set` does not reach it in the terminal (item 8).

## Not probed / unknown
- A StatusLine hook with a statusLine command also set (rewrite vs replace).
- Effort, model and mode changes mid-session (slash pickers cannot be driven by capture.ps1).
- `$.config.set('theme', ...)` result, persistence file, redraw.
- Resize redraw (read only); FileChanged latency and directory watches; many watched paths.
- Long-session behaviour (heartbeat, the 30 s skip): five short runs only.
- Whether `classic.PostModelSwitch`, `classic.DirectoryAdded` and `command.run` are subscribable by a mod as listed (they are in the d.ts; only `classic.UserPromptSubmit/Stop/SessionStart/FileChanged` were run).
