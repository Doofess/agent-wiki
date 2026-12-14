# File-name click in the transcript: can it open an external app?

Engine 2.1.346 (`claude --version` via engine.ps1), 2026-12-14. Tags: **read** = text only, no probe ran. No click probe was run (a click needs real input; the guard rules for synthesized clicks apply).

## 1. Setting / env var / flag choosing what a file-link click does: none found (read)
- Docs (code.claude.com/docs/en/fullscreen.md, fetched today): "Hold Cmd on macOS, or Ctrl on Linux and Windows, and click a URL or file path to open it. When Claude Code handles the click, file paths in tool output open in your file manager with the file selected." Viewer section: "To view a file from your working directory beside the conversation, click an underlined file path in Claude's reply or a file link in a tool call. You need a git repository and a terminal at least 110 columns wide, other than the VS Code integrated terminal. Requires v2.1.335 or later." Also: "In the VS Code integrated terminal and similar xterm.js terminals, Claude Code defers to the terminal's own link handler."
- Changelog 2.1.337: "Improved the file shown when you click a path: it scrolls to the end, ctrl+x tab lets you scroll and close it by keyboard, and paths in replies are underlined only where it can open"; 2.1.337 also "clickable file paths in a mod's Markdown".
- Settings reference index (first 100k chars): only `diffTool` (VS Code/JetBrains diff viewer), `externalEditorContext` (Ctrl+G), `footerLinksRegexes`, `prUrlTemplate`, `fileSuggestion`; nothing for the file viewer or link target. Not read: the last 385k chars of that page.
- Binary, `rg -a -o 'CLAUDE_CODE_[A-Z0-9_]+'` split and filtered on VIEW|OPEN|EDITOR|LINK|PANE|CLICK|FILE|MOUSE: no variable for file clicks. Only `CLAUDE_CODE_DISABLE_MOUSE` / `CLAUDE_CODE_DISABLE_MOUSE_CLICKS` (turn off all in-app clicks, so no viewer either, and the terminal's own link handling then applies), `CLAUDE_CODE_DISABLE_FILE_MENTIONS` (@-picker, unrelated). `$EDITOR`/`$VISUAL` is used only for transcript-mode `v` (docs) and Ctrl+G.
- Binary strings of the viewer exist ("click-to-view viewer refused", "repl_file_view", "File could not be read", "Too large to open") but the logic is not readable text; no option name found beside them.
- OSC 8: d.ts says a mod's `Link` is "an OSC 8 span on the terminal"; the engine's own file paths are not documented as OSC 8 `file://` links, and no setting selects that. Unknown.

## 2. Can a mod intercept the click or the viewer opening? Not for the engine's own file links (read)
- `ui.press` (UiPressArgument): "a press on a `Button` a render hook drew, or on an answered `Markdown` link". Only elements a mod drew.
- `ui.pointer` (UiPointerInput): `component: 'Backdrop'` only, type `click`.
- `ui.open` hook (PaneOpenArgs): the argument of `$.ui.open`, i.e. a mod's own panes. Nothing says the engine's file viewer goes through it.
- No `file.open`, `link.open` or viewer event found in `claude-code.d.ts` (grep: viewer, FileLink, openFile, file path, e.link).
- What a mod can do: `ui.render` on `AssistantMessage` / `ToolUse` / `ToolResult` may return its own tree. `Markdown` with `key` + `onLinkPress` (or `ui.press` with `e.link.href`) replaces what a plain single click on a link it drew does, so the handler could `$.process.run([...argv, path])` (process API exists, d.ts line ~5096). d.ts: "A press is a plain single click where the surface reports clicks (the fullscreen terminal): it opens nothing and lands once no double-click followed; a ctrl, alt or terminal-kept cmd click opens it as before." So the Ctrl-click (the documented Windows open gesture) still reaches the engine's behaviour. Links `https:`, `http:`, `file:` only; other schemes draw as text. `pressableLinks` limits which hrefs.
- Cost: a mod must redraw the whole message or row to own the link; whether a bare path such as `statusbar.py` in a mod's Markdown is made clickable and reaches `onLinkPress` (changelog 2.1.337 "clickable file paths in a mod's Markdown") is not stated in the d.ts. The mod would need to rewrite paths to `file:` links itself. Unproven.
- `AssistantMessage` props: `text` (markdown) rewritable via `next({...e, props})`; the engine still draws the rewrite with its own renderer, so engine path underlining and viewer click stay unless the mod returns its own tree.

## 3. Assistant text vs tool rows (read)
- Assistant text: `AssistantMessage` hook; own tree with Markdown+onLinkPress as above (terminal and every surface).
- Tool rows (Read/Edit results): `ToolUse` (call row) and `ToolResult` (result block, drawn from `output`) are hookable; a replaced tree can carry `Markdown`/`Button` with its own press. Which of the two draws the "file link" is not stated. `ToolGroup` (collapsed groups) also exists. Same limit: the engine's own link in an unreplaced row is not interceptable.

## Unknown
- Whether Ctrl vs plain click opens the viewer on Windows 2.1.346 (docs say viewer needs a git repo, 110 columns; docs name macOS Ghostty/Warp for Cmd-click).
- Whether a mod's `file:` link with `onLinkPress` really suppresses the viewer (probe needs a real click).
- Last 385k chars of settings-reference.md and the changelog beyond 100k not read.

Sources: https://code.claude.com/docs/en/fullscreen.md , https://code.claude.com/docs/en/changelog.md , https://code.claude.com/docs/en/settings-reference.md
