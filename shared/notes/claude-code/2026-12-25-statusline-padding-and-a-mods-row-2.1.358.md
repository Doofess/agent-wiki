# StatusLine `padding` does not narrow a mod's status line (2.1.358)

Engine 2.1.358, Windows 11, probed 2026-12-24/25 (the date rolled over mid-probe) by engine-scout. For review finding on Doofess/better-tui#49.

## Answer (observed)

A hook's own `StatusLine` tree is **not** narrowed by `statusLine.padding`. Its row is exactly `props.columns` cells (terminal width minus 4: 2 cells blank each side), with padding 2 or 5. A line of exactly `columns` cells shows whole.

`padding` insets only the engine's drawing of the command's printed text (the tree from `next(e)`): padding 5 took 5 cells from each side of the `columns` row.

## Method

Real interactive TUI under a ConPTY of the probe's own (no window), cwd `C:\dev\better-tui` (trusted), no prompt sent, real config. `claude --model haiku --effort low --no-chrome --permission-mode dontAsk --disallowedTools Agent --strict-mcp-config --settings <flag> --plugin-dir <probe mod> --debug-file <log>`. Probe mod named `better-tui` (installed one off in the flag file) hooks `StatusLine` with a line of exactly `columns` cells ending `<END>` in `<Text wrap="truncate-end">`, returned either as the root ("Text" below, the plugin's own shape) or as the first row of a column `Box` with further test rows ("Box"). Screen rebuilt from the bytes written before exit. Silent command: `node -e "require('fs').appendFileSync(<file>,'ran ')"` (the file confirms it ran). Harness: `C:\Users\Home Office\AppData\Local\Temp\claude\s\634527521646\scratchpad\pad-probe\` (`drive.py`, `render.py`, `mod\`, `out\`).

## Results (observed)

Screen columns are 0-based; `end` is exclusive.

| Terminal | `statusLine` | renderer | root | `columns` | `text` | row of a `columns`-cell line |
|---|---|---|---|---|---|---|
| 120 | none (`--setting-sources project,local`) | fullscreen | Box | 116 | null | 2..118, whole |
| 120 | command `""` | fullscreen | Box | 116 | null | 2..118, whole |
| 120 | silent command, no padding | fullscreen | Box | 116 | null | 2..118, whole |
| 120 | silent, padding 2 | fullscreen | Box | 116 | null | 2..118, whole |
| 120 | silent, padding 5 | fullscreen and default | Box and Text | 116 | null | 2..118, whole |
| 80 | silent, padding 2 | fullscreen | Text | 76 | null | 2..78, whole |
| 200 | silent, padding 5 | fullscreen | Text | 196 | null | 2..198, whole |
| 120 | printing command, padding 0, `next(e)` | fullscreen | engine | 116 | the text | 2..118 |
| 120 | printing command, padding 5, `next(e)` | fullscreen and default | engine | 116 | the text | 7..113 (106 cells) |

Under padding 5 a `<Box width="100%" justifyContent="space-between">` also spanned 2..118. A `columns - 2p` line ended 2p cells short of the edge.

## What a mod can read (question 3, moot)

`(await $.settings.read({ key: 'statusLine' }))?.padding` returned 2 and 5 inside the draw, `--settings` value included (observed). No measured width of the status line's row found in the d.ts (searched `measure`, `onLayout`, `onResize`: read).

## The d.ts wording

`StatusLine.columns`: "The columns of the footer's row, the setting's padding among them" (read). Observed meaning: the padding lies inside `columns`, and applies to the command's output, not to a hook's tree.

## Not found / not tried

- Binary layout code: not found. Searched `statusLine?.padding`, `paddingX:`, `isManaged:`, `component:"StatusLine"`, `maxRows:`; only string-table hits (the UI code is bytecode).
- Not tried: managed `isManaged` command, a running turn, footer notices at the right, macOS/Linux, terminals under 80 columns.
- Observed behaviour, undocumented: an update could change it.

Real config: `enabledPlugins` and `known_marketplaces.json` sources unchanged after the runs.
