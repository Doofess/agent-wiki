# Which fonts draw the cards' Symbol icons on macOS and Ubuntu (2026-12-23)

On 2026-12-23 a throwaway workflow on `Doofess/better-tui`'s branch `probe-fonts` (head 4f22a0a, never for `main`) asked the fonts of GitHub's `macos-latest` and `ubuntu-latest` runners for 46 code points: the three sets of the cards' prototype, the status bar's Symbol icons as shipped at `Doofess/better-tui@f153ee1`, and four candidates for Write. The run: https://github.com/Doofess/better-tui/actions/runs/51353248877, both jobs with 0 failures. It is a font lookup, not a picture: no terminal drew anything. It was asked for by the lead `better-tui-lead-eefa` after the owner picked the cards' symbols from pictures taken on Windows ([the session's page](2026-12-23-first-lead-session.md)).

## What it found

macOS 26.7.3 (runner image macos26 20261215), Core Text's fallback from SF Mono (Terminal.app's own file, and the system's monospaced font), Menlo and Monaco:
- Every code point but one has a font, and none comes from a colour font. `⭳` (U+2B73) has none: Core Text answers with the last-resort font.
- Menlo draws `❯ ✎ ↧ ⌸ ⌕ ★ ⊕ ☼ ↨ ◙`; SF Mono draws `⌘ ? ▲ ↓` itself; `⏚ ⬢ ⑂` come from Apple Symbols and `⛊ ⬟ ⚷` from STIX Two Math.
- Ink against the cell: `⬟` 1.39 to 1.43 cells, the one symbol wider than its cell; `⛊` 0.95 to 0.98; `⏚` 0.96 to 0.99; `⬢` 0.88 to 0.90; `↧` and `↨` 0.52 to 0.54.
- Under the system's monospaced font `⏚` came from `.CJKSymbolsFallbackSC`, with an advance of 1.54 cells.

Ubuntu 26.04.1 (runner image ubuntu26 20261214), with the font packages apt plans for `ubuntu-desktop-minimal` installed and the runner's own fonts hidden; fontconfig's `monospace` list (DejaVu Sans Mono first), and the desktop's terminal font, Ubuntu Sans Mono:
- Every code point has a font, and none comes from a colour font.
- DejaVu Sans Mono holds 39 of the 46. Not in it: `⬢ ⬟ ⚷`, which DejaVu Sans draws; `⛊ ⑂ ⭳`, which only Noto Sans Symbols2 holds (`fonts-noto-core`, a Recommends of the desktop); and `⏚`, which only the Noto CJK fonts hold (`fonts-noto-cjk`, a Recommends).
- Ubuntu Sans Mono holds five of the 46 (`?`, `±`, `¶`, `∞`, `◊`); the rest fall back, mostly to DejaVu Sans and Noto Sans Math.
- No width was measured on Ubuntu.

At `Doofess/better-tui@f153ee1` the status bar already draws `Repo →` and `Branch →` on Linux in place of `⚷` and `⑂`, as DejaVu Sans Mono lacks `⚷` (`repoSymbolIn` in `plugin/hooks/register.tsx`).

A dry run of the Ubuntu job in a chroot on the owner's PC, before the push, gave the same answers for the first 42 points.

## The output

The two jobs' output as the run printed it, kept here because a run's log expires.

## macOS

macOS Version 26.7.3 (Build 25G342), runner image macos26 20261215.0569.1, languages en-US

### Fonts added to this machine

- /Library/Fonts: Arial Unicode.ttf
- /Users/runner/Library/Fonts: none

### Base fonts

- `SFMono-Regular` by name: got `Helvetica`, /System/Library/Fonts/Helvetica.ttc
- /System/Applications/Utilities/Terminal.app/Contents/Resources/Fonts holds: SFMono-Terminal.ttf, SF-Mono-Bold.otf, SF-Mono-Light.otf, SF-Mono-Regular.otf, SF-Mono-Heavy.otf, SF-Mono-BoldItalic.otf, SF-Mono-MediumItalic.otf, SF-Mono-RegularItalic.otf, SF-Mono-Semibold.otf, SF-Mono-SemiboldItalic.otf, SFMonoItalic-Terminal.ttf, SF-Mono-Medium.otf, SF-Mono-LightItalic.otf, SF-Mono-HeavyItalic.otf
- `Menlo-Regular` by name: got `Menlo-Regular`, /System/Library/Fonts/Menlo.ttc
- `Monaco` by name: got `Monaco`, /System/Library/Fonts/Monaco.ttf

### Base font: SF Mono, Terminal.app's own file

`SFMono-Regular`, version Version 15.0d5e1, /System/Applications/Utilities/Terminal.app/Contents/Resources/Fonts/SF-Mono-Regular.otf, at 12 pt; cell (the advance of 0) 7.418 pt.

| Code point | Symbol | Used by | Font (CTFontCreateForString) | Colour font | Advance / cell | Ink / cell | Font (CTLine) |
|---|---|---|---|---|---|---|---|
| U+276F | ❯ | A shell | `Menlo-Regular` | no | 0.97 | 0.64 | `Menlo-Regular` |
| U+2318 | ⌘ | A command | `SFMono-Regular` | no | 1.00 | 0.97 | `SFMono-Regular` |
| U+270E | ✎ | A edit | `Menlo-Regular` | no | 0.97 | 0.83 | `Menlo-Regular` |
| U+21A7 | ↧ | A write | `Menlo-Regular` | no | 0.97 | 0.52 | `Menlo-Regular` |
| U+2338 | ⌸ | A read | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+2315 | ⌕ | A search | `Menlo-Regular` | no | 0.97 | 0.69 | `Menlo-Regular` |
| U+2605 | ★ | A skill | `Menlo-Regular` | no | 0.97 | 0.88 | `Menlo-Regular` |
| U+003F | ? | A question | `SFMono-Regular` | no | 1.00 | 0.66 | `SFMono-Regular` |
| U+2295 | ⊕ | A web | `Menlo-Regular` | no | 0.97 | 0.85 | `Menlo-Regular` |
| U+23DA | ⏚ | A mcp | `AppleSymbols` | no | 1.16 | 0.96 | `AppleSymbols` |
| U+263C | ☼ | A other, C skill, C other | `Menlo-Regular` | no | 0.97 | 0.92 | `Menlo-Regular` |
| U+263B | ☻ | A prompt, C prompt, C question | `Menlo-Regular` | no | 0.97 | 0.92 | `Menlo-Regular` |
| U+2687 | ⚇ | A agent | `Menlo-Regular` | no | 0.97 | 0.90 | `Menlo-Regular` |
| U+26CA | ⛊ | A shield | `STIXTwoMath-Regular` | no | 1.20 | 0.95 | `STIXTwoMath-Regular` |
| U+25BA | ► | B shell, C shell, C command | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25B7 | ▷ | B command | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25E7 | ◧ | B edit | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25A0 | ■ | B write | `SFMono-Regular` | no | 1.00 | 0.95 | `SFMono-Regular` |
| U+25A1 | □ | B read | `SFMono-Regular` | no | 1.00 | 0.95 | `SFMono-Regular` |
| U+25CB | ○ | B search | `SFMono-Regular` | no | 1.00 | 1.00 | `SFMono-Regular` |
| U+25CD | ◍ | B web | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25C6 | ◆ | B skill | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25C8 | ◈ | B mcp | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25C7 | ◇ | B other | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25B2 | ▲ | B prompt | `SFMono-Regular` | no | 1.00 | 0.96 | `SFMono-Regular` |
| U+25B3 | △ | B question | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+2B22 | ⬢ | B agent | `AppleSymbols` | no | 1.08 | 0.88 | `AppleSymbols` |
| U+2B1F | ⬟ | B shield | `STIXTwoMath-Regular` | no | 1.51 | 1.39 | `STIXTwoMath-Regular` |
| U+00B1 | ± | C edit, C write | `SFMono-Regular` | no | 1.00 | 0.79 | `SFMono-Regular` |
| U+00B6 | ¶ | C read, C search | `SFMono-Regular` | no | 1.00 | 0.77 | `SFMono-Regular` |
| U+221E | ∞ | C web, C mcp | `SFMono-Regular` | no | 1.00 | 0.88 | `SFMono-Regular` |
| U+25CA | ◊ | C agent | `SFMono-Regular` | no | 1.00 | 0.71 | `SFMono-Regular` |
| U+2302 | ⌂ | C shield | `Menlo-Regular` | no | 0.97 | 0.74 | `Menlo-Regular` |
| U+273B | ✻ | bar model, every set's model | `Menlo-Regular` | no | 0.97 | 0.89 | `Menlo-Regular` |
| U+21AF | ↯ | bar effort, every set's effort | `Menlo-Regular` | no | 0.97 | 0.79 | `Menlo-Regular` |
| U+26B7 | ⚷ | bar repo | `STIXTwoMath-Regular` | no | 0.85 | 0.63 | `STIXTwoMath-Regular` |
| U+2442 | ⑂ | bar branch | `AppleSymbols` | no | 0.95 | 0.65 | `AppleSymbols` |
| U+2261 | ≡ | bar ctx | `Menlo-Regular` | no | 0.97 | 0.83 | `Menlo-Regular` |
| U+25F7 | ◷ | bar 5h | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25A6 | ▦ | bar 7d | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25F4 | ◴ | bar time | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+2192 | → | bar word-label arrow | `SFMono-Regular` | no | 1.00 | 0.89 | `SFMono-Regular` |
| U+21A8 | ↨ | write candidate | `Menlo-Regular` | no | 0.97 | 0.52 | `Menlo-Regular` |
| U+2193 | ↓ | write candidate | `SFMono-Regular` | no | 1.00 | 0.95 | `SFMono-Regular` |
| U+25D9 | ◙ | write candidate | `Menlo-Regular` | no | 0.97 | 1.01 | `Menlo-Regular` |
| U+2B73 | ⭳ | write candidate | none (`LastResort`) | - | - | - | `LastResort` |

