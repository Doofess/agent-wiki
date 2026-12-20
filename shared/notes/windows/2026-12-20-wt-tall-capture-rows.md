# How many rows a Windows Terminal tab holds, and the tallest window (2026-12-20)

Probed by the skill-writer building `Doofess/claude-setup` #435 (PR #460), lead session `claude-setup-lead-c22a`, from its report of 2026-12-20. Windows Terminal 1.25.3131.0, one 3440x1440 monitor at 96 dpi, the dev PC. Read-only probe scripts in that lead's scratchpad (`i435\`): `console_size.py <pid> <outfile>` (`FreeConsole`, `AttachConsole(pid)`, `GetConsoleScreenBufferInfo(CONOUT$)`, writing `srWindow`'s columns and rows); `rects.ps1 -Token <token>` (the demo window's `GetWindowRect`, `GetClientRect`, `DwmGetWindowAttribute(9)` frame and `GetDpiForWindow`, then `console_size.py` on the demo's `claude.exe`); `font_metrics.py <ttf>` (the font's `head`, `hhea` and `OS/2` vertical metrics). Each capture is `capture.ps1` from the live-check skill; kept demos were stopped with `stop-demo.ps1`. Supersedes, for this PC, the 2026-12-19 note's inferred figures ([note](2026-12-19-wt-size-row-cap.md)).

## Runs

| Capture | Window | Client | Console |
|---|---|---|---|
| default (30 rows), `-Keep` | 1249x665 | 1233x657 | 120 cols, 30 rows |
| `-Rows 60 -Keep` | 1249x1265 | 1233x1257 | 120 cols, 60 rows |
| `-Rows 100 -Keep` | 1249x1460 | 1233x1452 | 120 cols, 69 rows |
| `-FontSize 9 -Rows 90` | 1249x1460 | 1233x1452 | 171 cols, 93 rows |
| `-FontSize 10 -Rows 80` | 1249x1460 | 1233x1452 | 150 cols, 82 rows |
| `-FontSize 9 -Columns 84 -Rows 90` | 889x1460 | 873x1452 | 120 cols, 93 rows |
| `-Font Consolas` | 1249x665 | 1233x657 | 133 cols, 30 rows |

All at dpi 96; the DWM frame is the client plus 2x1 px. Terminal's settings (`LocalState\settings.json`, lines 38-41): `"font"` with `"cellHeight": "1.25"` and `"face": "JetBrainsMono Nerd Font"`, no size or padding. `JetBrainsMonoNerdFont-Regular.ttf`: upem 1000, hhea and typo ascent 1020, descent -300, gap 0, so its own line height is 1.32 (21 px at 12 pt).

## What they show

- The window is capped at 1460 px tall (Windows' maximum track height on this screen): `-Rows 100` gets a 1452 px client and 69 rows. Observed, no longer an inference.
- A row is `round(size x 96/72 x cellHeight)`: 20 px at 12 pt with `cellHeight` 1.25 (not the font's 21), 15 px at 9 pt, 17 px at 10 pt (16.67 rounded).
- The client area not in the grid is 57 px at the default 8 px padding (657 - 30x20 = 1257 - 60x20): 41 px plus top and bottom padding. The 2026-12-19 note's 56 px was one short, and it missed `cellHeight`.
- Rows = `floor((client - 57) / row height)`. The window rectangle is 8 px taller than the client.
- A smaller font keeps the tab's width, so it gains columns: 171 at 9 pt (7 px a column against 10); `-Columns 84` gives 120.
- A `-Font Consolas` profile held 30 rows where Consolas without `cellHeight` would give 31, so a profile takes `cellHeight` from `profiles.defaults`.
