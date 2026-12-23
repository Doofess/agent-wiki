# What a mod's status line can know, to run an animation only while it should (2.1.357)

engine-scout, Claude Code 2.1.357, Windows 11, probed 2026-12-24 (local). For Q80 to Q82 of `better-tui/2026-12-23-first-lead-session.md`.

**This corrects `shared/claude-code-engine-facts.md`, "What a mod can animate, and where":** "A hooks module, so the status bar, has no focus or reduced-motion reading" is wrong. A hooks module reads focus from engine state, reads the reduced-motion setting from settings, and can get the effective reduced-motion value from a hidden `Client`.

Marks: **observed** (a probe ran), **read** (d.ts, binary or docs text), **inferred**.

## Evidence
- Interactive `claude.exe` under a ConPTY harness (no window), `--plugin-dir` probe mod, real config, `--permission-mode default` (prompts had to appear), cwd `C:\dev\better-tui`. Focus events were synthesised as the bytes `ESC[O` / `ESC[I`, not produced by a real window.
- Runs a to g: an earlier scout's (cut off before reporting), 2026-12-23 22:31 to 22:41 UTC, `...\705111688944\scratchpad\motion-signals\out\`. Run h: its headless run in a scratch config folder.
- Runs i, j, k, m: mine, 22:47 to 22:59 UTC, `...\603159412545\scratchpad\motion-signals\out\` (mod `mod\hooks\register.tsx`, scenarios `drive.py`, screen replay `analyze.py`, `spin.py`, `vis.py`).
- d.ts: `bundled-skills\2.1.357\730a5d4e...\plugin-authoring\types\claude-code.d.ts`.

## 1. A turn running, and its end

| Signal | Meaning | Mark |
|---|---|---|
| `turn.start` / `turn.complete` with no `agentId` | the main conversation's turn; a subagent's carry `agentId` | observed |
| Normal end | `turn.complete {reason:'answer', isAborted:false}` | observed (a) |
| Esc while streaming or a tool runs | `session.stop {isTurnRunning:true}`, `classic.Interrupt {reason:'stop'}`, `turn.complete {reason:'aborted', isAborted:true}` | observed (a, f) |
| Esc / cancel at a permission prompt, question or plan | `classic.Interrupt {reason:'permission_denied'}`, `turn.complete {reason:'answer', isAborted:false}` | observed (c, f, g) |
| API error | `classic.StopFailure {error:'model_not_found'}`, `turn.complete {reason:'error'}` | observed (d), a 404 on the first request only; overload, retries and a mid-stream error not tried |
| `session.state` / `(await $.session.info()).state` | `busy`, `waiting` (+`waitingFor`), `idle` | observed, read |

- `busy` is not "a turn is running" (observed): it stays `busy` while a background agent runs after the main `turn.complete` (b: 21 s); local commands (`/model`, `/context`, `/compact`, `/exit`) go busy with no `turn.start`. A background shell alone is `idle` (b, and the d.ts).
- Redraw: the status line was redrawn on the busy and idle changes in a mod that wrote no `$.state` for them (a to g, observed). It was NOT redrawn for `waiting`, because it is not on screen then (below). Do not rely on a redraw: `turn.start`/`turn.complete` should write an atom the draw reads, which redraws it (d.ts on `$.state.get`, read; observed with a written atom in i).

## 2. Waiting on the user

| Case | `session.state` | Cleared by | Mark |
|---|---|---|---|
| Permission prompt (foreground) | `waiting`, `permission prompt` | allow (a), Esc (f, g) | observed |
| `AskUserQuestion` | `waiting`, `input needed` | answer (a, i), Esc (f) | observed |
| Plan approval (`ExitPlanMode`) | `waiting`, `permission prompt` | Esc (c); approve not tried | observed |
| MCP elicitation | `waiting`, `input needed` | cancel (e); accept not tried | observed |
| `/model` dialog | `waiting`, `dialog open` | Esc (f) | observed |
| Background agent's permission prompt, main turn over | `waiting`, `permission prompt` | Esc (m) | observed, `--setting-sources project,local` (no user settings at all) |

- Other `waitingFor` words: `goal proposal`, `sandbox request`, `worker request` (read, not tried).
- **The status line is not on screen under these dialogs** (permission, question, plan, elicitation, background agent's prompt), and its hook is not called, even when an atom it read is written (observed: replayed screens of a, c, e, f, m; no draw in i). So "still while waiting" shows only in that the bar comes back still, and in that the timer should not tick meanwhile. A draw after the dialog closes reads current state (observed).
- **A blocking `PermissionRequest` hook delays a background agent's prompt** (observed, j): with the owner's Marshell user hook, the agent's Bash sat 113 s with `PermissionRequest` fired, no dialog, and `session.state` still `busy`, never `waiting`. A foreground prompt read `waiting` at once with the same hook (a, f, i). Inferred cause: the engine runs the hook before showing a background agent's dialog; the debug log shows the hook ending with status 1 only when the session closed.

## 3. Reduced motion

- **Setting:** `$.settings.read({ key: 'prefersReducedMotion' })` gave `unset`, then `true` with the key set; `$.config.list()` row `reduceMotion` gave `false` / `true`; a `Client`'s `surface.isMotionReduced` gave `false` / `true` (observed, a and f).
- **Mid-session:** a change to the user settings file raised `classic.ConfigChange {source:'user_settings'}` and both `settings.read` and the row followed, true then false (observed, h: headless, scratch config). The redraw and the `Client` value on such a change in an interactive session were not observed; the d.ts says a change calls the Client function again (read). A change in the `--settings` flag file is not picked up: that file is not watched (observed, a).
- **A `/config` toggle in the session was not tried** (it writes the user's settings): whether it raises `classic.ConfigChange` is unknown. The candidate signal is `on('config.set', { key: 'reduceMotion' })`, which fires for a `/config` menu change or `$.config.set`, before the write; `next(e)` resolves once written (read, d.ts). Re-reading at `turn.start` bounds a missed change to one turn.
- **What the engine counts** (read, d.ts on `ClientSurface.isMotionReduced`): "The terminal's reduce-motion setting or, where it's unset, the computer's". The binary's strings hold `com.apple.AccessibilityReduceMotionEnabled` with `/usr/bin/defaults`, and `org.gnome.desktop.a11y.interface`, `org.gnome.desktop.interface`, `enable-animations`, `'reduce'` with `/usr/bin/gsettings`. **A Windows lookup was not found** (searched: SystemParametersInfo, SystemParametersInfoW, UserPreferencesMask, MinAnimate, VisualFXSetting, ClientAreaAnimation, `Control Panel\\Desktop`). This PC has Windows animation effects on, so the fallback could not be tried.
- So `settings.read` sees only the setting. On a Mac or GNOME with the system's reduce-motion on and the setting unset, only the `Client` value would say so (inferred). A zero-size `Client` in `AbovePrompt` that `post`s `isMotionReduced` reaches the hooks module (observed, `ui.message`).
- **Screen reader mode is not reduced motion to the `Client`** (observed, k, `CLAUDE_AX_SCREEN_READER=1`): `session.info().isScreenReader` true, `Client` `isMotionReduced` false, row `reduceMotion` false, and the mod's status line is still drawn. The engine still drops its own animation there, by a separate route: the docs (`accessibility.md`, read) say the mode replaces "progress animations, and in-place redraws" and that "Progress spinners render as static text". So a timer in the mod would keep redrawing where the engine does not: check `isScreenReader`.
- **Environment variables:** no motion variable found (searched `CLAUDE_CODE_*MOTION*`, `CLAUDE_CODE_REDUCE*`). `CLAUDE_CODE_ACCESSIBILITY` keeps the terminal cursor visible (docs, `accessibility.md`, read), not probed.

## 4. Focus

- **A hooks module reads it:** `(await $.state.get({ plugin: 'engine', key: 'focus' })).value` is `'focused' | 'blurred' | 'unknown'` (read; observed, i). A `get` inside the status line's draw subscribes it: **a focus change redrew the bar by itself** (observed). `on('state.set', { plugin: 'engine', key: 'focus' })` hears each change (observed).
- It starts `unknown` and stays so until the first focus event (observed: i, k, m). Treat `unknown` as focused. The engine turns focus reporting on (`ESC[?1004h` in the output, observed). A terminal that reports none (tmux without `focus-events`, inferred) stays `unknown`.
- **Any key typed while blurred flips it back to `focused`** (observed, i: an `x`, and an Enter at a dialog). This explains run g's "focused" after an Esc.
- No focus change was noticed by the mod's draw while a dialog was up (the bar is not mounted); `state.set` still fired, and the `Client` posted nothing (observed, i).
- A `Client` has `surface.isWindowFocused` too; its timers run on while false (read; observed to flip).
- **Does the engine pause its own animations?** Only in part (observed, i: a single run with synthesised focus bytes, 10 s windows during a running Bash tool):

| | focused | blurred | focused again |
|---|---|---|---|
| Spinner glyph changes/s | 4.9 | 4.9 | 5.1 |
| Running tool's dot blink, changes/s | 1.7 | **0** | 1.7 |
| Terminal writes/s | 18.1 | 15.3 | 17.6 |

  The dot's blink stops; the spinner and the colour changes go on. A blurred idle session wrote nothing (one 3 s window).

## What the design has to take in

Move only when all hold:
1. a main turn is open (`turn.start` with no `agentId` seen, no `turn.complete` yet), not `status === 'busy'`;
2. `session.state` is not `waiting` (covers prompts inside the turn);
3. engine `focus` is not `'blurred'`;
4. reduced motion is off (`settings.read`, re-read at `turn.start`, on `classic.ConfigChange` and after `config.set`; a hidden `Client` if the OS preference must count), `session.info().isScreenReader` is not true, and `BETTER_TUI_MOTION` is not `0`.

Start the timer on entering that state and cancel it on leaving, so an idle, waiting or unfocused session has none.

Choices for the owner:
- Background agents after the main turn ended: still (rule 1, the reading of "when a turn ends") or moving (`busy`).
- A mod reloaded mid-turn hears no `turn.start`; `session.state` is re-raised on load (read), so the bar can stay still until the next turn, or fall back to `busy`.
- Blurred: the engine itself keeps its spinner moving, so stopping is the plugin's own saving, not a copy of the engine.

## Unknown
- A `/config` toggle; the interactive redraw and `Client` value on a mid-session motion change; a Windows system reduce-motion fallback; API errors other than the 404; focus events from a real window (all bytes were synthesised).

## Left on the PC (nothing removed)
- **Earlier scout, outside its folder:** `~/.claude/plans/do-not-explore-anything-linked-kitten-of-56067949-9bc3-4c31-89af-f64e5212f5a2.md` (7 bytes, run c; its `plans-before.txt` is empty); transcripts under `~/.claude/projects/C--dev-better-tui/`: `eaf4a191` (a), `2f43382d` (b), `56067949` (c), `12e82ab6` (d), `02dc2821` (e), `16bb45bd` (f), `6db30a7d` (g), each confirmed by its first prompt (`5285b324` and `ee2e8ba2`, written in the same minutes, are not attributed to it); `pluginUsage["motionprobe@inline"]` in `~/.claude.json`; its typed prompts in `~/.claude/history.jsonl`. Its `cfg\` folder is inside its own; its pid 38072 is gone.
- Its `before.txt` `enabledPlugins` equals today's. Its two hashes could not be reproduced (md5, sha1, sha256 prefixes), and both files were rewritten after its last run, so they prove nothing either way.
- **Mine:** five transcripts in the same folder (`9e6ceb55`, `ad725dd0`, `04b9c514`, `5fcc8ab6`, `6e65330e`), more `history.jsonl` entries, the same `pluginUsage` entry's count. `settings.json` sha256 and `enabledPlugins` unchanged across my runs; `known_marketplaces.json` changed (`claude-plugins-official.lastUpdated` 2026-12-23T22:51:11Z, inferred: background refresh). The themes folder's file list is unchanged.
- The owner's Marshell user hooks ran in every probe but m, so Marshell saw these sessions.