### Base font: SF Mono, the system's monospaced font

`.AppleSystemUIFontMonospaced-Regular`, version 21.0d1e1, no file, at 12 pt; cell (the advance of 0) 7.418 pt.

| Code point | Symbol | Used by | Font (CTFontCreateForString) | Colour font | Advance / cell | Ink / cell | Font (CTLine) |
|---|---|---|---|---|---|---|---|
| U+276F | ❯ | A shell | `Menlo-Regular` | no | 0.97 | 0.64 | `Menlo-Regular` |
| U+2318 | ⌘ | A command | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.97 | `.AppleSystemUIFontMonospaced-Regular` |
| U+270E | ✎ | A edit | `Menlo-Regular` | no | 0.97 | 0.83 | `Menlo-Regular` |
| U+21A7 | ↧ | A write | `Menlo-Regular` | no | 0.97 | 0.52 | `Menlo-Regular` |
| U+2338 | ⌸ | A read | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+2315 | ⌕ | A search | `Menlo-Regular` | no | 0.97 | 0.69 | `Menlo-Regular` |
| U+2605 | ★ | A skill | `Menlo-Regular` | no | 0.97 | 0.88 | `Menlo-Regular` |
| U+003F | ? | A question | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.67 | `.AppleSystemUIFontMonospaced-Regular` |
| U+2295 | ⊕ | A web | `Menlo-Regular` | no | 0.97 | 0.85 | `Menlo-Regular` |
| U+23DA | ⏚ | A mcp | `.CJKSymbolsFallbackSC-Regular` | no | 1.54 | 0.99 | `.CJKSymbolsFallbackSC-Regular` |
| U+263C | ☼ | A other, C skill, C other | `Menlo-Regular` | no | 0.97 | 0.92 | `Menlo-Regular` |
| U+263B | ☻ | A prompt, C prompt, C question | `Menlo-Regular` | no | 0.97 | 0.92 | `Menlo-Regular` |
| U+2687 | ⚇ | A agent | `Menlo-Regular` | no | 0.97 | 0.90 | `Menlo-Regular` |
| U+26CA | ⛊ | A shield | `STIXTwoMath-Regular` | no | 1.20 | 0.95 | `STIXTwoMath-Regular` |
| U+25BA | ► | B shell, C shell, C command | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25B7 | ▷ | B command | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25E7 | ◧ | B edit | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25A0 | ■ | B write | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.95 | `.AppleSystemUIFontMonospaced-Regular` |
| U+25A1 | □ | B read | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.95 | `.AppleSystemUIFontMonospaced-Regular` |
| U+25CB | ○ | B search | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 1.00 | `.AppleSystemUIFontMonospaced-Regular` |
| U+25CD | ◍ | B web | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25C6 | ◆ | B skill | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25C8 | ◈ | B mcp | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25C7 | ◇ | B other | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25B2 | ▲ | B prompt | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.95 | `.AppleSystemUIFontMonospaced-Regular` |
| U+25B3 | △ | B question | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+2B22 | ⬢ | B agent | `AppleSymbols` | no | 1.08 | 0.88 | `AppleSymbols` |
| U+2B1F | ⬟ | B shield | `STIXTwoMath-Regular` | no | 1.51 | 1.39 | `STIXTwoMath-Regular` |
| U+00B1 | ± | C edit, C write | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.79 | `.AppleSystemUIFontMonospaced-Regular` |
| U+00B6 | ¶ | C read, C search | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.77 | `.AppleSystemUIFontMonospaced-Regular` |
| U+221E | ∞ | C web, C mcp | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.88 | `.AppleSystemUIFontMonospaced-Regular` |
| U+25CA | ◊ | C agent | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.71 | `.AppleSystemUIFontMonospaced-Regular` |
| U+2302 | ⌂ | C shield | `Menlo-Regular` | no | 0.97 | 0.74 | `Menlo-Regular` |
| U+273B | ✻ | bar model, every set's model | `Menlo-Regular` | no | 0.97 | 0.89 | `Menlo-Regular` |
| U+21AF | ↯ | bar effort, every set's effort | `Menlo-Regular` | no | 0.97 | 0.79 | `Menlo-Regular` |
| U+26B7 | ⚷ | bar repo | `STIXTwoMath-Regular` | no | 0.85 | 0.63 | `STIXTwoMath-Regular` |
| U+2442 | ⑂ | bar branch | `AppleSymbols` | no | 0.95 | 0.65 | `AppleSymbols` |
| U+2261 | ≡ | bar ctx | `Menlo-Regular` | no | 0.97 | 0.83 | `Menlo-Regular` |
| U+25F7 | ◷ | bar 5h | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25A6 | ▦ | bar 7d | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+25F4 | ◴ | bar time | `Menlo-Regular` | no | 0.97 | 0.96 | `Menlo-Regular` |
| U+2192 | → | bar word-label arrow | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.89 | `.AppleSystemUIFontMonospaced-Regular` |
| U+21A8 | ↨ | write candidate | `Menlo-Regular` | no | 0.97 | 0.52 | `Menlo-Regular` |
| U+2193 | ↓ | write candidate | `.AppleSystemUIFontMonospaced-Regular` | no | 1.00 | 0.95 | `.AppleSystemUIFontMonospaced-Regular` |
| U+25D9 | ◙ | write candidate | `Menlo-Regular` | no | 0.97 | 1.01 | `Menlo-Regular` |
| U+2B73 | ⭳ | write candidate | none (`LastResort`) | - | - | - | `LastResort` |

### Base font: Menlo

`Menlo-Regular`, version 17.0d1e1, /System/Library/Fonts/Menlo.ttc, at 12 pt; cell (the advance of 0) 7.225 pt.

| Code point | Symbol | Used by | Font (CTFontCreateForString) | Colour font | Advance / cell | Ink / cell | Font (CTLine) |
|---|---|---|---|---|---|---|---|
| U+276F | ❯ | A shell | `Menlo-Regular` | no | 1.00 | 0.66 | `Menlo-Regular` |
| U+2318 | ⌘ | A command | `Menlo-Regular` | no | 1.00 | 0.88 | `Menlo-Regular` |
| U+270E | ✎ | A edit | `Menlo-Regular` | no | 1.00 | 0.86 | `Menlo-Regular` |
| U+21A7 | ↧ | A write | `Menlo-Regular` | no | 1.00 | 0.54 | `Menlo-Regular` |
| U+2338 | ⌸ | A read | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+2315 | ⌕ | A search | `Menlo-Regular` | no | 1.00 | 0.71 | `Menlo-Regular` |
| U+2605 | ★ | A skill | `Menlo-Regular` | no | 1.00 | 0.91 | `Menlo-Regular` |
| U+003F | ? | A question | `Menlo-Regular` | no | 1.00 | 0.65 | `Menlo-Regular` |
| U+2295 | ⊕ | A web | `Menlo-Regular` | no | 1.00 | 0.87 | `Menlo-Regular` |
| U+23DA | ⏚ | A mcp | `AppleSymbols` | no | 1.19 | 0.98 | `AppleSymbols` |
| U+263C | ☼ | A other, C skill, C other | `Menlo-Regular` | no | 1.00 | 0.95 | `Menlo-Regular` |
| U+263B | ☻ | A prompt, C prompt, C question | `Menlo-Regular` | no | 1.00 | 0.95 | `Menlo-Regular` |
| U+2687 | ⚇ | A agent | `Menlo-Regular` | no | 1.00 | 0.92 | `Menlo-Regular` |
| U+26CA | ⛊ | A shield | `STIXTwoMath-Regular` | no | 1.23 | 0.98 | `STIXTwoMath-Regular` |
| U+25BA | ► | B shell, C shell, C command | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25B7 | ▷ | B command | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25E7 | ◧ | B edit | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25A0 | ■ | B write | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25A1 | □ | B read | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25CB | ○ | B search | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25CD | ◍ | B web | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25C6 | ◆ | B skill | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25C8 | ◈ | B mcp | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25C7 | ◇ | B other | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25B2 | ▲ | B prompt | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25B3 | △ | B question | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+2B22 | ⬢ | B agent | `AppleSymbols` | no | 1.11 | 0.90 | `AppleSymbols` |
| U+2B1F | ⬟ | B shield | `STIXTwoMath-Regular` | no | 1.55 | 1.43 | `STIXTwoMath-Regular` |
| U+00B1 | ± | C edit, C write | `Menlo-Regular` | no | 1.00 | 0.86 | `Menlo-Regular` |
| U+00B6 | ¶ | C read, C search | `Menlo-Regular` | no | 1.00 | 0.75 | `Menlo-Regular` |
| U+221E | ∞ | C web, C mcp | `Menlo-Regular` | no | 1.00 | 0.93 | `Menlo-Regular` |
| U+25CA | ◊ | C agent | `Menlo-Regular` | no | 1.00 | 0.81 | `Menlo-Regular` |
| U+2302 | ⌂ | C shield | `Menlo-Regular` | no | 1.00 | 0.76 | `Menlo-Regular` |
| U+273B | ✻ | bar model, every set's model | `Menlo-Regular` | no | 1.00 | 0.92 | `Menlo-Regular` |
| U+21AF | ↯ | bar effort, every set's effort | `Menlo-Regular` | no | 1.00 | 0.82 | `Menlo-Regular` |
| U+26B7 | ⚷ | bar repo | `STIXTwoMath-Regular` | no | 0.87 | 0.65 | `STIXTwoMath-Regular` |
| U+2442 | ⑂ | bar branch | `AppleSymbols` | no | 0.98 | 0.66 | `AppleSymbols` |
| U+2261 | ≡ | bar ctx | `Menlo-Regular` | no | 1.00 | 0.86 | `Menlo-Regular` |
| U+25F7 | ◷ | bar 5h | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25A6 | ▦ | bar 7d | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25F4 | ◴ | bar time | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+2192 | → | bar word-label arrow | `Menlo-Regular` | no | 1.00 | 0.89 | `Menlo-Regular` |
| U+21A8 | ↨ | write candidate | `Menlo-Regular` | no | 1.00 | 0.54 | `Menlo-Regular` |
| U+2193 | ↓ | write candidate | `Menlo-Regular` | no | 1.00 | 0.54 | `Menlo-Regular` |
| U+25D9 | ◙ | write candidate | `Menlo-Regular` | no | 1.00 | 1.03 | `Menlo-Regular` |
| U+2B73 | ⭳ | write candidate | none (`LastResort`) | - | - | - | `LastResort` |

