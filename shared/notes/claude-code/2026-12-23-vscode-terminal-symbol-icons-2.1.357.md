# better-tui's Symbol icons in VS Code's integrated terminal (2026-12-23)

Claude Code 2.1.357, VS Code 1.151.1 (5333c1dd67), Windows 11. Freehand probe with the owner's word (2026-12-23). Method: `2026-12-23-vscode-terminal-live-windows-round-2-2.1.357.md`. Prototype `specimenSheet` from worktree `agent-acff9fbcdcba6537f` at `482a5f9`, loaded as a copy in the scratchpad (the worktree stayed clean). Real `~/.claude` (needs the login). Scripts and pictures: `C:\Users\Home Office\AppData\Local\Temp\claude\s\705111688944\scratchpad\vsc-sym\` (`run.mjs`, `ink.mjs`; second round `print.mjs`, `run2.mjs`, `ink2.mjs`; `out\`).

## Setup (observed)
- Scratch user-data, extensions, shared-data; `--disable-updates --skip-add-to-recently-opened`; round 1's quiet keys; `window.newWindowDimensions: maximized`; `terminal.integrated.defaultLocation: editor` (a folder-open task's terminal did open in the editor area). Light run also `workbench.colorTheme: Light Modern`; dark unset (got Dark 2026).
- Claude: `dontAsk`, Agent dropped, no prompt, `theme` `dark` / `light` in its `--settings`. The terminal was 436x75, the clip 3052x1275 at devicePixelRatio 1.

