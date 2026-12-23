# The look in VS Code's terminal for Doofess/better-tui#36 (2026-12-24)

Claude Code 2.1.357, VS Code 1.151.1 (5333c1dd67), Windows 11 10.0.26300. Plugin: builder branch at `e76db5e`. Everything below is **observed** (2026-12-24) unless marked.

## Method
- Harness of the 2026-12-23 notes, in `C:\Users\Home Office\AppData\Local\Temp\claude\s\603159412545\scratchpad\vsc36\` (`lib.mjs`, `probe.mjs`, `launch.mjs`, `ctl.mjs`, `sweep.mjs`, `measure.mjs`, `snap.mjs`, `out\`). Scratch `--user-data-dir`, `--extensions-dir`, `--shared-data-dir`; also launch flags `--disable-updates --skip-add-to-recently-opened --disable-workspace-trust`; no telemetry or update setting in the profile; no font setting (Consolas 14 px, cell 7x17 at devicePixelRatio 1). Dark 2026; one light run (Light Modern, Claude theme `light`).
- Pictures by CDP `Page.captureScreenshot` of the scratch window; widths by CDP `Emulation.setDeviceMetricsOverride`. No synthesised input.
- Claude in the terminal: `TERM_PROGRAM=vscode`, `BETTER_TUI_NERD_FONT=0`, `--model sonnet --permission-mode dontAsk --disallowedTools Agent --no-chrome`, settings with allow rules for the project folder only, empty `statusLine`, `remoteControlAtStartup: false`, `prefersReducedMotion: true`. Project folder `C:\dev\livecheck-scratch\better-tui-lead-8ef5\vsc36` (real `~/.claude`, needs the login).
- Plugin loaded as copies in the scratchpad, never from the worktree (unchanged, `git status` empty before and after):
  - `plugin-copy`: unmodified (sessions `turn` with `--verbose`, `plain` without, `ctx` = `/context`).
  - `plugin-unfold`: **probe edit**, the ToolUse hook no longer passes `isExpanded === true` rows to the engine, so `--verbose` shows better-tui's own rows.
  - `plugin-five` (sessions `five`, `light`): that edit plus `plans.five_hour ??= { percent: 12 }` and a `console.log` of `rateLimits`.

## Two things the brief assumed that do not hold
- **`--verbose` does not show better-tui's rows.** It draws the engine's (`● Read(C:\…\notes.txt)`, `⎿ Read 2 lines`): the hook passes `isExpanded` rows through (picture `turn-wide.png`). Without `--verbose` the read folds into `Read 1 file` and the search into `Searched for 1 pattern`; only Edit and Write rows are the plugin's (`plain-wide.png`). No view of the unmodified plugin in these sessions drew a `☰` row. The `☰` look comes from the probe edit (same row code: `iconText`, `cellsIn`, `cut`).
- **The account reported no 5-hour window**: log line `PROBE rateLimits [{"kind":"seven_day","percentUsed":55,...}]`, so `⧗` is absent from the unmodified bar. It was drawn with the stand-in.

## Measured (ink px inside the window; blank = empty cells between the symbol's cell and the next text's cell)
| Symbol | Blank cells | Ink gap px | Ink x in its cell |
|---|---|---|---|
| ▲ prompt card | 2 | 13 | 0..7 |
| ❖ command card | 2 | 9 | 0..11 |
| ☰ read row | 2 | 9 | 1..11 |
| ✎ edit row | 2 | 8 | 1..12 |
| ↓ write row | 2 | 13 | 1..6 |
| ⌕ search row | 2 | 13 | 0..7 |
| ✻ model | 2 | 10 | 1..10 |
| ↯ effort | 2 | 13 | |
| ≡ context | 2 | 14 | |
| ⧗ 5H (stand-in) | 2 | 15 | 0..6 |
| ☷ 7D | 2 | 9 | 1..11 |
| ✇ time | 2 | 10 | |
| ⛊ hint, plugin hands the hint to Claude Code | **1** | 3 | 1..12 |
| ⛊ hint, plugin draws the hint itself | 2 | 9 | 1..12 |

Nothing boxed, squeezed, cut or touching the next word; the light run looks the same (by eye, not measured: `measure.mjs` assumes the dark background).

## The hint line's two spaces (answers the builder's question)
- Wide, all pieces on the bar (`five-wide`, `plain-wide`, `ctx-wide`, `light-wide`): one blank, `(` starts in cell 22 (`⛊` in 20). Same at 74 and 73 columns (measured) and at 40 (by eye on the 6x crop `five-40-hint-zoom.png`). The rewritten `hint` passed to `next` loses a space (the engine collapses it: inference from the code path).
- Narrow, with moved pieces beside the hint (`five-92`..`five-97`, `plain-75`, `plain-76`): two blank, `(` in cell 23.

## Narrow widths
- 7-day meter, stand-in bar: whole on the bar at 96 columns (line ends at column 93, 0-based); at 95 moved whole to the hint line. Unmodified bar: whole at 75 (`☷` at column 55), dropped at 74. Both are exactly `columns - 4` against the line counted with `☷` as two cells: not a cell early, never cut or wrapped. At 74 `☷` is drawn nowhere (observed); that it did not fit beside the hint is inference.
- At 40 columns the hint line's ` · ` sits on a row of its own below `don't ask on ⛊(shift+tab to cyc…` (observed, `five-40.png`; cause not determined, `plugin-five` copy).
- Read row `☰  Read notes.txt` (`plugin-five` copy only) (17 cells counted): whole at 17 columns, ending in the last column; at 16 `Read notes.t…`. Not early, not wrapped. Pictures `read-17-top.png`, `read-16-top.png` (2x crops; viewport 3000 px high so the row stays on screen).

## Pictures (`…\vsc36\out\`)
`turn-wide`, `plain-wide`, `unfold-wide`, `five-wide`, `ctx-wide`, `light-wide`, `rows-zoom`, `command-zoom`, `status-zoom`, `hint-zoom`, `five-97/96/95`, `plain-76/75/74`, `read-17-top`, `read-16-top` (all `.png`).

## Left on the PC
- Jump list `1ced32d74a95c7bc.customDestinations-ms` rewritten (same size).
- `~/.claude.json` project entry and `~/.claude/projects/C--dev-livecheck-scratch-better-tui-lead-8ef5-vsc36` (transcripts).
- `known_marketplaces.json` changed: written 01:26:35 local during the `/context` session's start; `claude-plugins-official.lastUpdated` carries that time (inference: a marketplace refresh; only a hash was saved before, so other changes to the file cannot be ruled out). `enabledPlugins`, `settings.json`, the generated themes, `argv.json`, `%APPDATA%\Code` settings and `storage.json`, `.vscode-shared`, extensions, `.claude/ide` unchanged.
- The project subfolder and the scratch VS Code profiles removed; `…\better-tui-lead-8ef5\` itself stays, empty. No process of the probe left.
- Not this probe's: `~/.claude/projects/…-better-tui-lead-8ef5-hint-blanks` (01:23 local), so another probe used the lead folder meanwhile (inference).