### Base font: Monaco

`Monaco`, version 17.0d1e5, /System/Library/Fonts/Monaco.ttf, at 12 pt; cell (the advance of 0) 7.201 pt.

| Code point | Symbol | Used by | Font (CTFontCreateForString) | Colour font | Advance / cell | Ink / cell | Font (CTLine) |
|---|---|---|---|---|---|---|---|
| U+276F | ❯ | A shell | `Menlo-Regular` | no | 1.00 | 0.66 | `Menlo-Regular` |
| U+2318 | ⌘ | A command | `Menlo-Regular` | no | 1.00 | 0.89 | `Menlo-Regular` |
| U+270E | ✎ | A edit | `Menlo-Regular` | no | 1.00 | 0.86 | `Menlo-Regular` |
| U+21A7 | ↧ | A write | `Menlo-Regular` | no | 1.00 | 0.54 | `Menlo-Regular` |
| U+2338 | ⌸ | A read | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+2315 | ⌕ | A search | `Menlo-Regular` | no | 1.00 | 0.71 | `Menlo-Regular` |
| U+2605 | ★ | A skill | `Menlo-Regular` | no | 1.00 | 0.91 | `Menlo-Regular` |
| U+003F | ? | A question | `Monaco` | no | 1.00 | 0.69 | `Monaco` |
| U+2295 | ⊕ | A web | `Menlo-Regular` | no | 1.00 | 0.87 | `Menlo-Regular` |
| U+23DA | ⏚ | A mcp | `AppleSymbols` | no | 1.20 | 0.99 | `AppleSymbols` |
| U+263C | ☼ | A other, C skill, C other | `Menlo-Regular` | no | 1.00 | 0.95 | `Menlo-Regular` |
| U+263B | ☻ | A prompt, C prompt, C question | `Menlo-Regular` | no | 1.00 | 0.95 | `Menlo-Regular` |
| U+2687 | ⚇ | A agent | `Menlo-Regular` | no | 1.00 | 0.93 | `Menlo-Regular` |
| U+26CA | ⛊ | A shield | `STIXTwoMath-Regular` | no | 1.23 | 0.98 | `STIXTwoMath-Regular` |
| U+25BA | ► | B shell, C shell, C command | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25B7 | ▷ | B command | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25E7 | ◧ | B edit | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25A0 | ■ | B write | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25A1 | □ | B read | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25CB | ○ | B search | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25CD | ◍ | B web | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25C6 | ◆ | B skill | `Monaco` | no | 1.00 | 1.00 | `Monaco` |
| U+25C8 | ◈ | B mcp | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25C7 | ◇ | B other | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25B2 | ▲ | B prompt | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25B3 | △ | B question | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+2B22 | ⬢ | B agent | `AppleSymbols` | no | 1.11 | 0.90 | `AppleSymbols` |
| U+2B1F | ⬟ | B shield | `STIXTwoMath-Regular` | no | 1.55 | 1.43 | `STIXTwoMath-Regular` |
| U+00B1 | ± | C edit, C write | `Monaco` | no | 1.00 | 0.88 | `Monaco` |
| U+00B6 | ¶ | C read, C search | `Monaco` | no | 1.00 | 0.89 | `Monaco` |
| U+221E | ∞ | C web, C mcp | `Monaco` | no | 1.00 | 0.88 | `Monaco` |
| U+25CA | ◊ | C agent | `Monaco` | no | 1.00 | 0.88 | `Monaco` |
| U+2302 | ⌂ | C shield | `Menlo-Regular` | no | 1.00 | 0.76 | `Menlo-Regular` |
| U+273B | ✻ | bar model, every set's model | `Menlo-Regular` | no | 1.00 | 0.92 | `Menlo-Regular` |
| U+21AF | ↯ | bar effort, every set's effort | `Menlo-Regular` | no | 1.00 | 0.82 | `Menlo-Regular` |
| U+26B7 | ⚷ | bar repo | `STIXTwoMath-Regular` | no | 0.87 | 0.65 | `STIXTwoMath-Regular` |
| U+2442 | ⑂ | bar branch | `AppleSymbols` | no | 0.98 | 0.67 | `AppleSymbols` |
| U+2261 | ≡ | bar ctx | `Monaco` | no | 1.00 | 0.88 | `Monaco` |
| U+25F7 | ◷ | bar 5h | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25A6 | ▦ | bar 7d | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+25F4 | ◴ | bar time | `Menlo-Regular` | no | 1.00 | 0.99 | `Menlo-Regular` |
| U+2192 | → | bar word-label arrow | `Monaco` | no | 1.00 | 0.87 | `Monaco` |
| U+21A8 | ↨ | write candidate | `Menlo-Regular` | no | 1.00 | 0.54 | `Menlo-Regular` |
| U+2193 | ↓ | write candidate | `Monaco` | no | 1.00 | 0.70 | `Monaco` |
| U+25D9 | ◙ | write candidate | `Menlo-Regular` | no | 1.00 | 1.04 | `Menlo-Regular` |
| U+2B73 | ⭳ | write candidate | none (`LastResort`) | - | - | - | `LastResort` |

### Fonts the tables name

- `.AppleSystemUIFontMonospaced-Regular`: .AppleSystemUIFontMonospaced, version 21.0d1e1, no file
- `.CJKSymbolsFallbackSC-Regular`: .CJK Symbols Fallback SC, version 21.0d2e1, /System/Library/Fonts/CJKSymbolsFallback.ttc
- `AppleSymbols`: Apple Symbols, version 17.0d1e2, /System/Library/Fonts/Apple Symbols.ttf
- `Menlo-Regular`: Menlo, version 17.0d1e1, /System/Library/Fonts/Menlo.ttc
- `Monaco`: Monaco, version 17.0d1e5, /System/Library/Fonts/Monaco.ttf
- `SFMono-Regular`: SF Mono, version Version 15.0d5e1, /System/Applications/Utilities/Terminal.app/Contents/Resources/Fonts/SF-Mono-Regular.otf
- `STIXTwoMath-Regular`: STIX Two Math, version Version 2.13 b171, /System/Library/Fonts/Supplemental/STIXTwoMath.otf

Failures: 0

## Ubuntu

### System

Ubuntu 26.04.1 LTS

Runner image ubuntu26 20261214.36.1, LANG=C.UTF-8, LC_ALL=undefined

### Package lists


### Fonts `ubuntu-desktop-minimal` names itself

- Depends: fonts-dejavu-core
- Recommends: fonts-liberation
- Recommends: fonts-noto-cjk
- Recommends: fonts-noto-color-emoji
- Recommends: fonts-noto-core
- Recommends: fonts-ubuntu

### Fonts installed

