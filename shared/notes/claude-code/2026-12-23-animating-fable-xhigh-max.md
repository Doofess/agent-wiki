# Animating the Fable name, xhigh and max in a mod (Claude Code 2.1.357, Windows 11, 2026-12-23)

Asked by lead better-tui-lead-eefa. Facts only; nothing decided.

## History (read)
Doofess/claude-setup#322 comments, both by the owner, 2026-12-14:
- Q82: "ported, as live animated effects if the mod can draw them [...] The live version must stay light: the animation timer runs only while Fable, xhigh or max is on the bar, at or under the engine's redraw throttle [...] If that cost is not small, the still version ships and the PR says why."
- Q83, 13 minutes later: "replacing Q82's live version: Fable's gradient, xhigh's shimmer and max's rainbow stay still [...] no animation timer." No reason is recorded.

## Method
Probes ran the real interactive TUI under a ConPTY of the probe's own (Python ctypes, no window), in `C:\dev\better-tui`, on the real config, the process in a job object for CPU time, output bytes stamped with their arrival time. Probe plugins named `better-tui`, loaded with `--plugin-dir` (overrides the installed one). Settings: `--settings` with `statusLine.command ""`, `theme: dark`, `remoteControlAtStartup: false`.

## Engine's own animations (observed: output bytes; role strings read)
- `/effort` picker, xhigh: one lighter letter walks along `xhigh`: base 175;135;255 (dark `autoAccept`), light 208;180;255 (`autoAcceptShimmer`). Step about 112 ms (gaps 115,115,114,99 ms), then a 345 ms rest; cycle about 0.89 s (8 steps; restarts 902, 884, 903, 885 ms apart).
- max: 7 colours (rainbow red, orange, yellow, green, blue, indigo, violet; the dark values, no `_shimmer` ones seen) shift one letter per step, about 112 ms, no rest; cycle about 0.79 s.
- The nominal period is not readable (compiled bytecode). Binary has the mode strings `autoAccept-shimmer` and `rainbow-animated` (offset about 115913337).
- A model's name: no animation seen on the welcome header (Fable) or in `/model` (0 bytes of output over 5 s). Not searched further. The gold gradient is the plugin's own.
- Unrelated animation at idle: the seasonal snow (see 2026-12-23-seasonal-snow.md), cleared by a keypress.

## Surfaces (observed unless marked)
| Site | Box/Text redraw by timer | `Client` | `Raster` + `$.ui.blit` |
|---|---|---|---|
| `StatusLine` | yes | refused: "Client in a StatusLine, which draws only Box, Text and Link"; whole hook skipped | refused, same wording |
| `ToolUse` (Agent row, transcript) | yes (plugin does it at 1 s) | drawn, timer ran | blit answered `{}` |
| `AgentRow` (task list) | yes (same) | drawn, timer ran | `{}` while mounted, `deny` after the row left |

- Redraw rate (read, d.ts `$.ui.invalidate`): 10 a second at most (30 for a shown pane, expanded band, prompt hint). A `$.state` write a draw read redraws "at the redraw rate". `$.ui.blit`: up to 120/s taken, about 60 shown.
- `$.clock.every`: 0 and 1 ms accepted and ticked (50 ticks each); -1 throws "takes a non-negative number of milliseconds". d.ts says "at least 1". A period a hook refuses ends the interval (read, not probed).
- `surface.isWindowFocused` and `surface.isMotionReduced` are a `Client`'s alone (read). Observed in ToolUse and AgentRow: focused went false on `ESC[O` and true on `ESC[I`; reduced false. Timers keep running unfocused.
- A hooks module (so the status bar) has no focus or reduced-motion reading in the d.ts (searched `reduce motion`, `motionReduced`, `isFocused`, `windowFocus`, `terminal.focus`, `hasFocus`). It can read the `prefersReducedMotion` setting from the settings files itself (inferred), which misses the OS setting.

## Cost (observed)
Copy of `plugin/` with a timer writing an atom the StatusLine draw reads, moving the light letter of `xhigh`. The copy forces `effort: 'xhigh'` in the bar's layout. No debug log. 120x40. Each run: 30 s settle, then 60 s measured. Three rounds. CPU is the job object's user+kernel time (claude and every child).

