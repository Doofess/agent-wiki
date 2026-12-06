# AskUserQuestion header chip colour (Claude Code 2.1.337, 2026-12-06)

Method: **read** only (binary `C:\Users\Home Office\.local\bin\claude.exe` by `grep -a -b -o`, d.ts via engine.ps1 -Types, docs by WebFetch). No probe, no screenshot.
Offsets are byte offsets into claude.exe.

## 1. Which component, which keys
- Chip = tab-strip pill in the question dialog. Offset 336574461: `e(g,{children:s(FR,{color:Un?"permission":void 0,padded:!0,children:[Zn," ",Vn]})})`; Zn = checkboxOn/Off (U+2610/2612), Vn = displayHeader or `Q<n>`. Submit tab, offset 336574461 area: same, color `permission`. A twin for the plan-style dialog at 336331371 (J0e).
- `FR` (offset 328479693): `l = textColor ?? (color ? "inverseText" : undefined)`; draws `Text{backgroundColor: color, color: l, bold, children:[" ",children," "]}`.
  So the current chip: background = theme key `permission`, text = `inverseText`. Other tabs: `color` undefined = no fill.
- Selected option text: key `suggestion`. Single-select rows go through the shared option row (offset 328311869): `n&&!idle -> "suggestion"` (a chosen/ticked one `success`). Multi-select row and the "Chat about this" row (336529045, 336582539): pointer and text `suggestion`. Preview-layout rows (336580756): `suggestion`.
- RGB (theme tables at 307802770 light, 307805241 light-ansi, 307807514 dark-ansi, 307809898 light-daltonized, 307812379 dark, 307814853 dark-daltonized):
  - light: permission `rgb(87,105,247)`, suggestion `rgb(87,105,247)`, inverseText `rgb(255,255,255)`, permissionShimmer `rgb(137,155,255)`
  - dark: permission `rgb(177,185,249)`, suggestion `rgb(177,185,249)`, inverseText `rgb(0,0,0)`
  - light-daltonized: both `rgb(51,102,255)`; dark-daltonized: both `rgb(153,204,255)`; light-ansi both `ansi:blue`; dark-ansi both `ansi:blueBright`.
- **The two keys hold the same RGB in every built-in theme.** The reported "chip darker than selected text" is not a key difference in `light`. Not explained by the binary; candidates: another theme in force (user `~/.claude/settings.json` line 253 says `"theme": "light"`; the repo template says `custom:clear`, base dark), terminal colour adjustment/bold, or the "text violet" being another element. Needs the screenshot or a probe to settle.

## 2. Can a mod change the fill?
- `RenderComponent` (d.ts line 14483) has `AskUserQuestion`, but its props (d.ts 14946) are only `tool`, `questions`, `metadataSource?`, `tool_use_id?`. Its tree "holds the engine's node once, nothing below it ... drawn above the dialog". A hook cannot reach the tabs/chip inside the dialog, and has no colour prop. The header text can be rewritten through `questions[].header`, not its fill. No component for the tab strip is in the list. **Not hookable.**
- Theme route works: a plugin ships `themes/<slug>.json` (docs components.md "Themes and output styles"); format `{name, base, overrides}`, "Tokens not listed here fall through to the base preset", unknown tokens ignored. So one key can be overridden alone, e.g. `{"name":"x","base":"light","overrides":{"permission":"#..."}}`. Selected via `/theme` or `theme: "custom:<slug>"` (user file) - for a plugin theme the picker lists it under its `name`; settings value form for plugin themes not checked. d.ts line 11513: `themes: <plugin>:<file name>` is pinned, read-only for a mod. `$.theme.set` `colors` (d.ts 19862) is for desktop/mobile surfaces, not the terminal chip.
- Plugin themes are read-only; an edit in `/theme` saves a user copy.

## 3. Smallest change and side effects
- No hook. Smallest: override **`permission`** (the chip's fill) to the colour of `suggestion` (identical in `light` anyway), or override `suggestion` to match if the real theme differs. To make the chip fill follow the text, set `permission` = value of `suggestion`; to lighten the text instead, change `suggestion`.
- `permission` also colours: permission prompt borders (docs), every other tab pill using `permission` (Submit tab, the plan dialog's number tabs), and pairs with `permissionShimmer` (override both, per docs). Binary also uses "permission" bold at 363297552 / 363297936 (not read).
- `suggestion` also colours: autocomplete suggestions, the selection highlight in every picker/Select, pointer glyphs, focused option rows in all dialogs.
- Not found: any theme key specific to the chip.
