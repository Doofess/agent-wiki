# /clear wipes a mod's $.state (2.1.357 and 2.1.358); better-tui's bar goes until something gathers again

engine-scout, 2026-12-24, Windows 11. For Doofess/better-tui#45. Marks: **observed** (a probe ran), **read** (d.ts or source text), **inferred**.

## Cause
- **Engine (observed, both versions):** `/clear` empties every `$.state` value a plugin wrote. The hooks module, its module-level variables, its `on(...)` registrations and its `$.clock.every` timers all survive.
- **Plugin (observed + read):** better-tui draws the bar and the hint pieces from `$.state`, fills it in full only at `session.start`, which `/clear` does not raise, and handles no `/clear` signal.
- **Not a change between versions:** 2.1.357 and 2.1.358 behaved the same. The two `claude-code.d.ts` files differ only in the version comment line.
- **Binary location of the wipe:** not found. One search with `engine.mjs --pattern` for `resetPluginState|clearPluginState|pluginState\.clear|resetStateValues|\$\.state.{0,30}/clear` in 2.1.358 matched nothing; the engine side rests on the probe.

## Event order at /clear (observed, the same in all 3 runs)
`command.run {name:"clear"}`, `session.state busy`, `session.load`, `classic.SessionEnd {reason:"clear"}`, `session.end {reason:"clear"}`, `classic.SessionStart {source:"clear"}`, `session.append` x3 (door `command`), `session.state idle`. No `session.start`, no `plugin.register`, no `session.measure`.

At `classic.SessionStart`, a get reads `bar`, `background`, `footer`, `turns`, `promptTimes`, `fontFound` as `v0 undefined`; `engine`/`mode` survives (`v9 "dontAsk"`). No `state.set` announces the wipe. Later events (`prompt.submit`, `turn.start`, `tool.call`, `session.append`, `turn.complete`, `ui.render`, `session.measure`) reach hooks as before.

d.ts 2.1.358 (read): `SessionEndInput.reason`: "`clear` is how a hook sees a `/clear`: the conversation ends, the process goes on under a new session id, and no `session.start` fires for it." `state`: "Named values held by the host for the session".

## What each drawing does (observed unless marked)
| Drawing | After /clear |
|---|---|
| Status bar | gone at once (the `StatusLine` hook is still called and returns the engine's default) |
| Hint-line pieces (session time here) | gone with the bar; the engine's own hint stays |
| Welcome logo, hidden-notice line | still drawn by the mod |
| Cards and rows of the old conversation | gone, because `/clear` empties the transcript (engine) |
| New prompt card, tool row (`Read 1 file`, a ToolGroup), turn-end line | drawn normally |
| Agent row, `ToolUse` row of an ungrouped tool | **not observed** (Agent disallowed) |
| Bar after an idle refill | back **changed**: `Haiku 5.5` with no `↯ low`, which it showed before `/clear`. The effort returned with the next turn |
| Colours | `background` state is wiped and never set again, so the mod draws on `#0C0C0C` (`REFERENCE`) for the rest of the process. No visible change on this PC, whose detected background is `#0C0C0C`. Effect on another background: **inferred** (`inkOf`, `register.tsx:1135-1139`) |
| Running-shell count on the turn-end line | `runningShells` is state too, so a background shell outliving `/clear` would drop from "still running": **inferred**, not tried |
| Theme mismatch hint | state wiped (inferred irrelevant after 15 s) |

Separate oddity (observed): at a fresh start, before any turn, the bar also showed no effort although the logo read "with low effort". Cause not looked into.

## When the bar comes back (observed)
- **The next prompt:** about a second in, when the first model step ends (`turn.step`, `register.tsx:1754`). Not at `prompt.submit` or `turn.start`. Runs q357, q358.
- **Idle:** at the plugin's next minute tick (`register.tsx:1346-1351`), 0 to 60 s later. Runs r358 (37 s after clear 1), q357, q358.
- **`/reload-plugins`:** does not bring it back (q357, q358: blank until the next tick, about 46 s later). better-tui was not reloaded: each debug log has one `hooks module better-tui@inline loaded` line, at process start, and the minute tick kept its phase across the reload (07:56:50.306 then 07:57:50.306; 07:59:21.143 then 08:00:21.139).
- Colours do not come back with it. A new process would restore them (inferred: `session.start`); so would a Windows Terminal settings change (`classic.FileChanged`, `register.tsx:1548-1555`, read).

## Where the plugin goes wrong (read, `plugin/hooks/register.tsx` at e8fde2b, 1.2.4)
- `766` `barLayout` is null while `barAtom` is null; `2611-2615` `StatusLine` then returns `next(e)`; `2672-2674` `PromptHint` passes through.
- `1504-1528` the only full fill (background, theme, settings, bar), on `session.start`.
- `1533-1544` `classic.SessionStart` fires with `source:"clear"`, after the wipe, and only returns `watchPaths`. No `session.end` or `session.load` hook.
- `1515-1516`, `1552-1553` the only writers of `background`.
- `1747-1750` `turn.step` leaves a null bar alone before the step; `1754` refills it after.
- `2061` `sources.logo` survives, so the logo's draw would not report its effort again (inferred from the code).
- `1497` comment knows `/clear` raises no `session.start`, not that state is emptied.

## Probe
- Interactive `claude.exe` under a ConPTY harness (`i45\drive.py`, `drive2.py`, `screens.py`, `probe\hooks\register.tsx`, logs in `i45\out\`), under `...\Temp\claude\s\634527521646\scratchpad\`.
- Real config (the probe needs a login). `--permission-mode dontAsk --disallowedTools Agent --allowedTools Read`, `--plugin-dir probe --plugin-dir C:\dev\better-tui\plugin`, installed better-tui off by `--settings`, Haiku low, cwd `C:\dev\better-tui`. 2.1.357 run from `~/.local/share/claude/versions/2.1.357` with `DISABLE_AUTOUPDATER=1`; its logo read `v2.1.357`.
- The probe is `on('*', ...)` logging `next.event` through `$.ui.log(..., {to:'debug'})`, plus a 1 s `$.clock.every` reading better-tui's state with its version. `on('*')` is admitted for a user plugin, telemetry events excluded.
- Runs: r358 (2.1.358, idle 85 s after clear), q357 and q358 (prompt right after clear, then `/clear` + `/reload-plugins`).
- `/resume` and `/branch` likely empty state too (same swap, `session.load`): **inferred**, not tried.
- The animation prototype's copy (`worktree-agent-a64092423ad1f44b8`) was not run: main's shows the fault.

## Left on the PC
- Nine transcripts in `~/.claude/projects/C--dev-better-tui/`: `41c6ff02`, `f88c1472`, `a15d9010`, `360147c6`, `644d477e`, `da1c877f`, `ffd4c7c0`, `099c88f2`, `a2de7e13`; prompts in `history.jsonl`; plugin usage entries in `~/.claude.json` (likely).
- `settings.json` and both `themes/better-tui-*.json` hashes unchanged after the last run; `enabledPlugins` unchanged. `known_marketplaces.json` changed: `claude-plugins-official.lastUpdated` 07:59:28Z (inferred background refresh).
- The owner's user-level hooks (Marshell) ran in the probes; `MARSHELL_TERMINAL_ID` was removed.
