# How many cells Claude Code counts for better-tui's Symbol icons (2026-12-24)

Claude Code 2.1.357, Windows 11 (build 26300). For Doofess/better-tui#28 / #36. 2.1.353 (the plugin's minimum) is no longer installed (only 2.1.355-357), so it was not checked.

## Answer
- **Observed:** of every symbol in #28's three sets, only `☰` U+2630 and `☷` U+2637 are counted as two cells. All others are one.
- **Observed:** all of U+2600-27BF was measured. Two cells: U+2614-2615, 261D, 2630-2637, 2648-2653, 267F, 268A-268F, 2693, 26A1, 26AA-26AB, 26BD-26BE, 26C4-26C5, 26CE, 26D4, 26EA, 26F2-26F3, 26F5, 26F9-26FA, 26FD, 2705, 270A-270D, 2728, 274C, 274E, 2753-2755, 2757, 2795-2797, 27B0, 27BF. Everything else there is one.
- **Read:** the binary carries the string `Bun v1.5.0 (6a65ecb61)`.
- **Observed:** in U+2600-27BF the engine differs from Bun 1.4.2 `stringWidth(ambiguousIsNarrow)` only at U+261D, 26F9, 270C, 270D (engine 2, Bun 1.4.2 1). All four are emoji characters, so the rule rejects them anyway. None is in the sets.

## Method
- Probe mod drawing an `AbovePrompt` tree; each symbol three times in a `<Box width={3}>`: `ccc` on one row means one cell, one per row means two.
- Own ConPTY (`@lydell/node-pty`, inbox conhost) read by `@xterm/headless` (default Unicode 6 widths). No window opened.
- `claude --model sonnet --permission-mode dontAsk --disallowedTools Agent --no-chrome --plugin-dir <probe> --settings <better-tui disabled, no status line, tui>` from `C:\dev\better-tui`, no turn run. Real `~/.claude`.
- Harness: `C:\Users\Home Office\AppData\Local\Temp\claude\s\705111688944\scratchpad\iconw\` (`gen.mjs range|rows`, `h\run.cjs`, `parse.mjs`; screens `range.screen.txt`, `rows-fullscreen.screen.txt`, `rows-default.screen.txt`).

## What a two-cell count does where the terminal draws one cell
**Observed**, `fullscreen` and `default` renderers alike. Inbox conhost counts U+2630 and U+2637 as one cell (`GetConsoleScreenBufferInfo` cursor X = 1), and xterm headless too.
- Gap: one extra blank cell after the symbol. `☰` + one space + word shows two blanks; `☰Read` with no space shows one.
- What follows does not drift: it sits at the column the engine counted. A background fill covers the blank cell.
- Redraw: a row alternating between other text and `☰ ...` left no stale character.
- Truncation: in a width-10 `truncate-end` Text the ellipsis stays at the same column and one letter fewer shows. `☰abcde` in width 6 reads `☰ abc…`, where a one-cell symbol fits whole.
- Wrap: the row breaks one cell earlier (width-3 Box holds one `☰`, not three).
- A right-aligned (`space-between`) piece stays where it was; the free space between looks the same.
- Not probed: the engine's own status line, and how better-tui's own bar layout counts.
- **Inferred:** the bytes the engine writes were not seen (ConPTY re-renders them), so behaviour on a terminal with no ConPTY (macOS, Linux) is not shown. A terminal that draws these two cells wide (Unicode 16 made U+2630-2637 East Asian Wide) would show no extra gap.

## Candidates: one cell in the engine, no `\p{Emoji}` (observed; not picked, not looked at in any terminal here)
- Read: ❏ U+274F LOWER RIGHT DROP-SHADOWED WHITE SQUARE; ❐ U+2750 UPPER RIGHT DROP-SHADOWED WHITE SQUARE; ❑ U+2751 LOWER RIGHT SHADOWED WHITE SQUARE; ❒ U+2752 UPPER RIGHT SHADOWED WHITE SQUARE; ❡ U+2761 CURVED STEM PARAGRAPH SIGN ORNAMENT; ☐ U+2610 BALLOT BOX; ⛶ U+26F6 SQUARE FOUR CORNERS; ✑ U+2711 WHITE NIB.
- 7-day meter: ⚃ U+2683 DIE FACE-4; ⚄ U+2684 DIE FACE-5; ⚅ U+2685 DIE FACE-6; ⛁ U+26C1 WHITE DRAUGHTS KING; ⛃ U+26C3 BLACK DRAUGHTS KING; ⛝ U+26DD SQUARED SALTIRE; ♯ U+266F MUSIC SHARP SIGN; ⛋ U+26CB WHITE DIAMOND IN SQUARE.
- Earlier VS Code looks (`2026-12-23-vscode-terminal-symbol-icons-2.1.357.md`): ❏ ❐ ❑ ❒ spill to x 11; ⚃ ⚅ read as small filled squares; ⛶ spills 0..11.

## Changed outside the scratch folder
Only this note. `settings.json` and `known_marketplaces.json` were not read before the probes; their write times (2026-12-23 15:44, 2026-12-24 00:17:10) both precede the first launch (00:18 local).