| | still | 250 ms | 125 ms |
|---|---|---|---|
| CPU s per 60 s (r1, r2, r3) | 0.31, 0.42, 0.27 | 1.31, 1.77, 1.69 | 3.31, 3.28, 1.80 |
| mean, % of one core | 0.33 s, 0.6% | 1.59 s, 2.6% | 2.80 s, 4.7% |
| terminal output bytes per 60 s | 80 | about 17,000 | about 33,800 |
| timer ticks in 90 s | 0 | 358-359 | 714-716 |
| status draws (whole run) | 3 | 361-362 | 718-720 |
| refused writes | 0 | 0 | 0 |

- conhost (the probe's console host): 0.00-0.09 s per run. Windows Terminal's own paint cost: not measured.
- No ended interval (tick counts match the period). A separate 125 ms run with `--debug-file`: no line about a skipped, throttled or refused render; with debug on, each redraw adds `ui.render settled` lines (1470 for the status line).
- Spread at 125 ms is wide (1.8 to 3.3 s); this PC was in normal use.
- A redraw writes only the two changed cells (about 47 to 70 bytes).

## 2026-12-23, later: cost of the engine's own `/effort` picker (observed)
Same method, settings and size as the cost table above, but the unmodified `plugin/` of the checkout (HEAD ee69c42; no `plugin/` difference from f153ee1), and no timer of the probe's. `--model opus --effort xhigh`; keypress to clear the snow; `/effort` opened at 15 s (max: one Right arrow at 19 s); 30 s settle; 60 s measured; Esc. Three rounds, still / xhigh / max in turn.

| | still idle | picker on xhigh | picker on max |
|---|---|---|---|
| CPU s per 60 s (r1, r2, r3) | 0.14, 0.30, 0.17 | 0.69, 0.63, 0.94 | 0.77, 1.50, 1.03 |
| mean, % of one core | 0.20 s, 0.3% | 0.75 s, 1.3% | 1.10 s, 1.8% |
| output bytes per 60 s | 75 | about 15,100 | about 39,200 |
| output chunks in 60 s | 1 | 359-361 | 535-536 |

- The picker stayed open and animating the whole 60 s in all six runs: bytes per 10 s steady, longest silence 0.46 s (xhigh's rest) and 0.12 s (max).
- conhost: 0.00-0.11 s per run.
- Above this session's still baseline: xhigh about +0.55 s, max about +0.9 s per 60 s.
- Against the bar's redraw above (another session, its own baseline 0.33 s): +1.26 s at 250 ms and +2.47 s at 125 ms. So the engine's own animation costs less per frame than a mod's full StatusLine redraw (inferred).
- Esc closed the picker; `settings.json` and `themes/better-tui-*.json` have the same sha256 as before.
- `plugins/known_marketplaces.json` changed during these runs: `claude-plugins-official.lastUpdated` became 2026-12-23T20:04:47Z (in the second round). Likely the marketplace's background refresh by a probe or another session (inferred); no other entry is dated today, and `enabledPlugins` is as it was.

## Risks
- The bar's cost is a full hook redraw each frame; no cheap path there (no Raster, no Client).
- No focus signal for the status bar, so it would animate with nobody looking. `$.session` idle/working signals were not probed.
- Agent rows not measured for CPU; several animated rows each with a `Client` or blit timer is unmeasured. A finished transcript row scrolled out of the redrawable area: not probed.
- `Client` is terminal and desktop, `Raster` terminal only.

## Side finding (observed once, cause not looked into)
The unmodified `plugin/` at f153ee1, idle, started with `--model opus --effort xhigh`: the welcome header read "with xhigh effort", the bar showed `Opus 5.6` with no effort piece.

## Leftovers
Transcripts under `~/.claude/projects/C--dev-better-tui/` (capability probes ran one turn with a Haiku subagent), session state, the repo's project entry in `~/.claude.json`. In the first runs `settings.json`, `known_marketplaces.json` and `themes/better-tui-*.json` were unchanged (same sha256 before and after); in the picker runs the one change is the marketplace timestamp above. Harness and raw output: `C:\Users\Home Office\AppData\Local\Temp\claude\s\705111688944\scratchpad\anim-probe\`.
