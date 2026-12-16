# What a mod can colour, and the dark theme's full table, 2.1.348

Engine 2.1.348, 2026-12-16. Scout: engine-scout. Builds on `2026-12-16-light-bg-grey-text-2.1.348.md`. Types: `claude-code.d.ts` of 2.1.348 (scratchpad copy `types.d.ts`, line numbers below are that file's, and match `engine.ps1 -Types`). Probes ran through `capture.ps1 -PluginDir` (probe mods `probe4`, `probe5`, `probe6` in the scratchpad; the demo runs the user's `dark` theme on Windows Terminal Campbell), pixels read with PIL. Nothing in `~/.claude` was touched.

## 1. The dark theme, every key (observed, 2.1.348)
A `Welcome` hook drew every key twice, as `<Text color=key>` and `<Text backgroundColor=key>`; pixel at each swatch. Foreground and background gave the same rgb for all 63 keys. The 16 keys of the earlier note match. The key list is the docs' custom-theme reference (code.claude.com terminal-config, "Color token reference") plus 5 more found in the binary.

| key | rgb | key | rgb |
|---|---|---|---|
| text | 255,255,255 | diffAdded | 34,92,43 |
| inverseText | 0,0,0 | diffRemoved | 122,41,54 |
| inactive | 168,168,168 | diffAddedDimmed | 71,88,74 |
| inactiveShimmer | 193,193,193 | diffRemovedDimmed | 105,72,77 |
| subtle | 80,80,80 | diffAddedWord | 56,166,96 |
| suggestion | 177,185,249 | diffRemovedWord | 179,89,107 |
| remember | 177,185,249 | userMessageBackground | 50,50,50 |
| permission | 177,185,249 | userMessageBackgroundHover | 61,61,61 |
| permissionShimmer | 207,215,255 | bashMessageBackgroundColor | 65,60,65 |
| claude | 215,119,87 | memoryBackgroundColor | 55,65,70 |
| claudeShimmer | 235,159,127 | selectionBg | 38,79,120 |
| success | 78,186,101 | composerSidebarBackground | 38,38,38 |
| error | 255,107,128 | rate_limit_fill | 177,185,249 |
| warning | 255,193,7 | rate_limit_empty | 80,83,112 |
| warningShimmer | 255,223,57 | briefLabelYou | 122,180,232 |
| merged | 175,135,255 | briefLabelClaude | 215,119,87 |
| promptBorder | 136,136,136 | autoAcceptShimmer | 208,180,255 |
| promptBorderShimmer | 166,166,166 | clawd_body | 215,119,87 |
| planMode | 72,150,140 | clawd_background | 0,0,0 |
| autoAccept | 175,135,255 | professionalBlue | 106,155,204 |
| bashBorder | 253,93,177 | chromeYellow | 251,188,4 |
| ide | 76,138,209 | | |
| fastMode | 255,120,20 | red_FOR_SUBAGENTS_ONLY | 240,71,71 |
| fastModeShimmer | 255,165,70 | blue_FOR_SUBAGENTS_ONLY | 106,155,204 |
| effortUltra | 175,135,255 | green_FOR_SUBAGENTS_ONLY | 22,163,74 |
| | | yellow_FOR_SUBAGENTS_ONLY | 202,138,4 |
| rainbow_red / _shimmer | 235,95,87 / 250,155,147 | purple_FOR_SUBAGENTS_ONLY | 133,127,189 |
| rainbow_orange / _shimmer | 245,139,87 / 255,185,137 | orange_FOR_SUBAGENTS_ONLY | 217,119,87 |
| rainbow_yellow / _shimmer | 250,195,95 / 255,225,155 | pink_FOR_SUBAGENTS_ONLY | 199,102,138 |
| rainbow_green / _shimmer | 145,200,130 / 185,230,180 | cyan_FOR_SUBAGENTS_ONLY | 8,145,178 |
| rainbow_blue / _shimmer | 130,170,220 / 180,205,240 | | |
| rainbow_indigo / _shimmer | 155,130,200 / 195,180,230 | | |
| rainbow_violet / _shimmer | 200,130,180 / 230,180,210 | | |