apt's plan for `ubuntu-desktop-minimal` on an empty system holds 1358 packages, these of them for fonts:

- `fonts-dejavu-core` 2.37-8build1
- `fonts-dejavu-mono` 2.37-8build1
- `fonts-droid-fallback` 1:8.1.0r7-1~1.gbp36536bbuild1
- `fonts-liberation` 1:2.1.5-3build1
- `fonts-liberation-sans-narrow` 1:1.07.6-4build1
- `fonts-noto-cjk` 1:20240730+repack1-1build1
- `fonts-noto-color-emoji` 2.051-1build1
- `fonts-noto-core` 20201225-2build1
- `fonts-noto-mono` 20201225-2build1
- `fonts-ubuntu` 0.869+git20240321-0ubuntu2
- `fonts-urw-base35` 20200910-8build1
- `language-selector-common` 0.228build1
- `xfonts-base` 1:1.0.5+nmu1build1
- `xfonts-encodings` 1:1.0.5-0ubuntu3
- `xfonts-utils` 1:7.7+7build1

### The runner's own fonts

446 font files, 414 the desktop's, 32 the runner's own and hidden:

- `/usr/share/fonts/truetype/dejavu/DejaVuMathTeXGyre.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSans-ExtraLight.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-BoldOblique.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Oblique.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-Bold.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-BoldItalic.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-Italic.ttf`
- `/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Black.ttf`
- `/usr/share/fonts/truetype/lato/Lato-BlackItalic.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Bold.ttf`
- `/usr/share/fonts/truetype/lato/Lato-BoldItalic.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Hairline.ttf`
- `/usr/share/fonts/truetype/lato/Lato-HairlineItalic.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Heavy.ttf`
- `/usr/share/fonts/truetype/lato/Lato-HeavyItalic.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Italic.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Light.ttf`
- `/usr/share/fonts/truetype/lato/Lato-LightItalic.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Medium.ttf`
- `/usr/share/fonts/truetype/lato/Lato-MediumItalic.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Regular.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Semibold.ttf`
- `/usr/share/fonts/truetype/lato/Lato-SemiboldItalic.ttf`
- `/usr/share/fonts/truetype/lato/Lato-Thin.ttf`
- `/usr/share/fonts/truetype/lato/Lato-ThinItalic.ttf`

### fontconfig

fontconfig 2.17.1-3ubuntu1, rules in /etc/fonts/conf.d:

`10-hinting-slight.conf`, `10-scale-bitmap-fonts.conf`, `10-sub-pixel-rgb.conf`, `10-yes-antialias.conf`, `11-lcdfilter-default.conf`, `20-unhint-small-dejavu-lgc-sans-mono.conf`, `20-unhint-small-dejavu-lgc-sans.conf`, `20-unhint-small-dejavu-lgc-serif.conf`, `20-unhint-small-dejavu-sans-mono.conf`, `20-unhint-small-dejavu-sans.conf`, `20-unhint-small-dejavu-serif.conf`, `20-unhint-small-vera.conf`, `30-cjk-aliases.conf`, `30-metric-aliases.conf`, `40-nonlatin.conf`, `45-generic.conf`, `45-latin.conf`, `48-spacing.conf`, `49-sansserif.conf`, `50-user.conf`, `51-local.conf`, `56-language-selector-prefer.conf`, `57-dejavu-sans-mono.conf`, `57-dejavu-sans.conf`, `57-dejavu-serif.conf`, `58-dejavu-lgc-sans-mono.conf`, `58-dejavu-lgc-sans.conf`, `58-dejavu-lgc-serif.conf`, `60-generic.conf`, `60-latin.conf`, `61-urw-bookman.conf`, `61-urw-c059.conf`, `61-urw-d050000l.conf`, `61-urw-fallback-backwards.conf`, `61-urw-fallback-generics.conf`, `61-urw-gothic.conf`, `61-urw-nimbus-mono-ps.conf`, `61-urw-nimbus-roman.conf`, `61-urw-nimbus-sans.conf`, `61-urw-p052.conf`, `61-urw-standard-symbols-ps.conf`, `61-urw-z003.conf`, `64-language-selector-cjk-prefer.conf`, `65-droid-sans-fallback.conf`, `65-fonts-persian.conf`, `65-nonlatin.conf`, `69-language-selector-ja.conf`, `69-language-selector-zh-cn.conf`, `69-language-selector-zh-hk.conf`, `69-language-selector-zh-mo.conf`, `69-language-selector-zh-sg.conf`, `69-language-selector-zh-tw.conf`, `69-unifont.conf`, `70-fonts-noto-cjk.conf`, `70-no-bitmaps-except-emoji.conf`, `71-ubuntulegacy.conf`, `80-delicious.conf`, `90-synthetic.conf`, `99-language-selector-zh.conf`, `README`

### The desktop's terminal font

`ubuntu-settings_26.04.6_all.deb` sets: `monospace-font-name = "Ubuntu Sans Mono 11"`

### Families installed

231 families in 514 fonts.

### Base font: monospace

514 fonts in the sorted list, the first: DejaVu Sans Mono (`/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf`).

| Code point | Symbol | Used by | First family that holds it | Its place in the list | Colour font | Every installed family that holds it |
|---|---|---|---|---|---|---|
| U+276F | ❯ | A shell | DejaVu Sans Mono | 1 | no | D050000L, DejaVu Sans, DejaVu Sans Mono, Noto Sans Symbols2 |
| U+2318 | ⌘ | A command | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+270E | ✎ | A edit | DejaVu Sans Mono | 1 | no | D050000L, DejaVu Sans, DejaVu Sans Mono, Noto Sans Symbols2 |
| U+21A7 | ↧ | A write | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Math |
| U+2338 | ⌸ | A read | DejaVu Sans Mono | 1 | no | DejaVu Sans Mono, Noto Sans Math, Noto Sans Mono |
| U+2315 | ⌕ | A search | DejaVu Sans Mono | 1 | no | DejaVu Sans Mono, Noto Sans Symbols |
| U+2605 | ★ | A skill | DejaVu Sans Mono | 1 | no | D050000L, DejaVu Sans, DejaVu Sans Mono, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+003F | ? | A question | DejaVu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Looped Lao, Noto Looped Thai, Noto Mono, Noto Sans, Noto Sans Adlam, Noto Sans Adlam Unjoined, Noto Sans Balinese, Noto Sans Bengali, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Cham, Noto Sans Devanagari, Noto Sans Display, Noto Sans Gujarati, Noto Sans Gunjala Gondi, Noto Sans Gurmukhi, Noto Sans Kannada, Noto Sans Khmer, Noto Sans Malayalam, Noto Sans Masaram Gondi, Noto Sans Math, Noto Sans Mongolian, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Myanmar, Noto Sans Oriya, Noto Sans Sinhala, Noto Sans Tamil, Noto Sans Telugu, Noto Serif, Noto Serif Bengali, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, Noto Serif Devanagari, Noto Serif Display, Noto Serif Gujarati, Noto Serif Gurmukhi, Noto Serif Kannada, Noto Serif Khmer, Noto Serif Khojki, Noto Serif Malayalam, Noto Serif Myanmar, Noto Serif Sinhala, Noto Serif Tamil, Noto Serif Tamil Slanted, Noto Serif Telugu, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+2295 | ⊕ | A web | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Z003 |
| U+23DA | ⏚ | A mcp | Noto Sans Mono CJK JP | 20 | no | Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+263C | ☼ | A other, C skill, C other | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Symbols2, P052, URW Bookman, URW Gothic, Z003 |
| U+263B | ☻ | A prompt, C prompt, C question | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Symbols, P052, URW Bookman, URW Gothic, Z003 |
| U+2687 | ⚇ | A agent | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, Noto Sans Symbols2 |
| U+26CA | ⛊ | A shield | Noto Sans Symbols2 | 57 | no | Noto Sans Symbols2 |
| U+25BA | ► | B shell, C shell, C command | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Mono, Noto Sans Symbols2, P052, URW Bookman, URW Gothic, Z003 |
| U+25B7 | ▷ | B command | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+25E7 | ◧ | B edit | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+25A0 | ■ | B write | DejaVu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25A1 | □ | B read | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25CB | ○ | B search | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25CD | ◍ | B web | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+25C6 | ◆ | B skill | DejaVu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25C8 | ◈ | B mcp | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+25C7 | ◇ | B other | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25B2 | ▲ | B prompt | DejaVu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25B3 | △ | B question | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+2B22 | ⬢ | B agent | DejaVu Sans | 34 | no | DejaVu Sans, Noto Sans Symbols2 |
| U+2B1F | ⬟ | B shield | DejaVu Sans | 34 | no | DejaVu Sans, Noto Sans Symbols2 |
| U+00B1 | ± | C edit, C write | DejaVu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Mono, Noto Sans, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Display, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, Noto Serif Display, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+00B6 | ¶ | C read, C search | DejaVu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Mono, Noto Sans, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Display, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, Noto Serif Display, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+221E | ∞ | C web, C mcp | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Mono, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+25CA | ◊ | C agent | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Mono, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+2302 | ⌂ | C shield | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Symbols, P052, URW Bookman, URW Gothic, Z003 |
| U+273B | ✻ | bar model, every set's model | DejaVu Sans Mono | 1 | no | D050000L, DejaVu Sans, DejaVu Sans Mono, Noto Sans Symbols2 |
| U+21AF | ↯ | bar effort, every set's effort | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Symbols2 |
| U+26B7 | ⚷ | bar repo | DejaVu Sans | 34 | no | DejaVu Sans, Noto Sans Symbols |
| U+2442 | ⑂ | bar branch | Noto Sans Symbols2 | 57 | no | Noto Sans Symbols2 |
| U+2261 | ≡ | bar ctx | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Z003 |
| U+25F7 | ◷ | bar 5h | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+25A6 | ▦ | bar 7d | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+25F4 | ◴ | bar time | DejaVu Sans Mono | 1 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+2192 | → | bar word-label arrow | DejaVu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Z003 |
| U+21A8 | ↨ | write candidate | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Math, P052, URW Bookman, URW Gothic, Z003 |
| U+2193 | ↓ | write candidate | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Z003 |
| U+25D9 | ◙ | write candidate | DejaVu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Mono, Noto Sans Symbols2, P052, URW Bookman, URW Gothic, Z003 |
| U+2B73 | ⭳ | write candidate | Noto Sans Symbols2 | 57 | no | Noto Sans Symbols2 |