## Renderer and font
- WebGL (observed: a `webgl2` canvas, no `.xterm-rows`).
- Font: `Consolas, 'Courier New', monospace`, 14 px (**read** in the shipped workbench: the defaults; the observed 7x17 cell agrees; the computed font was not read from the DOM).
- `terminal.integrated.rescaleOverlappingGlyphs` exists, default `true` (read).
- `minimumContrastRatio` unset (VS Code's 4.5 applies).

## The rescale rule (read, xterm addon-webgl in `node_modules.asar`; cause confirmed by the second round)
`allowRescaling`: single-cell glyph above U+00FF whose ink is wider than `ceil(1.5*cell)`, or wider than the cell and reaching past 1.5 cells from its left edge, is squeezed to `cell - 1`. Exempt (`isEmoji`): U+2600-26FF and U+2700-27BF among others, so those spill into the next cell. It does not depend on East Asian Width.

## Sheet readings (observed, both themes alike; ink in px from the cell, cell 7 px)
All drawn, no box or blank, none cut off.

| Symbol | Ink x | Reading |
|---|---|---|
| ▲ U+25B2 | 0..7 | fine |
| ⌘ U+2318 | 1..6 | squeezed: tall narrow shape, hard to recognise |
| ❯ U+276F | 0..6 | fine |
| ✎ U+270E | 1..12 | whole, spills into the space; 1-2 px before the word |
| ↓ U+2193 | 1..6 | fine |
| ⌸ U+2338 | 1..6, y 0..15 | squeezed: narrow box nearly the row's height |
| ⌕ U+2315 | 0..7 | fine, small |
| ★ U+2605 | 0..10 | spills, 3 px gap |
| ? | | fine |
| ⊕ U+2295 (both web rows) | 0..5 | squeezed into a narrow oval, reads like a theta |
| ⏚ U+23DA | 0..9 | fine |
| ☼ U+263C | 0..7 | fine, small |
| ⬢ U+2B22 | 1..9 | not squeezed here, but see below (borderline) |
| ⛊ U+26CA | 12 px wide | whole, spills; 2 px before `(` |
| ☍ U+260D | 0..8 | whole, 5 px gap |

Branch rows that differ: U+26AF ⚯ touches `main` (14 px, exempt from the rule); U+29DF ⧟ and U+22B6 ⊶ squeezed to small blobs.

## Second round: stand-ins, plain text, no Claude Code (observed)
A folder-open task ran a node script (grey default text, dark theme), once with defaults, once with `terminal.integrated.rescaleOverlappingGlyphs: false`. Pictures: `out\terminal-rescale-on.png`, `out\terminal-rescale-off.png`, `out\block4x-rescale-on.png`, `out\block4x-rescale-off.png`. "Squeezed" = narrower with the setting on than off. "Clean" = ink within x 0..7.

| Group | Squeezed (on → off width, ink x) | Spills in both | Clean |
|---|---|---|---|
| Command | ⌘ (1..6 → 1..12), ◆ ◈ (1..6 → 1..10) | ⎔ 0..9 | ► » § ⌁ ⟫ |
| Read | ⌸ (1..6 → 1..12), ▤ ◫ (0..5 → 0..10), ▭ (0..5 → 0..12), ▯ (1..6 → 2..11) | ☰ 1..11 | ≡ □ ¶ |
| Web | ⊕ ⊙ (0..5 → 0..12), ◎ ◉ ◍ (0..5 → 0..10), ⌾ (1..6 → 1..12) | ∅ 0..8 | ○ Φ ¤ |
| Rest of set | ⬢ (1..6 → 1..10) | ✎ 1..12, ★ 0..10, ⏚ 0..9, ⛊ 1..12 | ▲ ❯ ↓ ⌕ ? ☼ |
| Status bar | ◷ ▦ ◴ (0..5 → 0..10) | ✻ 1..10, ☍ 0..8 | ⚷ ↯ ≡ ⑂ |

- With the setting off the squeezing goes: every squeezed symbol draws at full shape and spills. ⌸ ⊕ ⊙ ▭ then end 1-2 px before the word after one space.
- The clean ones are unchanged between the two runs. ○ and □ are small (ink about 7x7).
- ⬢ was 1..9 in the sheet run (coloured text) and 1..6 here (grey text), both with defaults. Inference: it sits on the rule's 10.5 px edge and the antialiased width differs by colour.

## Also seen
- The status bar and permission hint drew boxes: the plugin reads the owner's `%APPDATA%\Code\User\settings.json` (a Nerd Font there) from a scratch window on Consolas (design correction E3). The sheet does not depend on it.
- The engine's snow effect and a "You've got mail" notice were on screen.

## Shared files, before and after (sha or listing)
First round. Unchanged: `~/.vscode/argv.json`, `~/.vscode-shared`, `%APPDATA%\Code` settings and `storage.json`, VS Code program folder listing, `~/.vscode/extensions`, `~/.claude/ide`, `~/.claude/settings.json` (and `enabledPlugins`), `known_marketplaces.json`, `~/.claude/themes`.
Changed: jump lists (`1ced32d74a95c7bc` rewritten, 3588 to 2017 bytes, names Code.exe; `5b74df9d69366704` new time, same size, names claude.exe: its writer not identified); `~/.claude.json` gained two project entries.
Second round: all unchanged but `1ced32d74a95c7bc` (new time, same size). `~/.claude.json` project keys unchanged.

## Left behind
- `~/.claude.json` project entries and `~/.claude/projects/` folders for `C:\dev\livecheck-scratch\better-tui-lead-eefa\sym-dark` and `sym-light` (first round). The folders themselves were removed.
- No process of the probe running. Own PIDs: `claude.exe` 41176, 57376 and the print scripts' `node` 57920, 29564 stopped; the four VS Code instances closed by `Browser.close`; no `Code.exe` before or after.

## Third round: the owner's pick list (engine-scout for lead better-tui-lead-eefa, 2026-12-23)
VS Code 1.151.1 as above, no Claude Code session, no plugin; one run, defaults, dark theme (**observed**). Harness copied to `scratchpad\vsc-sym3\` (`print.mjs` rows changed, `run2.mjs` also reads each symbol's natural width from a page canvas in `14px Consolas, 'Courier New', monospace`, `ink2.mjs`). Command: `STAGE=three node run2.mjs three 9341`, then `node ink2.mjs`. Terminal 436x75, WebGL, clip 3052x1275 at devicePixelRatio 1. Pictures: `out\terminal-three.png`, `out\block4x-three.png` (left 960x1262, 4x).

"Squeezed" here = natural width over the cell but drawn 0..5 or 1..6 (inference from canvas width against drawn ink; no rescale-off run this round). "Spills" = ink past x 7.

| Group | Squeezed | Spills | Clean |
|---|---|---|---|
| Subagent | ⬢ ▣ ◼ | none | ● ■ ◊ ♦ ◘ ☻ |
| 5-hour | ◷ ◔ ↻ | none | ○ ◌ ∘ (∘ small) |
| 7-day | ▦ | none | ▓ ▒ ■ □ ▬ # (▓ ▒ 0..6, full row height y 0..16) |
| Session time | ◴ ◔ ↻ | none | ○ ∞ τ ◦ → |
| VS Code set, both spacings | none | ✎ 1..12, ★ 0..10, ⏚ 0..9, ⛊ 1..12 | ▲ ► ❯ ↓ ¶ ⌕ ? Φ ☼ ● |
| Status bar | none | ✻ 1..10, ☍ 0..8 | ⚷ ↯ ≡ |

- No spill touches the next word. Gaps with one space: ✎ 2 px, ⛊ 2 px, ★ 3 px, ⏚ 4 px; with two spaces 9 px or more.
- ◘ reaches the row's bottom (y 3..16).
- `ink2.mjs` prints `gap 0` for ▲ ► with one space: its window takes in the next letter's left edge; the picture shows a clear gap.

Shared files (`snap.mjs` before and after): all unchanged but jump list `1ced32d74a95c7bc` (new time, same size 2017). No `Code.exe` before or after. Own processes: VS Code pid 24296 closed by `Browser.close`, print script `node` 63040 stopped. This run's scratch profile `vsc-sym3\inst` removed.

## Fourth round: stand-ins from the never-squeezed blocks (engine-scout, 2026-12-23)
Same harness, VS Code and protections; no Claude Code, no plugin; one run, defaults, dark (**observed**). Every row has two spaces. Two columns (groups 1-4, 5-8) so it fits 75 rows. `STAGE=four node run2.mjs four 9342`, then `node ink4.mjs`. Pictures: `out\terminal-four.png`, `out\block4x-four-groups1-4.png`, `out\block4x-four-groups5-8.png`.

| Group | Squeezed (ink x) | Spills past x 7 | Within the cell |
|---|---|---|---|
| Command | ⌘ 1..6 | ❖ 1..11, ➤ 0..12, ➜ 1..12, ✦ 1..10, ⚙ 0..11, ✱ 1..10, ☛ 1..11 | ► ❱ (0..5, narrow by itself) |
| Read | ⌸ 1..6 | ☰ ☷ ☲ ❏ ❐ ❑ ❒ 1..11 | ¶ |
| Web | ⊕ 0..5 | ☉ ⚇ 1..10, ✪ ❂ ☸ 0..11, ⛒ 0..13, ⚭ 0..8 | Φ |
| Subagent | ⬢ 1..6 | ☗ ⚑ 0..9, ⛋ 0..13, ❖ ✦ ⚉ 1..11, ⛂ ⛃ 1..12, ♟ 3..10 | ♦ |
| 5-hour | ◷ 0..5 | ☉ ⚆ 1..10 | ☽ |
| 7-day | ▦ 0..5 | ☷ 1..11, ⚃ ⚅ 1..9, ⛶ 0..11 | none |
| Session time | ◴ 0..5 | ✇ 0..11, ⛭ 0..13 | ⚲ ☽ |
| Whole set | none | ❖ ☰ 1..11, ✎ 1..12, ★ 0..10, ⏚ 0..9, ⛊ 1..12 | ▲ ❯ ↓ ⌕ ? Φ ☼ ♦ |

- No emoji glyph (canvas draw of each symbol has 0 coloured pixels), no box or blank (none matches the missing-glyph draw; all have a shape in the picture). The picture has coloured antialias fringes on all text, letters included.
- No symbol touches the next word: the widest end at x 13, the word starts at x 20-22. No symbol took two cells.
- By eye: ⚃ ⚅ read as small filled squares (pips unclear), ⛂ ⛃ as low blobs, ⚭ is tiny.
- "Squeezed" is again inferred from canvas natural width against drawn ink.

Shared files: all unchanged but jump list `1ced32d74a95c7bc` (new time, same size). No `Code.exe` before or after. VS Code pid 40204 closed by `Browser.close`, `node` 51380 stopped, `vsc-sym3\inst` removed.

## Fifth round: hourglasses, the status bar, the picked card set (engine-scout, 2026-12-23)
Same harness, VS Code and protections; no Claude Code, no plugin; one run, defaults, dark (**observed**). Two spaces after each symbol. `STAGE=five node run2.mjs five 9343`, then `node ink5.mjs`. Pictures: `out\terminal-five.png`, `out\block4x-five.png`.

| Symbol | Cells | Colour | Squeezed | Ink x (width px) |
|---|---|---|---|---|
| ◷ U+25F7 | 1 | no | yes | 0..5 (6) |
| ⧖ U+29D6 | 1 | no | no | 0..6 (7) |
| ⧗ U+29D7 | 1 | no | no | 0..6 (7) |
| ⌛ U+231B | 2 | yes (emoji) | no | 4..14 (11) |
| ⌛ U+231B U+FE0E | 2 | no | no | 0..7 (8) |
| ⏳ U+23F3 | 2 | yes (emoji) | no | 4..14 (11) |
| ⏳ U+23F3 U+FE0E | 2 | no | no | 0..7 (8) |
| ⧓ U+29D3 | 1 | no | yes | 0..5 (6), tiny |
| ⧑ U+29D1 | 1 | no | yes | 0..5 (6), tiny |
| ☉ U+2609 | 1 | no | no (exempt) | 1..10 (10) |

- "Cells": the word starts at x 21 (one cell) or x 28 (two).
- FE0E does change the drawing: monochrome, narrower, left-aligned in the cell. It does not change the width: still two cells, so the gap before the word is about 20 px (ink ends x 7), against about 13 px after the emoji form. In a status bar line it pushes the rest one cell right.
- Status bar (four lines) and card set (15 rows): nothing squeezed, coloured, boxed or touching the next word. ⌕ on the web search row draws 0..7.

Shared files: all unchanged but jump list `1ced32d74a95c7bc` (new time, same size). No `Code.exe` before or after. VS Code pid 47524 closed by `Browser.close`, `node` 60624 stopped, `vsc-sym3\inst` removed.