- `suggestion`, `remember`, `permission` and `rate_limit_fill` are the same rgb in dark.
- Not keys: `planModeShimmer`, `bashBorderShimmer` and an invented name drew the terminal's default foreground (204,204,204) and no background. An unknown key is not an error; it is the terminal default.
- Not probed: the six "single-purpose accents" the docs omit beyond the 5 above (the binary's string pool holds the five names once each; no table as text, so more may exist).
- Terminal-colour effects: in `light-ansi`/`dark-ansi` themes values are the terminal scheme's ANSI colours (earlier note).
- The mod's `colour.ts` ROLES comments quote 2.1.346 for `inactive` (153) and `ide` (71,130,200); 2.1.348 is 168 and 76,138,209. `autoAcceptShimmer` rgb(208,180,255) in `colour.ts` is right.

## 2. Reading the theme at run time (observed + read)
- **Colours: no API.** The d.ts has no call that returns a theme's rgb. `$.theme.set({colors})` (`d.ts:3583-3606`) is for the desktop/mobile design-system names (`ThemeColorName`, `:20024`; `:20020` says a `ThemeKey` is not one) and `codeTheme` (`:20061`) is by name for a surface that offers it. A mod can only quote the table above.
- **Theme name: yes (observed).** A `Welcome` hook that awaited `$.config.list()` read the `theme` row: `{"v":"dark","k":"choice","o":["auto","dark","light","light-daltonized","dark-daltonized","light-ansi","dark-ansi"]}`; `$.settings.read({key:'theme'})` returned `"dark"`. With `auto` the row holds `auto`, not the resolved light or dark (read, not probed). A custom or plugin theme is `custom:<slug>`; its `base` is in the theme file, not on this API (read).
- **A theme change event:** `config.set` hook with `{ key: "theme" }` (`d.ts:6405-6421`, example in the type) fires for the menu and for `$.config.set`; whether the `/theme` picker raises it was not probed (read).
- **A key drawn from a mod's tree follows the active theme** (observed in the earlier note, 4 themes): `<Text color="permission">` is 177,185,249 in dark and 76,76,238 in light. So a mod that names keys instead of hex gets the right theme for free, but gets that theme's values, not "dark corrected per background". Hex in a tree is exact.
- `$.config.set({key:'theme', value})` (`d.ts:4459-4475`) can write the user's theme row "as if the person did" (not probed: it would write the user's settings). A plugin theme file under `themes/` is selectable only by the person (earlier note).

## 3. What a mod can reach through `ui.render` (read from `RenderComponent`, d.ts:14638; observed where marked)
Colours in a hook's own tree: `Box`/`Text`/`Link`/`Code`/`Markdown` with `color`, `backgroundColor`, `borderColor`: any theme key or any string (hex, name) (`Color`, `d.ts:2408`). Observed: hex drawn exactly; `dimColor` wins over a hex `color` and draws `inactive` (earlier note). A hook may also only rewrite props, where the engine still draws and colours it. `Code` and `Markdown` are leaves whose "colour on screen is the engine's, never the plugin's" (`d.ts:2342-2350`, `:8660`): a mod cannot recolour syntax or markdown through them; it can only draw its own tokens as `Text` spans.