### Base font: Ubuntu Sans Mono

514 fonts in the sorted list, the first: Ubuntu Sans Mono (`/usr/share/fonts/truetype/ubuntu/UbuntuSansMono[wght].ttf`).

| Code point | Symbol | Used by | First family that holds it | Its place in the list | Colour font | Every installed family that holds it |
|---|---|---|---|---|---|---|
| U+276F | ❯ | A shell | DejaVu Sans | 173 | no | D050000L, DejaVu Sans, DejaVu Sans Mono, Noto Sans Symbols2 |
| U+2318 | ⌘ | A command | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+270E | ✎ | A edit | DejaVu Sans | 173 | no | D050000L, DejaVu Sans, DejaVu Sans Mono, Noto Sans Symbols2 |
| U+21A7 | ↧ | A write | Noto Sans Math | 172 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Math |
| U+2338 | ⌸ | A read | Noto Sans Math | 172 | no | DejaVu Sans Mono, Noto Sans Math, Noto Sans Mono |
| U+2315 | ⌕ | A search | DejaVu Sans Mono | 223 | no | DejaVu Sans Mono, Noto Sans Symbols |
| U+2605 | ★ | A skill | DejaVu Sans | 173 | no | D050000L, DejaVu Sans, DejaVu Sans Mono, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+003F | ? | A question | Ubuntu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Looped Lao, Noto Looped Thai, Noto Mono, Noto Sans, Noto Sans Adlam, Noto Sans Adlam Unjoined, Noto Sans Balinese, Noto Sans Bengali, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Cham, Noto Sans Devanagari, Noto Sans Display, Noto Sans Gujarati, Noto Sans Gunjala Gondi, Noto Sans Gurmukhi, Noto Sans Kannada, Noto Sans Khmer, Noto Sans Malayalam, Noto Sans Masaram Gondi, Noto Sans Math, Noto Sans Mongolian, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Myanmar, Noto Sans Oriya, Noto Sans Sinhala, Noto Sans Tamil, Noto Sans Telugu, Noto Serif, Noto Serif Bengali, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, Noto Serif Devanagari, Noto Serif Display, Noto Serif Gujarati, Noto Serif Gurmukhi, Noto Serif Kannada, Noto Serif Khmer, Noto Serif Khojki, Noto Serif Malayalam, Noto Serif Myanmar, Noto Serif Sinhala, Noto Serif Tamil, Noto Serif Tamil Slanted, Noto Serif Telugu, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+2295 | ⊕ | A web | Noto Sans Math | 172 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Z003 |
| U+23DA | ⏚ | A mcp | Noto Sans CJK JP | 211 | no | Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+263C | ☼ | A other, C skill, C other | DejaVu Sans | 173 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Symbols2, P052, URW Bookman, URW Gothic, Z003 |
| U+263B | ☻ | A prompt, C prompt, C question | DejaVu Sans | 173 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Symbols, P052, URW Bookman, URW Gothic, Z003 |
| U+2687 | ⚇ | A agent | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, Noto Sans Symbols2 |
| U+26CA | ⛊ | A shield | Noto Sans Symbols2 | 240 | no | Noto Sans Symbols2 |
| U+25BA | ► | B shell, C shell, C command | DejaVu Sans | 173 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Mono, Noto Sans Symbols2, P052, URW Bookman, URW Gothic, Z003 |
| U+25B7 | ▷ | B command | Noto Sans Math | 172 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+25E7 | ◧ | B edit | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+25A0 | ■ | B write | DejaVu Sans | 173 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25A1 | □ | B read | DejaVu Sans | 173 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25CB | ○ | B search | DejaVu Sans | 173 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25CD | ◍ | B web | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+25C6 | ◆ | B skill | DejaVu Sans | 173 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25C8 | ◈ | B mcp | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+25C7 | ◇ | B other | DejaVu Sans | 173 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25B2 | ▲ | B prompt | DejaVu Sans | 173 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, URW Bookman, URW Gothic, Z003 |
| U+25B3 | △ | B question | Noto Sans Math | 172 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+2B22 | ⬢ | B agent | DejaVu Sans | 173 | no | DejaVu Sans, Noto Sans Symbols2 |
| U+2B1F | ⬟ | B shield | DejaVu Sans | 173 | no | DejaVu Sans, Noto Sans Symbols2 |
| U+00B1 | ± | C edit, C write | Ubuntu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Mono, Noto Sans, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Display, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, Noto Serif Display, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+00B6 | ¶ | C read, C search | Ubuntu Sans Mono | 1 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Mono, Noto Sans, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Display, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, Noto Serif Display, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+221E | ∞ | C web, C mcp | Ubuntu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Mono, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+25CA | ◊ | C agent | Ubuntu Sans Mono | 1 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Mono, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Ubuntu, Ubuntu Mono, Ubuntu Sans, Ubuntu Sans Mono, Z003 |
| U+2302 | ⌂ | C shield | DejaVu Sans | 173 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Symbols, P052, URW Bookman, URW Gothic, Z003 |
| U+273B | ✻ | bar model, every set's model | DejaVu Sans | 173 | no | D050000L, DejaVu Sans, DejaVu Sans Mono, Noto Sans Symbols2 |
| U+21AF | ↯ | bar effort, every set's effort | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Symbols2 |
| U+26B7 | ⚷ | bar repo | DejaVu Sans | 173 | no | DejaVu Sans, Noto Sans Symbols |
| U+2442 | ⑂ | bar branch | Noto Sans Symbols2 | 240 | no | Noto Sans Symbols2 |
| U+2261 | ≡ | bar ctx | Noto Sans Math | 172 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Z003 |
| U+25F7 | ◷ | bar 5h | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+25A6 | ▦ | bar 7d | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols2, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC |
| U+25F4 | ◴ | bar time | DejaVu Sans | 173 | no | DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Noto Sans Mono, Noto Sans Symbols2 |
| U+2192 | → | bar word-label arrow | Noto Sans Math | 172 | no | C059, D050000L, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Z003 |
| U+21A8 | ↨ | write candidate | Noto Sans Math | 172 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Math, P052, URW Bookman, URW Gothic, Z003 |
| U+2193 | ↓ | write candidate | Noto Sans Math | 172 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans CJK HK, Noto Sans CJK JP, Noto Sans CJK KR, Noto Sans CJK SC, Noto Sans CJK TC, Noto Sans Math, Noto Sans Mono, Noto Sans Mono CJK HK, Noto Sans Mono CJK JP, Noto Sans Mono CJK KR, Noto Sans Mono CJK SC, Noto Sans Mono CJK TC, Noto Sans Symbols, Noto Serif CJK HK, Noto Serif CJK JP, Noto Serif CJK KR, Noto Serif CJK SC, Noto Serif CJK TC, P052, Standard Symbols PS, URW Bookman, URW Gothic, Z003 |
| U+25D9 | ◙ | write candidate | DejaVu Sans | 173 | no | C059, DejaVu Sans, DejaVu Sans Mono, DejaVu Serif, Liberation Mono, Liberation Sans, Liberation Sans Narrow, Liberation Serif, Nimbus Mono PS, Nimbus Roman, Nimbus Sans, Nimbus Sans Narrow, Noto Sans Mono, Noto Sans Symbols2, P052, URW Bookman, URW Gothic, Z003 |
| U+2B73 | ⭳ | write candidate | Noto Sans Symbols2 | 240 | no | Noto Sans Symbols2 |

Failures: 0

