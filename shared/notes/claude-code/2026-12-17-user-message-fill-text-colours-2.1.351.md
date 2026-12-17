# Which colours draw text on userMessageBackground(+Hover) (2.1.351, 2026-12-17)

For PR #387 / issue #385. Engine 2.1.351.

## Answer
Not established that `claude`, `claudeShimmer` or `briefLabelClaude` ever draw on the fill. Not refuted either: the engine's theme code is not searchable text.

## Findings
1. (read) `rg -a -b userMessageBackground` on versions/2.1.351 finds 2 hits only: the property-name list (byte 105287046, "...ctrl+cuserMessageBackgroundHover{#inner)...") and the fullscreen mod-renderer's `const HOVER_BACKGROUND = 'userMessageBackground'` (108956697). `briefLabelClaude` appears once, in a bare string list (105235033, "...isDirectoryPluginbriefLabelClauderecapLineTruncated..."), no usage context. The paint code is compiled, so no text says which colours draw inside the fill. Same result as 2026-12-15-session-cards-grey-bar-and-name-rules.md.
2. (read) claude-code.d.ts (2.1.349 copy): no `userMessage*` or `briefLabel*` colour key in `ThemeKey`; `UserMessage` is a RenderComponent (line ~15190, props include task/from).
3. (read, docs, earlier note F4) The fill is the "background behind your messages in the transcript" (default and fullscreen renderers); Hover = hovered/expanded, fullscreen only. The prompt input box is not this fill (observed: two `promptBorder` rules, no fill). `bash`/`memory` rows have their own keys.
4. (read, colour.ts) The mod only mirrors dark values: userMessageBackground #323232, Hover #3d3d3d, claude/claudeShimmer/briefLabelClaude #d77757 / #eb9f7f.
5. (observed, 2.1.351) Demo `-Prompt hi -Then /context -Theme light -Background f6f5f3 -NoStatusLine` with the mod loaded: screenshot shows no grey fill anywhere (the typed `/context` row is the mod's own bordered card; the status bar and input are on the plain background). contrast.py reports no row on a message fill. Capture: scratchpad umb/a.png.
6. (read, from mod tests/cards.test.tsx and the 12-15 note, observed on 2.1.347 dark) A mod UserMessage tree replaces the engine's row, fill included. Under the mod, the engine's fill was seen only on the typed slash-command echo chip (F2 of the 12-15 note, dark theme; the mod's former themes cleared it). Not seen in 5. Unproved: non-composer UserMessage rows passed through with next(e) (task notifications, teammate messages), fullscreen hover.

## Unknown
- Which colours the engine's own user row draws on the fill (the `>` colour is the likely one; not measured).
- Whether the light theme's fill is #c9c9c9 (not checked here); the 2.97:1 figure is arithmetic only if the claim holds.
- Fullscreen hover; a light-theme echo chip was not captured.
