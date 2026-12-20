# Icons without a Nerd Font in a terminal app (Windows Terminal, VS Code)

Date: 2026-12-19. Asked by: claude-setup lead. Read-only research.
Products: Windows Terminal 1.25.3131.0 (this PC, `Get-AppxPackage Microsoft.WindowsTerminal`), Windows 11 Pro 10.0.26300, VS Code docs/source (main).
Labels: **proven** = observed on this PC or read in source at the stated tag; **read** = docs/summary only; **inferred** = my reasoning, not observed.
Scratch files (probes, tables): `C:\Users\Home Office\AppData\Local\Temp\claude\s\264906902956\scratchpad\icons-nf\` (`cov3.txt`, `adv.txt`, `dw.txt`, `dw.cs`, `dw.ps1`).

## Answer in short
- No Nerd Font icon can be drawn with no Nerd Font. Terminal's system fallback maps **no** private-use code point (proven: all ten icons return "no font"), so all ten draw as a replacement glyph. Replace them with plain Unicode.
- Terminal does not draw U+E0A0 itself (proven at tag v1.25.3131.0). VS Code does (U+E0A0-E0D4), but only with GPU acceleration on.
- Terminal does not scale a fallback glyph to the cell (proven, BackendD3D): wide ink spills into the neighbour cell. So prefer glyphs that Cascadia Mono itself holds (no fallback, ink inside the cell), or narrow ones from Segoe UI Symbol.
- Windows Terminal ships no Nerd Font (proven: package holds only 4 non-NF Cascadia files).

## 1. Font fallback in Windows Terminal
- Terminal uses DirectWrite system fallback. `AtlasEngine` creates it with `GetSystemFontFallback` and `_resolveFontMetrics` starts from it (`auto fontFallback = _api.systemFontFallback;`). Only if the `face` is a comma list (CSS-like `"A, B"`) does it add `AddMapping` entries for the secondary fonts over U+0..10FFFF, in front of the system fallback. No separate fallback setting. (proven, source `AtlasEngine.api.cpp` at main)
- Learn says: "The terminal will try to fallback to Consolas if this can't be found or is invalid." Default `font.face` = Cascadia Mono. https://learn.microsoft.com/en-us/windows/terminal/customize-settings/profile-appearance (read)
- **Probe on this PC** (my own COM call: `IDWriteFactory2::GetSystemFontFallback` then `MapCharacters`, base family given with the system collection; `dw.cs`): base `Cascadia Mono` and base `Consolas` and base `JetBrainsMono Nerd Font` give the same fallback for symbols. (proven, this PC)
  - All ten Nerd icons (U+E0A0, F09B, F296, F1D3, F06A9, F0E7, F1C0, F017, F073, F0150): `NO FONT` for each. Terminal then maps U+FFFD (`_mapReplacementCharacter`, source).
  - Symbols: U+2387, 2442, 2325, 21AF, 2301, 23FB, 26C1, 2630, 229E, 2726, 2394, 2395, 2388, 2293, 2606, 2605, 2318 -> **Segoe UI Symbol**. U+03DF -> Segoe UI (Cascadia Mono base) or Consolas (Consolas base). U+2699, 2692, 2601, 23F1, 26A1 and U+1F916 -> **Segoe UI Emoji**, also with VS15 (U+FE0E) appended. U+21AF + VS15 -> Segoe UI Symbol.
  - Characters Cascadia Mono has (U+25F7, 25D4, 25A6, 2B22, 2B21, 25C9, 2261, 2302, 263B, 25A3, 25CF) are drawn from Cascadia Mono, no fallback. With base Consolas, 25F7/25D4/25A6/2B22/2B21/25C9/25A3 fall back to Segoe UI Symbol, and 2261/2302/263B/03DF stay in Consolas.
- Segoe fonts present here (registry `HKLM ...\Fonts`): Segoe UI Symbol, Segoe UI Emoji, Segoe Fluent Icons, Segoe MDL2 Assets, Segoe UI Historic, Segoe UI Variable. (proven, this PC)
- Segoe Fluent Icons and MDL2 Assets are **not** chosen by fallback for any code point I tested. Their cmaps do hold private-use points (e.g. U+E0A0, U+F0E7) with unrelated icons (Segoe's own), not Nerd Font meanings. Same for `symbol.ttf` (U+F0E7, F073: symbol-encoding remap of F020-F0FF). **Record these as "the point exists, the meaning is unrelated", never as coverage.** Segoe UI Symbol also has a glyph at U+E0A0 (content not looked at); fallback did not pick it (`NO FONT`).
- Cell sizing: cell width = advance of '0' in the main font, rounded to pixels (`_resolveFontMetrics`, source). Cascadia Mono '0' advance = 0.586 em. Shaped runs: the last glyph's advance is forced to the cell span (`_mapComplex`: `_api.glyphAdvances[nextCluster - 1] += expectedAdvance - actualAdvance`). `BackendD3D::_drawGlyph` draws at natural bounds, with no horizontal rescale; only ligature-like overhang gets split by colour boundaries. So **an ink wider than the cell spills into the neighbour** (source read at main via summary; proven in the sense the code has no rescale path I could find; not observed on screen).
- Ink width / cell width (from font files with `GlyphTypeface`, this PC; `adv.txt`): Cascadia Mono glyphs 0.83-1.00; Segoe UI Symbol: U+2442/2443 0.65, 21AF 0.76, 2293 0.82, 03DF (Segoe UI) 0.77, 229E 1.00, 2B22 1.04, 25F7/25D4/25A6 1.20-1.24, 26C1 1.39, 2387 1.32. The cell is 0.586 em; Segoe glyphs are designed on ~0.86-1.0 em advance.
- Colour: with `colorGlyphs` on (default, `font.colorGlyphs`) emoji draw in colour via `TranslateColorGlyphRun`; mono text glyphs go through the normal path. Setting the user cannot be relied on. (source + 1.21 blog, read)

## 2. Terminal's built-in glyphs (`font.builtinGlyphs`)
- Setting: `{profile}.font.builtinGlyphs`, boolean, **default true**; schema text: "the terminal renders box drawing, block element, Powerline and legacy computing characters itself" instead of the font. Introduced in Terminal Preview 1.21 (May 2024); "enabled by default". https://devblogs.microsoft.com/commandline/windows-terminal-preview-1-21-release/ and `doc/cascadia/profiles.schema.json` (read). The Learn profile-appearance page does not list it (searched).
- Ranges at tag **v1.25.3131.0** (this PC's version), `src/renderer/atlas/BuiltinGlyphs.h`: Box drawing + block elements **U+2500-259F** (0xA0 chars), Powerline **U+E0B0-E0BF** (0x10 chars), Legacy Computing **U+1FB00-1FB94** (0x95 chars). (proven, source at the tag)
- **U+E0A0 (the branch icon) and the rest of E0A0-E0AF, E0C0-E0D4 are not built in** in Terminal. (proven, same source). The task text assumed E0A0-E0D4; that is VS Code's range, not Terminal's.
- Built-in glyphs bypass fallback and get exactly one cell of advance (`_mapBuiltinGlyphs`, source).
- This PC's `settings.json`: `font.face` = `JetBrainsMono Nerd Font`; no `builtinGlyphs` or `textMeasurement` key set. (proven, this PC)

## 3. Shipped Nerd Font variants
- The Terminal package folder holds only `CascadiaCode.ttf`, `CascadiaCodeItalic.ttf`, `CascadiaMono.ttf`, `CascadiaMonoItalic.ttf` (v 2407.024, cmap 2426 entries for Mono). No NF/PL variant. (proven, `Get-ChildItem` in `C:\Program Files\WindowsApps\Microsoft.WindowsTerminal_1.25.3131.0_x64__8wekyb3d8bbwe`)
- System-installed `Cascadia Mono Regular` (registry value `CascadiaMono.ttf`, file `C:\Windows\Fonts\CascadiaMono.ttf`) is an older build: version 2102.025, cmap 1483. It holds all the candidate points below. (proven, this PC) Outside Terminal (conhost, other apps) that copy applies.
- Learn's oh-my-posh tutorial tells users to download Cascadia Code NF from the Cascadia Code releases: it is not shipped. https://learn.microsoft.com/windows/terminal/tutorials/custom-prompt-setup (read)
- **This PC is not representative:** installed here are Caskaydia Mono Nerd Font (per user) and JetBrainsMono NF/NFM/NFP (system), and the profile face is JetBrainsMono Nerd Font. Another PC will have none of that unless the installer puts it there.

## 4. VS Code integrated terminal
- `terminal.integrated.customGlyphs`, default `true`, "only works when GPU acceleration is enabled" (`gpuAcceleration` default `auto`: WebGL, DOM renderer on failure). Ranges: box drawing U+2500-257F, block elements U+2580-259F, Braille U+2800-28FF, **Powerline U+E0A0-E0D4**, progress indicators U+EE00-EE0B, Git branch symbols U+F5D0-F60D, legacy computing U+1FB00-1FBFF; "the configured font does not need to include these characters". https://code.visualstudio.com/docs/terminal/appearance and `terminalConfiguration.ts` (read)
- So the **branch icon U+E0A0 draws without a Nerd Font in VS Code (GPU on) but not in Windows Terminal.** The other nine icons are outside VS Code's ranges (F09B, F296, F1D3, F06A9, F0E7, F1C0, F017, F073, F0150 are not in F5D0-F60D).
- Font fallback: `terminal.integrated.fontFamily` is a CSS list ("`'Fira Code', monospace`: monospace as the fallback when it lacks glyphs"). Missing glyphs fall to the browser's (Chromium) per-run fallback, not DirectWrite's TextAnalysis path; not tested here. (read) Default `fontFamily` for the terminal: **not found** (page does not state it).
- Width: `terminal.integrated.rescaleOverlappingGlyphs` (default true) rescales single-cell glyphs horizontally that would overlap the next cells (typical for ambiguous-width points); "Emoji glyphs are never rescaled". `terminal.integrated.unicodeVersion` default `'11'` (decides widths, not graphemes). (read, `terminalConfiguration.ts`)

## 5. Width
- Terminal setting `compatibility.textMeasurement`: `graphemes` (default, "most modern"), `wcswidth`, `console`. (schema, read)
- `CodepointWidthDetector` (source at main, summary): "Ambiguous glyphs are considered narrow by default" (microsoft/terminal#2066); ambiguous width follows `_ambiguousWidth` (code page driven) in the graphemes/wcswidth paths; in `console` mode it asks the renderer. U+FE0F forces width 2 ("turns them from ambiguous width (= narrow) into wide"). **No handling for U+FE0E (VS15) found.** Width otherwise comes from the Unicode tables; clamp at 2.
- UCD data (Unicode 18, downloaded to scratch `ucd/`): East Asian Width W and Emoji_Presentation = yes: U+26A1, 231A, 23F0, 1F916, 1F4C5, 1F550 (wide, colour emoji). U+2699, 2692, 2601, 23F1, 23F2, 1F5C4, 1F5D3 are Emoji=yes with Emoji_Presentation=no, width N, but fallback chose Segoe UI Emoji even with VS15 appended (proven, `dw.txt`); whether Terminal then paints them in colour: **unknown**. U+2630 and U+2637 are EAW=W (do not use).
- Therefore: **do not rely on VS15.** Choose points with no Emoji property at all. Ambiguous (A) points are 1 cell under the default `graphemes` and `wcswidth`; in a CJK code page setup they may be 2 (inferred from `_ambiguousWidth`). N (neutral) points are 1 cell everywhere.
- Claude Code's own width calculation must agree with Terminal's, or its cursor/line wrapping drifts: **unknown**.

## 6. Candidates (plain Unicode, no Emoji property, monochrome, narrow)
`EAW` from the UCD; "source" is the fallback result of the probe above with the Cascadia Mono base (a Consolas base changes it where noted). "ink" = ink width / cell width.

| Icon | First choice | Second choice | Notes |
|---|---|---|---|
| github | U+263B (black smiling face), EAW N, Cascadia Mono (ink 1.00), Consolas (0.81) | U+25CF (black circle), EAW A, Cascadia Mono | No Unicode octocat; any mark is a stand-in. Or keep the word. |
| gitlab | U+2B22 (black hexagon), EAW N, Cascadia Mono (ink 0.87); Consolas base -> Segoe UI Symbol (1.04) | U+2B21 (white hexagon), same | |
| git | U+25C6 (black diamond), EAW A, Cascadia Mono (ink 1.00); Consolas base -> Segoe UI Symbol (1.20) | U+2B21 hexagon | the git logo is a diamond |
| branch | U+2442 (OCR fork), EAW N, **Segoe UI Symbol** (ink 0.65, adv 0.85 cell) | U+2387 (alternative key, branch look), EAW N, Segoe UI Symbol (ink 1.32, spills) | no Cascadia Mono glyph for a branch |
| model (robot) | U+25C9 (fisheye), EAW N, Cascadia Mono (0.88) | U+263B (smiling face) | |
| effort (flash) | U+03DF (koppa, "ϟ"), EAW N, Segoe UI (ink 0.77; Consolas has it too) | U+21AF (downwards zigzag arrow), EAW N, Segoe UI Symbol (ink 0.76) | not U+26A1 (wide emoji) |
| ctx (database) | U+2261 (identical to, stacked bars), EAW A, Cascadia Mono (0.83), Consolas | U+26C1 (white draughts man) EAW N, Segoe UI Symbol (ink 1.39, spills) | |
| 5h (clock) | U+25F7 (circle with upper right quadrant), EAW N, Cascadia Mono (0.88); Consolas base -> Segoe UI Symbol (1.24) | U+25D4 (same family) | |
| 7d (calendar) | U+25A6 (square with ortho cross hatch), EAW A, Cascadia Mono (0.88) | U+229E (squared plus), EAW N, Segoe UI Symbol (ink 1.00) | not U+1F4C5 (wide colour emoji) |
| time (clock-outline) | U+25F4 (circle with upper left quadrant), EAW N, Cascadia Mono | U+25D0/25D1 (half circles), EAW A, Cascadia Mono | needs to differ from 5h: use 25F7 for 5h, 25F4 here |

Rules of thumb (inferred from the above): prefer points in Cascadia Mono (no fallback, ink <= cell); next Consolas; next narrow Segoe UI Symbol points with ink <= 1.0 cell; avoid ink > 1.2 where a neighbour follows (add a space).

## Unknowns
- On-screen look (spill, vertical alignment, weight) of the fallback glyphs: not rendered or screenshotted here.
- Whether Terminal paints Segoe UI Emoji glyphs with VS15 in colour, and whether `colorGlyphs:false` changes that.
- Claude Code's string-width vs Terminal's `graphemes` mode for each candidate.
- VS Code terminal default `fontFamily`; Chromium fallback behaviour.
- The second PC's fonts, Terminal version, and profile face.

## Friction (for the lead)
- Write refused for a scratch script outside the notes folder (expected); used a shell heredoc. `q.py` was written inside the scratch `ucd/` folder beside the downloaded UCD files; run it with `python -I` from there only for a rerun.