| Surface | Component | Reach | What stays fixed |
|---|---|---|---|
| User prompt row | `UserMessage` (15192) | all with own tree; rewrite of `text` leaves engine colours | the `>` and background `userMessageBackground` under a `text` rewrite; stored message |
| Assistant text | `AssistantMessage` (15252) | all with own tree (observed: replaces bullet and markdown); `Markdown` inside is engine-coloured | bullet (`text`) and markdown colours unless the mod draws its own |
| Code blocks | `CodeBlock` (15301), terminal | all with own tree; `next` with `source`/`language` keeps the engine's | engine highlighter colours; fence opening ask is made before close |
| Diffs | no own component: inside `ToolResult` (Edit, Write) | `ToolResult` tree: all; `Code format:'diff'` inside: none | engine diff colours (`diffAdded*` keys); `output` rewrite checked against schema |
| Tool rows | `ToolUse` (15337), `ToolGroup` (15460) | `ToolUse` all (tree). `ToolGroup` only `isExpanded` changes the screen; own tree when `isCallsOnly` (read) | the group's count line colour (`inactive`) |
| Tool results | `ToolResult` (15405) | all (observed, red tree replaced a result) | "Interrupted" marker under `isInterrupted` |
| Thinking | none | none | engine dim/italic row |
| System notes, API errors, "Interrupted", compaction | none (only `CommandOutput` 15510 for a slash command's row, `isErrored` drawn in error colour) | `CommandOutput` all; the rest none | everything else |
| Spinner | `Spinner` (15585) | `word`, `message`, `suffix` text; or own tree for all | elapsed, tokens, effort suffix unless a tree replaces it |
| Turn-end line | `TurnDuration` (15618) | all (tree) | the engine's line when the mod falls through |
| Background tool pill | `ToolProgress` (15554) | text or tree | dim colour of the engine's pill |
| Input box | none (`Placeholder` 15863: text only, tree refused) | text of the placeholder only | box border (`promptBorder`), caret, text colours |
| Prompt hint row | `PromptHint` (15765), `SessionMode` (15746) | `hint` rewrite or tree: all; `tail`: dim only, keeps pills | pills keep engine colours when `next(e)` is kept |
| Status line | `StatusLine` (15816) | `text` with SGR codes: all; or own tree | none |
| Welcome logo | `Welcome` (15708), `InfoNotice` (15666) | all (observed) | the extra expired-trial / Remote Control line |
| Task list | `AgentRow` (16153) | body: all (observed red, blue-bold, `text`; dim beats hex) | pointer, connector and bullet; `● main` row, a workflow's row, folded idle summary (not raised) |
| Above/beside prompt | `AbovePrompt`, `BesidePrompt` (+ `List`) | all, in the mod's own rows and cells | engine's `[-]` mark and `n more` row |
| Permission prompt | `Ask` (15157) | a tree above the dialog: all of the tree's part | the dialog itself, which "holds the engine's node once"; its colours (`permission` etc.) |
| Questions dialog | `AskUserQuestion` (15101) | a tree above it | the dialog |
| Slash menu | `CommandRow` (16213) | label text and colours (Box/Text only) | description, order, the "plugin" mark |
| Pane, ContextMenu, Backdrop, Underlay, Placed | `Pane` (16296) etc. | all, the mod's own surfaces | engine border/mark |
| Toasts | `$.ui.toast` (3361), `ToastOptions` (20770) | text only, no colour option | box colour; `ui.offer` can decline the engine's own upsell toasts (6090) but not recolour; engine's warnings and notices stay |
| Tip line | `ui.tip` event (6090 area) | which tip, text | colour |

## 4. Not reachable at all (read, d.ts; none probed except where noted)
- `/theme`, `/model`, `/effort`, `/mcp`, `/plugin`, `/login`, `/config` dialogs and every other engine dialog (only `Ask` and `AskUserQuestion` take a tree beside, "nor is any other dialog", `d.ts:15149-15150`).
- Thinking rows; API error and system rows; "Interrupted", compaction and other transcript notes (no component).
- The input box's border, text and caret; the box's `promptBorder` colour; slash-command echo rows (live-check skill).
- Syntax highlighting and markdown colours inside `Code` / `Markdown` (engine's).
- Diff colours (`diffAdded` etc.) except by replacing the row's tree.
- The `● main` row, a workflow row, the idle summary, an agent row's pointer/connector/bullet.
- The engine's own toasts, notices and warnings colours; the `UserMessage` bar under a `text` rewrite.
- `dimColor` text is `inactive`; a mod cannot make it hex (dim wins; observed earlier).
- The active theme's rgb values (no API), and the real terminal's background (the mod finds it itself, `background.ts`).

## Unknown
Whether `await next(e)` inside an `AssistantMessage` tree can keep the engine's bullet; whether the `/theme` picker raises `config.set`; the resolved theme under `auto`; the exact keys behind `ToolGroup`'s count line, hint pills and the thinking row (all draw `inactive`/dim); any theme keys beyond the 63 + 5 probed; whether plugin-theme partial overrides move `dimColor`.