## Second run: pictures and widths (2026-12-23)
Run 51358038126 of `probe-fonts` at `Doofess/better-tui@b86b515` (a throwaway branch), 62 code points, both jobs passed with "Failures: 0". Each job drew two sheets per base font, each character at its own cell so that a wide glyph overflows as in a terminal: through Core Text on macOS 26.7.3, and through Pango 1.57.0 on Ubuntu 26.04.1 with the fonts of `ubuntu-desktop-minimal`. The Ubuntu table gained the font Pango takes, its advance and its ink, in cells. No real terminal drew anything in this run.

**macOS** (SF Mono, the system's monospaced font, Menlo, Monaco):
- Every pick and candidate has a font, none of them colour.
- `ψ`, `Υ`, `┣`, `↓` and `▼` come from the base font itself, and the Linux candidates from Menlo at 0.97 to 1.00 cells.
- `⛊` comes from STIX Two Math: advance 1.20 to 1.23, ink 0.95 to 0.98.
- `⎇` comes from Lucida Grande, ink 1.35 to 1.38, and touches the name after it in the picture. `⍊` and `⍎` come from Apple Symbols at 1.12 to 1.15.

**Ubuntu, base font `monospace`:** DejaVu Sans Mono draws 53 of the 62 at exactly one cell, every candidate but `⋔` and `⎇` among them. Five have ink wider than a cell: `⏚` (Noto Sans Mono CJK JP, advance 1.66, ink 1.08), `⬢` (DejaVu Sans, 1.45 / 1.21), `⬟` (1.44 / 1.39), `◙` (1.03 ink) and `⎇` (DejaVu Sans, 1.91 / 1.69). `⛊` comes from Noto Sans Symbols2 at 1.04 / 0.87.

**Ubuntu, base font Ubuntu Sans Mono** (which the probe takes as the terminal's default; this run did not read the desktop's setting):
- The font itself draws 7 of the 62: `?`, `±`, `¶`, `∞`, `◊`, `ψ` and `Υ`.
- The other 55 come from fallback fonts, and Pango takes a proportional one before DejaVu Sans Mono: DejaVu Sans for 36, Noto Sans Math for 14, Noto Sans Symbols2 for 3, Noto Sans CJK JP for 1, DejaVu Sans Mono for 1 (`⌕`).
- 50 have an advance over one cell and 42 have ink over one cell. In the picture, at one space after the symbol, `★`, `⌘`, `⬢`, `◆` and `☗` run into the word after them.
- The owner's picks there, advance / ink: `❯` 1.50 / 0.97, `⌘` 1.79 / 1.35, `✎` 1.50 / 1.13, `↓` 0.78 / 0.53, `⌸` 1.30 / 1.02, `⌕` 1.08 / 0.77, `★` 1.60 / 1.37, `⊕` 1.32 / 1.18, `⏚` 1.79 / 1.16, `☼` 1.60 / 1.30, `▲` 1.37 / 1.36, `⬢` 1.56 / 1.30, `⛊` 1.12 / 0.94.
- The Linux candidates there: `⇄` 1.42 / 1.24, `⍊` `⍎` `⊞` 1.35 / 1.17, `◆` 1.37 / 1.36, `◉` 1.56 / 1.36, `⚉` `❖` 1.60 / 1.30, `☗` `☖` 1.60 / 1.30, `♜` 1.60 / 1.01, `▼` 1.37 / 1.36. So the replacements are no narrower there than `⏚`, `⬢` and `⛊`, and `⛊` is the narrowest shield.
- The bar's shipped Symbol icons there: `≡` 1.02 / 0.84, `▦` 1.69 / 1.36, `◷` and `◴` 1.56 / 1.36, `✻` 1.50 / 1.21, `↯` 1.50 / 0.99, `→` 1.42 / 1.24.

What the replacements still give: `⇄`, `◆`, `☗` and `▼` are held by many more of Ubuntu's fonts (DejaVu Sans Mono, DejaVu Sans, and for most the URW and Liberation families) than `⏚` (the CJK fonts alone), `⬢` (DejaVu Sans, Noto Sans Symbols2) and `⛊` (Noto Sans Symbols2 alone), so a Linux install without those fonts still draws them.

Not known from this run: what a real terminal does with a fallback glyph wider than its cell (overflow, clip or shrink), and whether GNOME's terminal picks the same fallback fonts as Pango did here.

The run's log and pictures were in the lead's scratchpad (`probe-run2\`), temporary. The Ubuntu table, as code point, symbol, Pango's font, advance and ink, first with `monospace` and then with Ubuntu Sans Mono:

```
 U+276F ❯ | DejaVu Sans Mono | 1.00 | 0.66 
 U+2318 ⌘ | DejaVu Sans Mono | 1.00 | 0.88 
 U+270E ✎ | DejaVu Sans Mono | 1.00 | 0.86 
 U+2193 ↓ | DejaVu Sans Mono | 1.00 | 0.54 
 U+21A7 ↧ | DejaVu Sans Mono | 1.00 | 0.54 
 U+2338 ⌸ | DejaVu Sans Mono | 1.00 | 0.99 
 U+2315 ⌕ | DejaVu Sans Mono | 1.00 | 0.71 
 U+2605 ★ | DejaVu Sans Mono | 1.00 | 0.91 
 U+003F ? | DejaVu Sans Mono | 1.00 | 0.65 
 U+2295 ⊕ | DejaVu Sans Mono | 1.00 | 0.87 
 U+23DA ⏚ | Noto Sans Mono CJK JP | 1.66 | 1.08 
 U+263C ☼ | DejaVu Sans Mono | 1.00 | 0.95 
 U+25B2 ▲ | DejaVu Sans Mono | 1.00 | 0.99 
 U+2B22 ⬢ | DejaVu Sans | 1.45 | 1.21 
 U+26CA ⛊ | Noto Sans Symbols2 | 1.04 | 0.87 
 U+2B1F ⬟ | DejaVu Sans | 1.44 | 1.39 
 U+263B ☻ | DejaVu Sans Mono | 1.00 | 0.95 
 U+2687 ⚇ | DejaVu Sans Mono | 1.00 | 0.92 
 U+25BA ► | DejaVu Sans Mono | 1.00 | 0.99 
 U+25B7 ▷ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25E7 ◧ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25A0 ■ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25A1 □ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25CB ○ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25CD ◍ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25C8 ◈ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25C7 ◇ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25B3 △ | DejaVu Sans Mono | 1.00 | 0.99 
 U+00B1 ± | DejaVu Sans Mono | 1.00 | 0.86 
 U+00B6 ¶ | DejaVu Sans Mono | 1.00 | 0.75 
 U+221E ∞ | DejaVu Sans Mono | 1.00 | 0.93 
 U+25CA ◊ | DejaVu Sans Mono | 1.00 | 0.81 
 U+2302 ⌂ | DejaVu Sans Mono | 1.00 | 0.76 
 U+273B ✻ | DejaVu Sans Mono | 1.00 | 0.92 
 U+21AF ↯ | DejaVu Sans Mono | 1.00 | 0.82 
 U+26B7 ⚷ | DejaVu Sans | 1.22 | 0.67 
 U+2442 ⑂ | Noto Sans Symbols2 | 0.83 | 0.64 
 U+2261 ≡ | DejaVu Sans Mono | 1.00 | 0.86 
 U+25F7 ◷ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25A6 ▦ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25F4 ◴ | DejaVu Sans Mono | 1.00 | 0.99 
 U+2192 → | DejaVu Sans Mono | 1.00 | 0.89 
 U+21A8 ↨ | DejaVu Sans Mono | 1.00 | 0.54 
 U+25D9 ◙ | DejaVu Sans Mono | 1.00 | 1.03 
 U+2B73 ⭳ | Noto Sans Symbols2 | 0.58 | 0.41 
 U+2523 ┣ | DejaVu Sans Mono | 1.00 | 0.65 
 U+03C8 ψ | DejaVu Sans Mono | 1.00 | 0.79 
 U+03A5 Υ | DejaVu Sans Mono | 1.00 | 0.94 
 U+22D4 ⋔ | DejaVu Sans | 1.39 | 0.78 
 U+2387 ⎇ | DejaVu Sans | 1.91 | 1.69 
 U+234A ⍊ | DejaVu Sans Mono | 1.00 | 0.86 
 U+234E ⍎ | DejaVu Sans Mono | 1.00 | 0.86 
 U+21C4 ⇄ | DejaVu Sans Mono | 1.00 | 0.89 
 U+229E ⊞ | DejaVu Sans Mono | 1.00 | 0.87 
 U+25C6 ◆ | DejaVu Sans Mono | 1.00 | 0.99 
 U+25C9 ◉ | DejaVu Sans Mono | 1.00 | 0.99 
 U+2689 ⚉ | DejaVu Sans Mono | 1.00 | 0.92 
 U+2756 ❖ | DejaVu Sans Mono | 1.00 | 0.93 
 U+2617 ☗ | DejaVu Sans Mono | 1.00 | 0.92 
 U+2616 ☖ | DejaVu Sans Mono | 1.00 | 0.91 
 U+265C ♜ | DejaVu Sans Mono | 1.00 | 0.76 
 U+25BC ▼ | DejaVu Sans Mono | 1.00 | 0.99 
--- Ubuntu Sans Mono
 U+276F ❯ | DejaVu Sans | 1.50 | 0.97 
 U+2318 ⌘ | DejaVu Sans | 1.79 | 1.35 
 U+270E ✎ | DejaVu Sans | 1.50 | 1.13 
 U+2193 ↓ | Noto Sans Math | 0.78 | 0.53 
 U+21A7 ↧ | Noto Sans Math | 0.78 | 0.53 
 U+2338 ⌸ | Noto Sans Math | 1.30 | 1.02 
 U+2315 ⌕ | DejaVu Sans Mono | 1.08 | 0.77 
 U+2605 ★ | DejaVu Sans | 1.60 | 1.37 
 U+003F ? | Ubuntu Sans Mono | 1.00 | 0.61 
 U+2295 ⊕ | Noto Sans Math | 1.32 | 1.18 
 U+23DA ⏚ | Noto Sans CJK JP | 1.79 | 1.16 
 U+263C ☼ | DejaVu Sans | 1.60 | 1.30 
 U+25B2 ▲ | DejaVu Sans | 1.37 | 1.36 
 U+2B22 ⬢ | DejaVu Sans | 1.56 | 1.30 
 U+26CA ⛊ | Noto Sans Symbols2 | 1.12 | 0.94 
 U+2B1F ⬟ | DejaVu Sans | 1.55 | 1.49 
 U+263B ☻ | DejaVu Sans | 1.86 | 1.57 
 U+2687 ⚇ | DejaVu Sans | 1.60 | 1.30 
 U+25BA ► | DejaVu Sans | 1.37 | 1.36 
 U+25B7 ▷ | Noto Sans Math | 1.43 | 1.24 
 U+25E7 ◧ | DejaVu Sans | 1.69 | 1.36 
 U+25A0 ■ | DejaVu Sans | 1.69 | 1.36 
 U+25A1 □ | DejaVu Sans | 1.69 | 1.36 
 U+25CB ○ | DejaVu Sans | 1.56 | 1.36 
 U+25CD ◍ | DejaVu Sans | 1.56 | 1.36 
 U+25C8 ◈ | DejaVu Sans | 1.37 | 1.36 
 U+25C7 ◇ | DejaVu Sans | 1.37 | 1.36 
 U+25B3 △ | Noto Sans Math | 1.62 | 1.44 
 U+00B1 ± | Ubuntu Sans Mono | 1.00 | 0.81 
 U+00B6 ¶ | Ubuntu Sans Mono | 1.00 | 0.83 
 U+221E ∞ | Ubuntu Sans Mono | 1.00 | 0.86 
 U+25CA ◊ | Ubuntu Sans Mono | 1.00 | 0.83 
 U+2302 ⌂ | DejaVu Sans | 1.13 | 0.88 
 U+273B ✻ | DejaVu Sans | 1.50 | 1.21 
 U+21AF ↯ | DejaVu Sans | 1.50 | 0.99 
 U+26B7 ⚷ | DejaVu Sans | 1.31 | 0.71 
 U+2442 ⑂ | Noto Sans Symbols2 | 0.89 | 0.69 
 U+2261 ≡ | Noto Sans Math | 1.02 | 0.84 
 U+25F7 ◷ | DejaVu Sans | 1.56 | 1.36 
 U+25A6 ▦ | DejaVu Sans | 1.69 | 1.36 
 U+25F4 ◴ | DejaVu Sans | 1.56 | 1.36 
 U+2192 → | Noto Sans Math | 1.42 | 1.24 
 U+21A8 ↨ | Noto Sans Math | 0.78 | 0.53 
 U+25D9 ◙ | DejaVu Sans | 1.73 | 1.41 
 U+2B73 ⭳ | Noto Sans Symbols2 | 0.63 | 0.44 
 U+2523 ┣ | DejaVu Sans | 1.08 | 0.69 
 U+03C8 ψ | Ubuntu Sans Mono | 1.00 | 0.84 
 U+03A5 Υ | Ubuntu Sans Mono | 1.00 | 0.95 
 U+22D4 ⋔ | Noto Sans Math | 1.22 | 1.04 
 U+2387 ⎇ | DejaVu Sans | 2.06 | 1.82 
 U+234A ⍊ | Noto Sans Math | 1.35 | 1.17 
 U+234E ⍎ | Noto Sans Math | 1.35 | 1.17 
 U+21C4 ⇄ | Noto Sans Math | 1.42 | 1.24 
 U+229E ⊞ | Noto Sans Math | 1.35 | 1.17 
 U+25C6 ◆ | DejaVu Sans | 1.37 | 1.36 
 U+25C9 ◉ | DejaVu Sans | 1.56 | 1.36 
 U+2689 ⚉ | DejaVu Sans | 1.60 | 1.30 
 U+2756 ❖ | DejaVu Sans | 1.60 | 1.30 
 U+2617 ☗ | DejaVu Sans | 1.60 | 1.30 
 U+2616 ☖ | DejaVu Sans | 1.60 | 1.30 
 U+265C ♜ | DejaVu Sans | 1.60 | 1.01 
 U+25BC ▼ | DejaVu Sans | 1.37 | 1.36 
```

## How Linux terminals draw a fallback glyph wider than its cell (research, 2026-12-23)
A general-purpose agent read each project's own source, documentation or issue tracker on 2026-12-23, at the commits its links pin (each project's main branch that day; a shipped version may differ). Each cell is marked "read" where the source says so and "inferred" where it is the agent's reading of nearby code. The question: a one-cell character (`★`, `◆`, `⌘`) that the terminal's font lacks, drawn from a proportional fallback font 1.2 to 1.8 cells wide.

| Terminal | 1. The wider glyph | 2. A space in the next cell | 3. Which fallback font |
|---|---|---|---|
| VTE (GNOME Terminal, Ptyxis) | Overflows to the right, unscaled; backgrounds are painted first. Read: [drawing-context.cc](https://github.com/GNOME/vte/blob/392b1a73da3a9e12fa4df978ea1c15bf543a76e7/src/drawing-context.cc#L183-L184), [vte.cc](https://github.com/GNOME/vte/blob/392b1a73da3a9e12fa4df978ea1c15bf543a76e7/src/vte.cc#L9515-L9520) | No difference. Inferred: [the same code](https://github.com/GNOME/vte/blob/392b1a73da3a9e12fa4df978ea1c15bf543a76e7/src/vte.cc#L9515-L9520) never checks the neighbour | Fontconfig's order through Pango, no monospace rule. Inferred: [pattern](https://github.com/GNOME/pango/blob/f6fbb7cc45e577fa95c95ee434282613b87822a7/pango/pangofc-fontmap.c#L1804-L1809), [pick](https://github.com/GNOME/pango/blob/f6fbb7cc45e577fa95c95ee434282613b87822a7/pango/itemize.c#L771-L780) |
| Konsole | Overflows: drawn per cell, the clip commented out. Inferred: [TerminalPainter.cpp](https://github.com/KDE/konsole/blob/6ad9d22b92ce7817e1bdbfabf265b990cff7cf1b/src/terminalDisplay/TerminalPainter.cpp#L1237-L1258) | No difference. Inferred: the same lines | Prefers monospace: the TypeWriter hint, which Qt adds as the weak family `monospace` before fontconfig's sort. Read: [Konsole](https://github.com/KDE/konsole/blob/6ad9d22b92ce7817e1bdbfabf265b990cff7cf1b/src/terminalDisplay/TerminalFonts.cpp#L59-L61), [Qt](https://github.com/qt/qtbase/blob/a68243296498cc8a6deb9ac0bce3b5d1a4ee554c/src/gui/text/unix/qfontconfigdatabase.cpp#L872-L882) |
| kitty | Scaled down to fit; cropped when under 20% too wide. Read: [FAQ](https://sw.kovidgoyal.net/kitty/faq/#some-special-symbols-are-rendered-small-truncated-in-kitty), [freetype.c](https://github.com/kovidgoyal/kitty/blob/3aa5e06efefaca951ff1091c4448591059378da1/kitty/freetype.c#L779-L808) | Yes: a fallback-font symbol (category S) takes the cells of the spaces after it. Read: [fonts.c](https://github.com/kovidgoyal/kitty/blob/3aa5e06efefaca951ff1091c4448591059378da1/kitty/fonts.c#L2994-L3019) | Prefers monospace: matches the family `monospace` plus the character; spacing not required. Read: [fontconfig.c](https://github.com/kovidgoyal/kitty/blob/3aa5e06efefaca951ff1091c4448591059378da1/kitty/fontconfig.c#L848-L849) |
| Alacritty | Overflows: "alacritty can't cut glyphs at all". Read: [a maintainer](https://github.com/alacritty/alacritty/issues/6883#issuecomment-1520813942), [the shader](https://github.com/alacritty/alacritty/blob/407c3980a89f5e938d0bc3facfa2222fe0af2a79/alacritty/res/glsl3/text.v.glsl#L65-L69) | No difference. Inferred: [maintainers](https://github.com/alacritty/alacritty/issues/3172#issuecomment-572579897) treat the overlap as known behaviour | Fontconfig's order as it comes. Read: [crossfont](https://github.com/alacritty/crossfont/blob/0c34d199b1515389bbed48a0338018e45817876e/src/ft/mod.rs#L359-L361) |
| foot | Overflows into one more cell (`tweak.overflowing-glyphs`, on by default); off, it is clipped at the edge. Read: [foot.ini(5)](https://codeberg.org/dnkl/foot/src/commit/48bd13b4146401faef625d9bb19e3c2a70270210/doc/foot.ini.5.scd#L1872-L1888) | No difference. Inferred: [render.c](https://codeberg.org/dnkl/foot/src/commit/48bd13b4146401faef625d9bb19e3c2a70270210/render.c#L998-L1016) tests the glyph's width alone | The `font=` list, then fontconfig's order. Read: [foot.ini(5)](https://codeberg.org/dnkl/foot/src/commit/48bd13b4146401faef625d9bb19e3c2a70270210/doc/foot.ini.5.scd#L71-L78). No monospace filter, inferred: [fcft.c](https://codeberg.org/dnkl/fcft/src/commit/4f62c34b029383358d3b68058c1000113704037e/fcft.c#L570) |
| WezTerm | Scaled down to 1.25 cells unless overflow is allowed. Read: [glyphcache.rs](https://github.com/wezterm/wezterm/blob/d3ea91de7c80dbf1d4833c1e636ca4c9efe42630/wezterm-gui/src/glyphcache.rs#L722-L785) | Yes, by default: glyphs of squarish fonts overflow when a space follows. Read: [the docs](https://wezterm.org/config/lua/config/allow_square_glyphs_to_overflow_width.html) | Its own lookup, not fontconfig's order; a comment says monospace first (read: [font_config.rs](https://github.com/wezterm/wezterm/blob/d3ea91de7c80dbf1d4833c1e636ca4c9efe42630/wezterm-font/src/locator/font_config.rs#L205-L228)), though its first pass also lists any spacing (inferred) |
| Ghostty | `★` and its [symbol blocks](https://github.com/ghostty-org/ghostty/blob/d898337d17433100ae042a47a91934160f80c758/src/build/uucode_config.zig#L150-L159): scaled down to fit. Read: [generic.zig](https://github.com/ghostty-org/ghostty/blob/d898337d17433100ae042a47a91934160f80c758/src/renderer/generic.zig#L3501-L3507), [Glyph.zig](https://github.com/ghostty-org/ghostty/blob/d898337d17433100ae042a47a91934160f80c758/src/font/Glyph.zig#L124-L126). `◆` and `⌘`, outside those blocks: overflow. Inferred: [the shader](https://github.com/ghostty-org/ghostty/blob/d898337d17433100ae042a47a91934160f80c758/src/renderer/shaders/glsl/cell_text.v.glsl#L100-L107) | Yes, for those blocks: two cells when the next is empty or a space and the one before is no symbol. Read: [cell.zig](https://github.com/ghostty-org/ghostty/blob/d898337d17433100ae042a47a91934160f80c758/src/renderer/cell.zig#L264-L286) | Prefers monospace: adds `spacing=mono` before fontconfig's sort. Read: [discovery.zig](https://github.com/ghostty-org/ghostty/blob/d898337d17433100ae042a47a91934160f80c758/src/font/discovery.zig#L148-L155) |

The agent's own reading of the table, an inference: where the fallback font is proportional, a symbol followed by one space looks crowded in all seven. VTE, Konsole, Alacritty and foot draw the whole glyph into the space; kitty, WezTerm and Ghostty hand that one space to the symbol. kitty, Konsole and Ghostty are the least exposed, as they ask for a monospace fallback.

What it means for the probe's second run: its Pango pictures match what VTE is read to do (overflow, fontconfig's order), so the crowding they show with Ubuntu Sans Mono is likely what GNOME's terminal shows. No real terminal had confirmed it when this was written; the probe's third round takes that screenshot.

## Third run: real terminals, and the branch symbols with dots (2026-12-23)

Run [51366588861](https://github.com/Doofess/better-tui/actions/runs/51366588861) of `probe-fonts` at `Doofess/better-tui@bbe7eb8`, on 2026-12-23: both jobs passed, each report ending `Failures: 0`. The merger had merged the round's builder branch (`worktree-agent-aa1de18c78775be87` at `652915e`) with no conflict; on the merge commit `npm test` printed `npm test: OK` (518 Bun tests, 149 Node passes with 1 skip, 137 Python tests with 1 skip) and the three `--strict` validates passed. The round added `scripts/probe-fonts/terminals.mjs` (real terminals under a virtual display), 13 branch candidates with dots, and four groups that set one space against two after a symbol.

### The branch candidates on macOS
macOS 26.7.3 (25G342), runner image `macos26 20261215.0569.1`. Under each of the four base fonts (Terminal.app's SF Mono file, the system's SF Mono, Menlo, Monaco):

| Symbol | Font that draws it | Advance, in cells | Ink, in cells |
|---|---|---|---|
| `☋ ☊ ☍ ☌ ϒ ɣ` | `Menlo-Regular` | 0.97 under SF Mono, 1.00 under Menlo and Monaco | 0.81 to 0.99 |
| `ᚴ` | `AppleSymbols` | 1.01 to 1.04 | 0.84 to 0.86 |
| `⧟`, `ᚠ` | `AppleSymbols` | 1.09 to 1.12 | 0.89 to 0.97 |
| `⊶` | `AppleSymbols` | 1.19 to 1.22 | 0.88 to 0.91 |
| `⚯` | `AppleSymbols` | 1.81 to 1.86 | 1.71 to 1.76 |
| `⟟` | `AppleSymbols` | 0.64 to 0.66 | 0.44 to 0.45 |
| `⫯` | `AppleSymbols` | 0.46 to 0.47 | 0.26 to 0.27 |

None is a colour glyph. `☍` (U+260D), the owner's pick of the same day, has ink 0.90 to 0.93 of a cell; in the SF Mono picture at 36 pt it sits in its cell with a clear gap before `main`, two dots joined by a slanted line. `⚯` runs into the name there, as it did in Windows Terminal. `⡗`, on the fourth sheet only, was not in this run.

### The branch pick on Ubuntu
With `monospace`, DejaVu Sans Mono draws `☍` at 1.00 cell (ink 0.93). With Ubuntu Sans Mono, Pango takes it from DejaVu Sans at 1.81 cells (ink 1.59), the widest of the symbols the owner picked. The bar draws no branch symbol on Linux: it writes `Branch →` (the owner's Q42).

### Real terminals on Ubuntu 26.04.1
On the runner: Xvfb, 2200 by 3000 px at 96 dpi, no window manager. `gsettings get org.gnome.desktop.interface monospace-font-name` with `ubuntu-settings` 26.04.6 printed `Ubuntu Sans Mono 11`, and `/usr/share/xdg-terminal-exec/ubuntu-xdg-terminals.list` names `org.gnome.Ptyxis.desktop:new-window` first, so a default desktop opens Ptyxis with that font. Versions: Ptyxis 50.1-1ubuntu2 on VTE 0.84.0-2 (GTK 4), kitty 0.45.0-1build1, Alacritty 0.16.1-2ubuntu1. The run made 32 screenshots: Ptyxis with `Ubuntu Sans Mono` and with `monospace`, kitty and Alacritty with their default (`monospace`, DejaVu Sans Mono), each dark (`#0C0C0C`) and light (`#F6F5F3`), at 11 and 22 pt, in two parts.

What the lead read in `screenshot-ptyxis-ubuntu-sans-mono-light-22pt-part2.png`, the default desktop's case:
- **Tool rows and the shield, one space:** `★Used`, `⇄Called`, `◆Ran`, `⊕Fetched` and `♜(shift` have the symbol against the word; `✎ Edited` keeps a small gap. No symbol is cut off, shrunk or drawn as a box.
- **The same with two spaces:** every row has a clear gap.
- **The bar, one space:** `✻Opus`, `↯high`, `▦7D`, `◷0m`, and the arrow in `→Doofess` and `→main`, touch the text after them; `≡ 0%` is clear.
- **The bar, two spaces:** the symbols are clear. The probe left the two arrows at one space in this line, so the picture shows no two-space arrow.

In kitty (the trial run's `screenshot-kitty-default-font-dark-22pt-part2.png`, same font as the runner's) every symbol sits in one cell with one space, and two spaces only look roomier. This agrees with the research section above: VTE lets a wide fallback glyph overflow into the next cell, and with DejaVu Sans Mono as the terminal font nothing is wide.

The owner's Q44 and Q45 (two spaces after a symbol on Linux, tool rows, shield, bar and arrows) were answered from the trial run's pictures of the same terminals on this PC; this run shows the same on GitHub's runner. The reports and pictures were in the lead's scratchpad (`probe-run3`), which is temporary; the run's artifacts `symbols-macos` and `symbols-ubuntu` keep them on GitHub for its retention time.
