# Links and file paths: how Claude Code 2.1.358 draws them, and what a plugin can change

Engine 2.1.358, 2026-12-26. Follows 2026-12-14-file-link-click-external-app.md (2.1.346). **observed** = a probe ran, **read** = text only, **unknown**.

## Method (and its limits)
Interactive `claude` under a headless Windows pseudoconsole (ctypes ConPTY; no window, no click), 140x60 (one run at 90), fullscreen, the user's config (better-tui 1.2.6 installed, theme custom:better-tui-dark). Raw bytes parsed for SGR and OSC 8. ConPTY re-encodes sequences. Replies were made once and redrawn with `--resume --fork-session` under other env. Terminal kinds were simulated by env only (`WT_SESSION` = "Windows Terminal"; `TERM=xterm-256color`, `COLORTERM=truecolor`, no WT/TERM_PROGRAM = "Marshell"). Keys sent to the headless pty: ctrl+o only. Trusted folder C:\dev\scout-scratch\better-tui-lead-ee01-links (removed) and the main checkout read-only. Harness: scratchpad links-probe/ (pty.py, vt.py, run.py, probe/).

## How hyperlink support is decided (observed, except where said)
| Environment | md link `[mdlink](url)` |
|---|---|
| `WT_SESSION` set | label only, OSC 8, colour ANSI 12 |
| `TERM_PROGRAM=ghostty`, `iTerm.app` 3.5.0, `TERM=xterm-kitty`, `LC_TERMINAL=iTerm2` | same |
| Marshell env, with or without `MARSHELL_TAB_ID` | `mdlink (url)`, text colour; the URL itself still wrapped in OSC 8 (https only) |
| `TERM_PROGRAM=vscode` 1.99.0, `WezTerm`, `VTE_VERSION=7600` | as Marshell |
| XTVERSION reply `xterm.js(5.5.0)` | as Marshell (debug log: "terminal identified as xterm.js(5.5.0)") |
| `FORCE_HYPERLINK=1` (process env, `--settings` `env`, or a mod's `$.env.set` in `session.start`) | label only, OSC 8, `file:` too |
| `FORCE_HYPERLINK=0` under `WT_SESSION` | `mdlink (url)`, no OSC 8 at all |

Docs env-vars.md (read, agrees): "`FORCE_HYPERLINK` | Set to `1` to enable clickable OSC 8 hyperlinks when your terminal supports them but isn't auto-detected... Set `0`, `false`, `no`, or `off` to render all of them as plain text."
The code is compiled, so the full allowlist is unknown. No mod API says whether links are supported (d.ts grep).
The owner's screenshot (`#55 (url)`, URL dashed-underlined) matches the Marshell row exactly.

## Q1. Replies (observed; same in git checkout and non-git folder, 140 and 90 columns)
| Written | Supporting terminal (WT) | Marshell env |
|---|---|---|
| bare https URL | OSC 8, ANSI 12 | OSC 8, text colour |
| `[label](https)` | label, OSC 8, ANSI 12 | `label (url)` |
| `[label](file:///C:/...)` | label, OSC 8 file:, ANSI 12 | `label (file:///...)`, no OSC 8 |
| `[label](relative/path)` | label, OSC 8 with the relative string (not a file: URI), ANSI 12 | `label (relative/path)` |
| URL in backticks | code colour + OSC 8 | same |
| bare path: relative, `./`, Windows absolute, `/c/...`, `:line` | plain text, no link, no underline | same |
| path in backticks, also `:line` | code colour only | same |
| path that does not exist | plain text | same |
No SGR underline is emitted on any link; any underline is the terminal's own.
**Differs from the docs** ("click an underlined file path in Claude's reply"): no reply path was underlined or linked in any run of this harness, including the git checkout at 140 columns right after a Read of README.md (the reply named it). Why is unknown (flag, or something the harness lacks). Owner check.

## Q1. Tool rows (observed)
- Engine rows, WT: path in `Read(…)` (ctrl+o), `Update(…)`, `Write(…)` and in `Wrote 1 line to …` is OSC 8 `file:///`, no colour, no underline. `Fetch(url)`: no link. Folded reads: `Read 2 files`, no path.
- Engine rows, Marshell env: no OSC 8 on any of them.
- With better-tui: `Edited <path>` and `Wrote <name>` rows have **no link** (the mod draws plain Text), so in a supporting terminal the engine's file link is lost. The `Wrote 1 line to …` result line keeps it. `Fetched <url>` has none, as the engine's. Full-view Read rows stay the engine's (register.tsx/results.tsx, read).
- In Marshell an uncut path or URL in those rows is visible text, so Marshell's own matchers should open it on Ctrl+click (read; see Q5). One shortened by the mod's `cut()` won't match.

## Q2. Theme (observed)
- Links: ANSI 12 (bright blue slot) under dark themes, ANSI 4 under light. None of the 17 keys tested changed it (probe theme with a distinct colour per key; diff keys not tested; built-in dark and light). The base (dark/light) and the terminal's own palette move it.
- Inline code (and a backticked path or URL): `permission`. Reply bullet: `text`. Mod rows use the mod's own palette.

## Q3. AssistantMessage hook (observed with a probe mod)
(a) Rewrite `text` through `next`:
- Icon before a link, label replaced by a short one, bare path turned into `[path](file:///…)`: all drawn by the engine's renderer with OSC 8 and ANSI 12; bullet kept.
- ctrl+o shows the **rewritten** text too (the d.ts says the stored message is unchanged; `/copy` not run: read, "A rewrite changes the drawing and leaves the stored message alone").
- In Marshell env a new link shows as `path (file:///…)`, a shortened one as `short (full-url)`: worse than no rewrite, unless hyperlinks are on.
- Colour of links alone: not any arbitrary colour. ``[`label`](url)`` draws in the code colour (`permission`) instead of blue, OSC 8 kept; `**[x](url)**` and headings add bold.
(b) Own tree:
- `Text color=… > Link`, or `Link > Text color underline`: any colour and underline. A bare `Link` has neither.
- `Markdown` in an own tree: engine colours, ANSI 12 links fixed, no colour prop. Lost: the `●` bullet, and the OSC 8 on a backticked URL (in the engine's drawing, absent in the mod's Markdown).
- A mod's `Link`/`Markdown` goes through the same support check: Marshell env draws `label url(dim)` (OSC 8 on the URL for https, none for file:), `press (url)`.
- Read only (d.ts): `Markdown` uses the reply's "own renderer, links, tables, fences"; own tree loses the `· summary` mark; `onLinkPress` answers a plain click in fullscreen, ctrl-click "opens it as before". Unknown: selection, streaming in an own tree.

## Q4. Streaming (observed)
- On Sonnet, ~4300 characters took ~10 s to generate and appeared **all at once** at the end, with and without better-tui and any probe hook; no partial reply text was drawn. Why is unknown (the d.ts mentions a streaming preview for fences). Owner check: do long replies stream on his screen.
- A rewriting hook that first awaits three `$.fs.stat` calls was called **2 times** per block (3 to 24 ms each, from `ui.render settled` debug lines), in WT and Marshell env. The text reached the screen in one frame, already rewritten: no flicker or shift. Resume first paint also already carried the rewrite.
- (An earlier run saw 18 calls: an artifact of the probe's `$.ui.log` rows redrawing the transcript. A mod that logs from this hook will see the same.)

## Q5. Opening (mostly read; no click made)
- Docs fullscreen.md: Ctrl-click a URL or path on Windows. Tool-output paths "open in your file manager with the file selected". Reply paths open in the in-app viewer (git repo, 110 columns). "In the VS Code integrated terminal and similar xterm.js-based terminals, Claude Code defers to the terminal's own link handler." Plain vs ctrl, which program: unknown.
- How xterm.js is told apart: observed that an XTVERSION reply is logged as the terminal's name; `TERM_PROGRAM=vscode` logs `terminal=vscode`. Marshell sets `TERM` and `COLORTERM` only, and I found no XTVERSION reply in @xterm/xterm 6.0.0 `src/common` (grep, read), so Claude Code probably does not know Marshell is xterm.js. It may then act on a ctrl-click Marshell also acts on. Owner check.
- Marshell (C:\dev\Airport, read):
  - `terminal/urlLinks.ts` `webLinkHandler`: OSC 8 opens http/https only, on Ctrl+click; side pane or browser.
  - `terminalOptions` sets no `allowNonHttpProtocols`, so xterm 6.0.0 `OscLinkProvider` drops `file:` and relative OSC 8 links. The cells are still drawn dashed-underlined (`AttributeData`: `urlId` -> `DASHED`): looks like a link, and the OSC 8 itself opens nothing.
  - `urlLinks` provider: bare http/https text, Ctrl+click.
  - `pathLinks.ts` + `preview/pathCandidates.ts`: the **visible text**, only existing files (`server/files.rs` `resolve_one`), Ctrl+click opens the side pane, underline on hover only. Handles `:line:col`, `(line,col)`, relative, `C:\`; not paths with spaces; a glyph glued to the path breaks it.

## Q6. Existence check (observed)
`$.fs.stat(path)` / `$.fs.exists(path)`: 1 to 58 ms each, an upper bound (measured during overlapping redraws). A whole hook with three stats settled in 3 to 24 ms. Relative resolves against the session cwd. `/c/dev/...` resolves to `C:\c\...` (ENOENT); `file.md:2` is ENOENT (strip the suffix). Returns `kind`, `isLink`. Cache results; skip UNC paths before any call (docs: opening one can send credentials).

## Design options (WT = supporting terminal, M = Marshell as it is today)
1. **Turn hyperlinks on in Marshell.** `FORCE_HYPERLINK=1` in Marshell's session env (beside `COLORTERM`, `server/sessions.rs` ~1035), in the user's settings `env`, or by the plugin (`$.env.set`, e.g. when `MARSHELL_TAB_ID` is set; an existing value, `0` above all, must win). WT: no change. M: label-only blue links, dashed underline, long URLs hidden. Risk: tool subprocesses inherit it; on a terminal with no OSC 8, labels would hide URLs; file: links still need the visible path (or a Marshell change).
2. **Rewrite replies**: existing paths only, `[visible path](file:///abs)`, URL labels shortened; must skip fences, inline code it does not mean to link, and existing links. WT: blue (or code colour), clickable (what a file: click opens: unknown). M without 1: must not rewrite (mod mirrors the env check), so no change there. M with 1: blue, dashed; the label must be the path text so Marshell's matcher opens it. Cost: stats with a cache; ctrl+o shows the rewrite.
3. **Own tree**: WT: any colour and underline. M without 1: `label url` appended. Loses the bullet, the backticked-URL link, the summary mark, and needs its own markdown layout. High cost.
4. **Tool rows**: wrap the mod's detail in `Link` (file: or https) with its own colour and underline. WT: restores the lost link, full colour control. M without 1: must stay plain Text (colour and underline still possible; Marshell opens visible uncut paths), else the URL is appended. M with 1: coloured link; dashed file: cells open through the path matcher only if the visible text is the path.

## Leftovers and checks
- Transcripts, debug state and `~/.claude.json` project entries for C:\dev\scout-scratch\better-tui-lead-ee01-links and C:\dev\better-tui. `enabledPlugins` and `known_marketplaces.json` unchanged. Probe folder removed.
- **Side effect:** the harness dropped `TERMINAL_BACKGROUND`, and probe sessions rewrote `~/.claude/themes/better-tui-dark.json` for another background: replies drew code in `#b1b9f9` instead of `#b9c1ff` from ~11:56 to ~12:03. It was back to `#b9c1ff` at its last write, 12:04:22 (which session wrote that: unknown); the later runs, with `TERMINAL_BACKGROUND=#242424`, left it byte-identical. The user's own open sessions may have redrawn in those colours meanwhile.

Sources: https://code.claude.com/docs/en/fullscreen.md , https://code.claude.com/docs/en/env-vars.md
