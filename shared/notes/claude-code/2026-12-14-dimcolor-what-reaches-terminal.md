# dimColor on the terminal (for claude-setup #321/#323)

Engine 2.1.346, 2026-12-14. Scout: engine-scout.

## Answers
1. **dim is a theme colour, not bare SGR 2 (observed + read).** d.ts `TextProps.dimColor`: "The run dimmed: on the terminal, drawn in the theme's dim color. Faint too where that color is the palette's own white or black, as plain text is, unless the run is bold, inverse or on a background of any other color." The binary names no key (theme tables are not greppable text). The probe shows dim = the `inactive` key: in the same frame `<Text dimColor>` and `<Text color="inactive">` drew the identical pixel colour (153,153,153). Dark built-in base `inactive` = rgb(153,153,153) (probe ran on theme `custom:clear`, base dark, overrides only userMessageBackground/background). Docs (terminal-config, "inactive: secondary text such as hints, timestamps") agree with the key but never say dim uses it. Not proven: that the key is `inactive` rather than a separate dim key that happens to equal it (would need a theme overriding `inactive`; not done: a probe may not write ~/.claude/themes).
   - Light built-in value: NOT measured (probe theme is dark-based, and the demo cannot change the theme without writing user config). Binary has a lone `rgb(102,102,102)` string, unattributed. Unknown.
   - Custom/plugin theme: per docs, `base` preset plus `overrides`; `inactive` is an override token, so dim should follow an override of `inactive`. Read only, not probed.
2. **dim overrides a hex foreground (observed).** Probe, Windows Terminal Campbell bg #0C0C0C, pixels of the brightest glyph colour:
   - `color="#ff0000"` -> (255,0,0); with `dimColor` -> (153,153,153) (the red is gone, no blend, no darker red).
   - `color="#808080"` -> (128,128,128); with `dimColor` -> (153,153,153) (lighter than the hex).
   - `dimColor` + `bold` + `#ff0000` -> (153,153,153).
   - plain text (no colour) -> (204,204,204) (terminal default fg); dim text is not a fainter version of it, solid 153. No SGR 2 effect visible; faint applies only when the resolved colour is the palette's white or black (d.ts), which 153 is not.
3. **A mod can draw "dimmed" text with its own hex and no dim (observed).** `<Text color="#808080">` draws exactly (128,128,128); a raw hex is truecolor, untouched. Omit `dimColor`.

## Evidence
Probe mod (scratchpad `dimprobe/probe`): `ui.render` on `PromptHint`, a row of `Text` samples via `$.ui.resolve(e)`. Run through `capture.ps1 -NoStatusLine -Background '#0C0C0C' -PluginDir <probe>`; PNG `dimprobe/dark.png`, pixels read with PIL (most frequent non-bg colour per word). Screenshot shows DIM, DIMRED, DIMGRAY, INACT identical grey; HEXRED red; SUBTLE (key `subtle`) (80,80,80).

## Unknown
Light-theme dim value; whether dim is `inactive` or an equal separate key; behaviour under a custom theme override; other terminals' rendering of the faint case.
