# Grey text on a light terminal, 2.1.348 (claude-setup, better-tui at 5fc8e7f)

Engine 2.1.348, 2026-12-16. Scout: engine-scout. Probes ran through `capture.ps1` (Windows Terminal One Half Light, #FAFAFA, `-Background '#f6f5f3'`), pixels read with PIL. Probe files were in the scratchpad (`probe1`, `probe2`, `probe3`) and `C:\dev\livecheck-scratch\th`, `lc-agents` (removed).

## 0. Why the picture is grey: the demo ran the `dark` theme (observed + read)
- `capture.ps1` writes no `theme` key (settings: env, statusLine, hooks only). The user's `~/.claude/settings.json` has `"theme": "dark"` (`grep` printed it), so every demo, light terminal or not, draws the **dark** theme on #FAFAFA. `docs/images/session-cards-light.png` was committed 2026-12-16 18:04 +0200, after 2.1.348 was installed (13:37), so it is a 2.1.348 picture.
- Dark `inactive` is now rgb(168,168,168), 2.28:1 on #FAFAFA. Dark `text` is rgb(255,255,255), 1.04:1 (the near-white assistant bullet).
- 2.1.348 changed the built-in palettes. `rgb(...)` literals in the binary (`rg -a -o 'rgb\(\d+,\d+,\d+\)'`, unique per version): 2.1.346 and 2.1.347 have the same 126; 2.1.348 has 141. Gone: 153,153,153; 102,102,102; 171,43,63; 44,122,57; 150,108,30; 71,130,200 and others. New: 168,168,168; 95,95,95; 171,0,63; 25,122,59; 128,76,0 (parts of that list), 76,138,209 and others. The d.ts diff 2.1.346 to 2.1.348 (203 lines) touches nothing about AgentRow, ThemeKey or colours.
- The theme tables are not greppable as `key:value` text (no `inactive:"rgb(` in the binary; the literals sit once each in a string pool), so keys were got by probe, below.

## 1. Built-in theme values, drawn by `<Text color=key>` in a `Welcome` probe (observed, 2.1.348; contrast against #FAFAFA)
| key | dark | light | light-daltonized | light-ansi |
|---|---|---|---|---|
| text | 255,255,255 (1.04) | 0,0,0 | 0,0,0 | 56,58,66 |
| inactive | 168,168,168 (2.28) | 95,95,95 (6.12) | 95,95,95 | 79,82,93 (7.46) |
| subtle | 80,80,80 (7.73) | 175,175,175 (2.10) | 175,175,175 | 79,82,93 |
| promptBorder | 136,136,136 (3.40) | 138,138,138 (3.31) | 138,138,138 | 250,250,250 |
| inactiveShimmer | 193,193,193 | 142,142,142 | 142,142,142 | 250,250,250 |
| success | 78,186,101 (2.36) | 25,122,59 | 0,25,128 | 80,161,79 |
| error | 255,107,128 | 171,0,63 | 133,0,0 | 228,86,73 |
| warning | 255,193,7 | 128,76,0 | 178,76,0 | 193,131,1 |
| claude | 215,119,87 | 178,76,51 | 178,76,51 | 223,108,117 |
| permission/suggestion | 177,185,249 | 76,76,238 | 25,76,248 | 1,132,188 |
| ide | 76,138,209 | 25,76,180 | 25,76,180 | 97,175,239 |
(full table: text, inactive, subtle, suggestion, remember, success, error, warning, claude, permission, planMode, autoAccept, promptBorder, bashBorder, ide, inactiveShimmer was drawn; others in the PNGs `theme-<name>.png` in the scratchpad.)
- `dimColor` drew exactly the `inactive` value in all four themes, and `dimColor` + `color="#ff0000"` drew `inactive` too (hex lost), `color="#ff0000"` alone drew 255,0,0. So dim = `inactive` (observed on 4 themes; settles the 2026-12-14 note's open question).
- Light-ansi values are the terminal scheme's ANSI colours (One Half Light), not fixed rgb.
- Side finding: the mod's `colour.ts` comments quote the 2.1.346 dark values (inactive 153,153,153; ide 71,130,200). On 2.1.348 the engine draws dark inactive 168 and ide 76,138,209; the mod's REFERENCE-derived `dim` (153) no longer equals the engine's dim on the dark reference.

## 2. The mod's own colours are not the problem (read + run)
- `palette('#FAFAFA').dim` = #585858 (node `--experimental-strip-types` on `colour.ts`), text #050505, pill #161616, success #006425: all at or above 4.5:1. READABLE = 4.5 (`colour.ts:28`); GREYS = text, dim, pill keep the REFERENCE contrast (`:117`), and a `dim` aims at the lowest contrast at or above READABLE up to its ceiling.
- None of the 168 rows is drawn with `ink.dim`.

## 3. Per text: who draws, key, lever
- "Read 1 file": engine `ToolGroup` count line, `inactive` (168 observed). The mod has no ToolGroup hook. d.ts: `ToolGroup` is a render component (`d.ts:15457`); props rewrite changes only `isExpanded`; a tree of its own is allowed when `isCallsOnly` (read, not probed).
- "(↓ to manage · ctrl+o to expand)" and "Resuming agent ..": the Agent call's `ToolResult` block under the mod's `ToolUse` row, `inactive` (168). The mod's `ToolUse` hook draws the Agent row only. `ToolResult` is a component (`d.ts:15402`). **Observed:** a probe `ToolResult` hook returning a `<Text color="#ff0000">` tree replaced the "└ Backgrounded agent (...)" row (hex drawn red). Can.
- "Waiting for 1 background agent to finish": engine `TurnDuration` with `waitingFor`, `inactive`. The mod's hook returns `next(e)` for it on purpose (`register.tsx:1544`, `waitingFor !== undefined`). `TurnDuration` is a terminal component (`d.ts:15615`, `waitingFor` at 15646). Can, by changing that branch (read; the mod's own tree for the normal line is observed drawn).
- "Churned for 8s · done 5:19 PM": `TurnDuration`. The mod draws it (star `claude`, "for" `ink.dim`, duration `text`, done `success`) only when its TurnRecord matches (`register.tsx:1549-1575`); the engine's line (grey, star grey, "done HH:MM" included; observed) is drawn when the mod falls through (no record found, or `waiting(record)`). Observed in the same run: first turn-end row the mod's (red star, green done), the last one engine grey. The 2.1.348 engine line carries "done HH:MM" itself. Which branch fell through is not determined.
- Hint row "(shift+tab to cycle) · /tasks to see subagents": `PromptHint`, mod hook at `register.tsx:1939`. Draws its own `ink.dim` tree only past `laidAt !== null`, `footer.aside !== true`, `placeRow !== null`, and `plain` or `ownPill`; else `pass(shown)` or `withTail()`, the engine's line in `inactive`. The 168 colour shows one of those branches ran; which one is not determined. `PromptHint.tail` is "drawn dim" by the engine too.
- Assistant bullet before a reply: engine `AssistantMessage` (`d.ts:15249`, `isFirstOfReply` "draws the bullet"), drawn rgb(255,255,255) in dark = key `text` (observed, same value as the `text` swatch). **Observed:** a probe `AssistantMessage` hook returning a tree (`<Text color="#ff0000">TREE </Text><Text>{e.props.text}</Text>`) drew no engine bullet at all: the tree replaces the bullet and the markdown too. Whether `await next(e)` inside a tree keeps the engine's bullet and can be wrapped: not probed.
- "● main" and "○ <agent> activity  25s · ↓ 13.8k tokens" (list below hint row): `AgentRow` (`d.ts:16150`). "● main": rgb(79,82,93), a terminal colour (equals One Half Light's ANSI bright black), not a dark-theme key; not raised to hooks (d.ts: "Not raised ... for the `main` row, a workflow's or the folded idle summary"). Agent row: bullet, name, activity and right column all 168 (observed, = `inactive`). **Observed:** a probe `AgentRow` hook returning a tree drew RED (255,0,0), BLUEBOLD (0,0,255) and `color="text"` as asked, `dimColor`+hex as 168 (dim beats hex again), and the engine's right column ("25s · ↓ tokens") was gone (the tree is the whole body). The bullet `○` stayed the engine's (168). Not changed since 2.1.346 (d.ts diff has nothing on AgentRow); the owner's "cannot change it" is stale since 2.1.332.
- Welcome ("Claude Code v2.1.348", model, folder lines): engine, `inactive`; `Welcome` hook replaced it in the probe (observed).
- Greys near 3.0 to 3.5: `promptBorder` (136,136,136 dark; 3.40) draws the input box rules; `subtle` on light themes (175,175,175; 2.10) is a grey to watch if the owner moves to a light theme.

## 4. Levers
- `ui.render` wrap or replace (**can**): ToolResult, TurnDuration, PromptHint, AssistantMessage, AgentRow (agent rows), Welcome, ToolGroup (isCallsOnly tree, read only), ToolProgress (hint "drawn dim"), InfoNotice, Spinner. **Cannot**: "● main" row, idle summary, the pointer/connector/bullet of an agent row (d.ts), typed slash-command echo rows (live-check skill), the tip line (not probed).
- Plugin theme (`themes/<slug>.json`, `base` + partial `overrides`; docs components.md "Themes and output styles", manifest key `experimental.themes`): **can** recolour every engine use of a key at once (`inactive` reaches all dim text, `text` the bullet), each key whether drawn via key or `dimColor`. **Cannot**: be switched on by the mod. The person must pick it in `/theme`, which writes their settings; plugin themes are read-only; one theme at a time, so it applies to every session of that user. Not probed: whether `custom:<plugin>:<slug>` with partial overrides changes `dimColor`. `background.ts:116-126` says the mod ships no themes (#339): a conflict with this lever to decide, not mine.
- `$.theme.set({ colors })` (`d.ts:3606`, `ThemeColors` at 20035): **cannot** reach terminal keys. Its tokens are the desktop design-system names (`ThemeColorName`, 20021), and the d.ts says a `ThemeKey` is not one of them.
- A hex inside `<Text>` (**can** for the mod's own trees; **cannot** with `dimColor`, which wins over hex, observed).
- Cheapest lever for the picture itself: make the demo run a light theme (`light`: inactive 95,95,95 = 6.12:1, text black). The demo's `dark` on a light terminal is what the picture shows.

## Unknown
Which fall-through branch the mod takes for the last turn-end row and for the hint; whether `await next(e)` under `AssistantMessage` keeps a wrappable bullet; whether a plugin theme override of `inactive` moves `dimColor` (read from docs only); exact theme key of the "● main" colour; the dark-theme keys beyond the 16 probed.
