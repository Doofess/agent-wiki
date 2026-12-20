# Background-tasks pill colour and the `background` theme key, engine 2.1.353, 2026-12-19

Scout: engine-scout. Binary `~/.local/share/claude/versions/2.1.353` (326468768 bytes); d.ts on disk is the 2.1.352 copy. Marks: **observed** = a `capture.ps1` probe ran; **read** = text only.

## Answer
1. `background` is still a theme key on 2.1.353 (observed). It resolves in every built-in theme; it is not in the d.ts `ThemeKey` list nor in the docs' token table, but a drawn tree accepts it (d.ts 2409: `Color = ThemeKey | string`; 2.1.337 note: any palette token paints).
2. Its values (observed, probe mod `swatchfull` drawing `<Text color=key>` and `<Text backgroundColor=key>`, pixel read, both gave the same rgb):

| theme / window | `background` |
|---|---|
| `dark` on Campbell #0C0C0C | 0,204,204 = #00CCCC |
| `light` on One Half Light #FAFAFA (`-Background f6f5f3`) | 0,76,128 = #004C80 |
| `auto` on #0C0C0C | 0,204,204 (same as dark) |
| `auto` on #F6F5F3/#FAFAFA | 0,76,128 (same as light) |

   A made-up key (`bgnotakey`) drew the terminal default fg (204,204,204 dark; 56,58,66 light) and no fill, so the key is real, not a fallthrough.
3. Contrast (computed, WCAG): #00CCCC on #0C0C0C 9.79:1, on #FAFAFA 1.91:1, on #F6F5F3 1.83:1 (the reviewer's "about 1.8" is right for dark-theme cyan on a light window). #004C80 on #FAFAFA 8.58:1, on #F6F5F3 8.22:1, on #0C0C0C 2.18:1.

## The pill itself: NOT proven (unknown)
- I could not draw the engine's `1 shell` pill. Searching the 2.1.353 binary (`rg -a -b`) for the pill's component text (`background tasks`, `shell` plural, `isHovered`, `inverse` near it, `/tasks to see`): the app's JavaScript is not plain text in this build. Only the string pool is (the theme colours as bare `rgb(...)` literals, no key names beside them), so offsets, the text colour key and the inverse-on-hover rule cannot be read. `rgb(0,204,204)` is at byte 108951445 (dark table region, next to `rgb(215,119,87)` 108951459); `rgb(0,76,128)` at 109231487 (light region, next to `rgb(76,76,238)` 109231770). These are pool entries only.
- Live: `capture.ps1 -Tools` has no shell, so no shell pill; a held background agent (`-Tools ... livecheck-hold.txt`, 120x60, dark) drew no pill, only the hint row "(shift+tab to cycle) · ↓ to manage" and "Waiting for 1 background agent to finish". The installed better-tui also draws on that row.
- So "the pill is `background`" rests on: the 2.1.310 note (SKILL.md:122 "Pills are drawn in the theme's `background` colour", "inverse only while hovered or selected"; not re-checked) plus the dark value #00CCCC matching the owner's screenshot cyan (scratchpad `pill-cyan.png`: glyph pixels about (6,219,219) with ClearType on a (35,35,35) cell) . Strong fit, not a read of the 2.1.353 code. Light value #004C80 is dark blue, not cyan.
- To prove it: a probe with a real shell in an interactive session, not available to a `capture.ps1` demo (Bash is denied there).

## Implication for #420 / PR #423
`color="background"` resolves on 2.1.353, so it is not a dead key. It follows the active theme (cyan on dark, #004C80 on light), which is the engine's own pill look if the 2.1.310 note still holds. Under better-tui's generated themes the key is whatever that theme file sets (not probed here).

Probe files (scratch): `...\scratchpad\pill353\` (`probe` mod, `dark.png`, `light.png`, `autodark.png`, `autolight.png`, `sw.py`). Project folder `C:\dev\livecheck-scratch\claude-setup-lead-f202-pill\p1` left for the lead to remove.
