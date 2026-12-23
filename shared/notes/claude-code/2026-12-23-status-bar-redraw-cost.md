# How cheap a timer-moved status bar piece can get (Claude Code 2.1.357, Windows 11, 2026-12-23)

Asked by the better-tui lead. Facts only; nothing decided. Follows 2026-12-23-animating-fable-xhigh-max.md (method, surfaces, earlier cost).

## Cost (observed)
Real TUI under the probe's own ConPTY (no window), `C:\dev\better-tui` at 4ea8336, `--model opus --effort xhigh`, idle, 120x40, no debug log. 30 s settle, 60 s measured, three rounds, variants in turn. CPU is the job object's user+kernel time. All probe plugins named `better-tui`.

- floor: a plugin whose StatusLine draws `xhigh` as five nested Texts, one lighter; timer writes an atom with `$.state.set`.
- full: copy of `plugin/`, the note's edit (timer `update`s an atom the draw reads; the light letter of `xhigh` moves; effort forced to xhigh).
- cut: full, plus a module-level cache: a frame reads only `barLayout` and the frame atom, reuses the other spans' elements, builds the five letters, and writes with `$.state.set`. It skips the footerAtom, themeHint, barAtom, font and symbol reads, so it is a probe and not shippable as it is.

| variant | r1 | r2 | r3 | mean s / 60 s | % of one core | output bytes / 60 s |
|---|---|---|---|---|---|---|
| floor still | 0.14 | 0.17 | 0.17 | 0.16 | 0.27 | 0 |
| floor 250 ms | 0.75 | 0.55 | 0.97 | 0.76 | 1.26 | 16,875 |
| floor 500 ms | 0.41 | 0.34 | 0.64 | 0.46 | 0.77 | 8,449 |
| bar still | 0.20 | 0.17 | 0.31 | 0.23 | 0.38 | 80 |
| full 250 ms | 1.00 | 0.89 | 1.80 | 1.23 | 2.05 | 17,008 |
| full 500 ms | 0.58 | 0.53 | 0.69 | 0.60 | 1.00 | 8,574 |
| cut 250 ms | 0.78 | 1.22 | 0.91 | 0.97 | 1.61 | 17,009 |
| cut 500 ms | 0.42 | 0.94 | 0.61 | 0.66 | 1.09 | 8,546 |

- conhost 0.00-0.06 s per run. Windows Terminal's paint cost: not measured.
- Ticks per 90 s: 358-359 at 250 ms, 179 at 500 ms; hook runs match; no refused write.
- cut against full: not separable. cut is lower in 2 of 3 rounds at 500 ms (r1, r3) and 250 ms (r1, r3), higher in the other. Medians 0.91 vs 1.00 (250), 0.61 vs 0.58 (500).
- Inferred: most of a frame's cost is the engine's redraw path (hook dispatch, state write, tree, paint). Floor above its still: +0.59 s per 240 redraws, about 2.5 ms each. The real bar adds perhaps 0.1-0.5 s per 60 s at 250 ms, inside the run-to-run spread.
- The laid-out line is already kept: `barLayout` is a `derive`, and `layout()` ran 3-4 times per session against 180-364 draws (counted in full and cut).
- The first run of this table was stopped by Claude Code for low system memory after full-250 r3; full-500, cut-250 and cut-500 of r3 ran afterwards (7.7 GB free then).

## Can part of a StatusLine redraw alone? No (observed; d.ts read)
- A timer writing an atom read by StatusLine, 65 ticks: hook ran 67 times, a function-tag child (`<Child />`) ran 67 times, a `derive` over an unchanged atom computed once. PromptHint, reading another atom (16 ticks), ran 22 times: it was not re-run by the StatusLine's atom.
- A tree is plain data. An async child that reads its own atom makes the hook's drawing invalid: `better-tui: ui.render hook skipped: threw better-tui: returned a drawing that holds an object that is not pla[in data]`, every tick. The hook still re-ran each tick.
- So the unit of redraw is one site's whole hook. Only sites (StatusLine, PromptHint, ...) redraw separately. `$.ui.invalidate("ui.render")` reaches every instance the plugin's matchers select (d.ts, InvalidatableEventName), so it is coarser.
- The terminal write is already partial: about 70 bytes per frame in floor, full and cut alike (the changed cells).

## Engine-run animation from a mod: none found
- Observed: StatusLine Texts with `color` set to each name, idle 10 s: 0 bytes of output. `autoAccept` 175;135;255, `autoAcceptShimmer` 208;180;255, `rainbow_red` 235;95;87, `rainbow_red_shimmer` 250;155;147 and `claudeShimmer` 235;159;127 resolve as static colours. `autoAccept-shimmer`, `rainbow-animated`, `rainbow` and `nonsense` draw uncoloured.
- Read: d.ts `TextProps` has no animation or effect prop; `Color` is a `ThemeKey` or a string; StatusLine draws only Box, Text and Link. In the binary `autoAccept-shimmer` and `rainbow-animated` appear once each, side by side in a string table (offsets 115913303, 115913321), with no readable code around them; that they are the effort picker's internal style names is inferred.
- Not probed: an undeclared animation prop on Text; `hover` (pointer only, read).

## Not settled
- A turn running (all runs idle); 125 ms in this round; Windows Terminal's paint; a difference under about 0.3 s per 60 s (needs many more rounds on a quiet PC).

## Leftovers
Transcripts and session state under `~/.claude/projects/C--dev-better-tui/`, the repo's project entry in `~/.claude.json`. `settings.json`, `known_marketplaces.json` and `themes/better-tui-*.json`: same sha256 before and after. Repo clean. Harness, probe plugins and raw output: `C:\Users\Home Office\AppData\Local\Temp\claude\s\705111688944\scratchpad\anim-probe2\` (`build.py`, `cost.py`, `out\cost.log`).
