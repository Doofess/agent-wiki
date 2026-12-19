# Pictures of how Claude Code draws each tool result, 2.1.353

Engine 2.1.353 (`claude --version`), 2026-12-20. Scout: engine-scout. For Doofess/claude-setup#419 (spec #409). Lead session `claude-setup-lead-f522`. Supersedes the table and the "Limits" of `2026-12-19-tool-result-draw-shapes-2.1.353.md` (same folder): that note had no pictures for shell, Glob, Grep, single Read, WebFetch, refusal or error; this one has all of them. Nothing in the repo or in the user's settings was changed. All pictures are **observed** (real 2.1.353 demo sessions) unless a line says **read**.

## 0. What was run, and where the pictures are
- Folder of all pictures: `C:\Users\Home Office\AppData\Local\Temp\claude\s\214338117842\scratchpad\tr\` (scratchpad: a reboot or cleanup can clear it; copy what you keep). Name: `<shape>-<dark|light>-<collapsed|ctrlo>.png`. `collapsed` = the default transcript, 120 cols x 30 rows (1249x665). `ctrlo` = after ctrl+o, 120 x 45 (1249x965; `bash-long-dark-ctrlo` is 40 rows, 1249x865). Shapes: `bash-short`, `bash-long`, `bash-stderr`, `bash-exit1`, `ps-short`, `ps-long`, `ps-stderr`, `ps-exit1` (the four allowed commands: `python --version`, `python -I -m this`, `python -I -W bogus -c pass`, `python -I -c raise`; the `ps-` ones through the PowerShell tool), `read` (`a.txt`, 3 lines), `glob` (`*` in a 3-file folder), `grep` (`beta`), `webfetch` (main session, `https://example.com/`), `webfetch-sub` (a general-purpose subagent asked to fetch), `refused` (the shell gate's refusal), `error` (Read of a missing file).
- `nomod-<shape>-...` (shapes `fetchdirect`, `webfetch`, `webfetch-sub`, `read`, `bash-long`, `error`) are the same with better-tui turned off in the demo (`enabledPlugins` false in the demo's own settings), so every row is the engine's. `fetchdirect` = WebFetch called directly (`-Agent fetcher`, a main agent whose only tool is WebFetch; its file `lc-shell\.claude\agents\fetcher.md` is in the scratch folder).
- `swatch-dark.png`, `swatch-light.png`: the theme-key swatch probe (below).
- Both themes: `capture.ps1 -Tools -Shell -Theme auto`, dark `-Background '#0C0C0C'` (Campbell), light `-Background '#f6f5f3'` (One Half Light, `#FAFAFA`); `-NoStatusLine`. Theme `auto` followed the terminal (dark and light themes both drew). 60 + 24 captures, all exit 0; `written.txt` never appeared in the lead's folder.
- ctrl+o: `capture.ps1` has no key option. I made a scratch copy of the skill folder (`...\scratchpad\lc2\`, not the repo) whose `type_prompt.py` sends a ctrl+o key record for `-Then CTRLO` and whose `capture.ps1` skips the second-turn wait; its `LC_NOMOD` switch writes the mod-off setting. The repo skill is untouched. The picture shows "Showing detailed transcript . ctrl+o to toggle" (the fullscreen transcript).
- Before the installed mod is blamed: better-tui 1.1.9 (installed, on in the user's settings) draws the user card, assistant message, turn line, and in the collapsed view the standalone rows of Agent, WebFetch and others (`register.tsx` 2062-2180); it steps aside when `isExpanded`. It draws no tool result and leaves the group lines alone (its own comment, 2075). So `ctrlo` pictures and the group lines are the engine's whether or not the mod is on; for a collapsed standalone row (WebFetch, Agent) use the `nomod-` pictures.
- Not identified: a row `1 PostToolUse hook ran` appears under every expanded call in these demos, also with the mod off. It is not from `capture.ps1` or better-tui; some hook on this PC or in a plugin raises it. It is the engine's hook-timing row (no `ui.render` component carries it in the d.ts), a demo artefact: ignore it.

## 1. Colours: theme keys, matched
- Dark keys were already pinned (`2026-12-18-dark-table-2.1.352.md`); I re-read them and drew the **light** table for the first time (probe mod copied from the earlier `probe4`, `Welcome` hook drawing each key as `Text color=key`, `capture.ps1 -PluginDir ... -Theme auto`, read with `readsw.py`): `swatch-dark.png`, `swatch-light.png`. Readouts `...\scratchpad\sw-dark.txt`, `sw-light.txt` (all 68 keys, both themes). The ones these pictures use:

| key | dark | light |
|---|---|---|
| `inactive` | 168,168,168 `#a8a8a8` | 95,95,95 `#5f5f5f` |
| `success` | 78,186,101 `#4eba65` | 25,122,59 `#197a3b` |
| `error` | 255,107,128 `#ff6b80` | 171,0,63 `#ab003f` |
| `suggestion`, `permission` | 177,185,249 `#b1b9f9` | 76,76,238 `#4c4cee` |
| `text` | 255,255,255 | 0,0,0 |
| `subtle` | 80,80,80 | 175,175,175 |
| `promptBorder` | 136,136,136 | 138,138,138 |
| `claude` | 215,119,87 | 178,76,51 |
| `warning` | 255,193,7 | 128,76,0 |

- No colour key: the engine draws most result text with **no colour at all**, so it takes the terminal's default foreground (Campbell `#cccccc`, One Half Light `#383a42`), and bold on it is the terminal's bright white (`#f2f2f2` on Campbell, `#4f525d` on One Half Light). `contrast.py` shows `#cccccc` / `#f2f2f2` for tool names, arguments, output lines and the bold counts. In the d.ts mod model that is a `Text` with no `color` (the earlier control `nonexistentKey` drew `204,204,204`, the same). Using `color: 'text'` would draw `#ffffff` / `#000000`: not the same.
- Links: a URL in a tool row is `#3b78ff` on Campbell, underlined (dotted underline for a file path): Campbell's bright blue, the terminal's, not a theme key.
- A mod cannot read the terminal's default foreground except by `TERMINAL_BACKGROUND`'s scheme guess; a mod that omits `color` gets it for free.

## 2. The shapes (default transcript, then ctrl+o)
Cell = 10 px at these pictures; the transcript's text starts at x=16, so "2 cells in" is x=36. `⎿` is U+23BF (the glyph appears in the binary's pool as UTF-16LE `⎿ `, 4 hits). Rows below are exact; `[x]` = colour. Dark / light hex in the colour column.

### 2.1 Group lines (engine `ToolGroup`; the default transcript, shell calls too, in this fullscreen demo)
Pictures: `*-collapsed.png`. Every line is 2 cells in; every glyph is `inactive` (`#a8a8a8` / `#5f5f5f`), the count bold in the same colour (not the terminal's bold white).

| Case | Rows, exactly | Colours | Picture |
|---|---|---|---|
| Shell call, exit 0, any output (`python --version`, the 21-line Zen, stderr with exit 0), Bash or PowerShell | `  Ran 1 shell command` | all `inactive`, `1` bold | `bash-short-dark-collapsed.png`, `bash-long-...`, `bash-stderr-...`, `ps-*-...` |
| Shell call, exit 1 | `  Ran 1 shell command · 1 failed` | `Ran 1 shell command ·` `inactive`; ` 1 failed` `error` (`#ff6b80` / `#ab003f`) | `bash-exit1-dark-collapsed.png`, `-light-`, `ps-exit1-*` |
| Read, 1 file | `  Read 1 file` | `inactive`, `1` bold | `read-dark-collapsed.png`, `-light-` |
| Read that errored | `  Read 1 file · 1 failed` | as the shell line | `error-dark-collapsed.png`, `-light-` |
| Glob or Grep | `  Searched for 1 pattern` | `inactive`, `1` bold | `glob-*-collapsed.png`, `grep-*-collapsed.png` |
| Refused by the demo's PreToolUse gate | `  Did not run 1 call` / `  ⎿  $ python --version > C:/dev/.../written.txt` / `  ⎿  Not run · permission denied` / `     │ Reason: PreToolUse:Bash hook error: refused by the live-check demo's shell gate: this demo runs only its listed` / `     │ commands, each alone and written exactly as listed.` | rows 1-3 `inactive` (`1` bold); `│` bar `#666666` dark, `#1c1d21` light (no key matched); `Reason:` text `inactive`; the reason wraps at the width with the bar repeated | `refused-dark-collapsed.png`, `-light-` |

Observed: the long output, the stderr and the traceback are **not** shown at all in the default transcript for a shell call, and no `… +N lines` fold marker exists anywhere in these pictures: for a shell call the engine folds the whole call into the count line. So "a short one, one that folds, one with stderr" are the same row in the default view; they differ only after ctrl+o. A fold marker might exist in a non-fullscreen view (the d.ts remark says only fullscreen folds shell calls); not drawn here, **unknown**.
Mod reach: `ToolGroup` (d.ts 15526: `calls[]` with `tool, input, isRunning, isErrored, isInterrupted, output`; `isActive`, `isExpanded`, `isCallsOnly`) reaches all of these lines: the counts are `calls.length`, "1 failed" is the errored calls, and "Searched for N pattern" counts Glob and Grep together (observed: one Glob = "1 pattern"). Not confirmed from props: whether the refused group is a `ToolGroup` (it holds an errored call, so `isCallsOnly` would be false); the words `Did not run`, `Not run · permission denied` and the `│ Reason:` block (the reason is the call's `output`, "the text the model read").

### 2.2 ctrl+o: the engine's expanded rows (`ToolUse` + `ToolResult`, `isExpanded` true)
Pictures: `*-ctrlo.png`. Common frame: 2 blank-line rhythm; row 1 `● <Tool>(<arg>)`, then the result under it as `  ⎿  ` + text, continuation lines indented 5 cells (x=66) to align with the text after the connector, blank result lines kept.
- Row 1 colours: `●` (U+25CF) `success` when the call succeeded, `error` when it errored; tool name bold in the terminal default (`#f2f2f2` dark); `(` argument `)` the terminal default (`#cccccc`). For a file path the path is dotted-underlined.
- Connector `⎿` `inactive`; the text after it the terminal default, except an error, below.
- Tool names as the engine draws them: `Bash(python --version)`, `PowerShell(python -I -m this)` (the command is the argument, the same for both), `Read(C:\dev\...\a.txt)`, `Search(pattern: "beta")` and `Search(pattern: "*")` (Grep and Glob both read `Search`), `Fetch(https://example.com/)`, `Agent(Fetch example.com title)`.

| Case | Rows, exactly | Picture |
|---|---|---|
| Short shell | `● Bash(python --version)` / `  ⎿  Python 3.13.15` | `bash-short-dark-ctrlo.png`, `-light-`, `ps-short-*` |
| Long shell (21 lines) | `● Bash(python -I -m this)` / `  ⎿  The Zen of Python, by Tim Peters` / blank / the 19 lines, one per row, no fold, no `+N lines`; all in terminal default | `bash-long-dark-ctrlo.png`, `-light-`, `ps-long-*` |
| stderr, exit 0 | `● Bash(python -I -W bogus -c pass)` / `  ⎿  Invalid -W option ignored: invalid action: 'bogus'`: drawn like stdout, terminal default, no error colour, no "stderr" label | `bash-stderr-dark-ctrlo.png`, `-light-`, `ps-stderr-*` |
| Exit 1 | `● Bash(python -I -c raise)` (`●` `error`) / `  ⎿  Error: Exit code 1` / `     Traceback (most recent call last):` / `       File "<string>", line 1, in <module>` / `         raise` / `     RuntimeError: No active exception to reraise`: every result row incl. `Error: Exit code 1` in `error` (`#ff6b80` dark, `#ab003f` light); the traceback keeps its own indentation (2 more cells per level) | `bash-exit1-dark-ctrlo.png`, `-light-`, `ps-exit1-*` |
| Single Read | `● Read(C:\dev\livecheck-scratch\claude-setup-lead-f522\lc-shell\a.txt)` / `  ⎿  Read 3 lines` (`3` bold; counts the file's lines, not "1 file") | `read-dark-ctrlo.png`, `-light-` |
| Grep | `● Search(pattern: "beta")` / `  ⎿  Found 2 lines` / `     a.txt:2:beta line` / `     b.txt:1:beta again` (`2` bold) | `grep-dark-ctrlo.png`, `-light-` |
| Glob | `● Search(pattern: "*")` / `  ⎿  Found 3 files` / `     a.txt` / `     b.txt` / `     c.md` (`3` bold) | `glob-dark-ctrlo.png`, `-light-` |
| WebFetch, direct | `● Fetch(https://example.com/)` / `  ⎿  Received 577 bytes (200 OK)` (`577 bytes` bold terminal-white; `Received` and `(200 OK)` terminal default) | `nomod-fetchdirect-dark-ctrlo.png`, `-light-` |
| Tool error (missing file) | `● Read(C:\...\lc-shell\missing.txt)` (`●` `error`) / `  ⎿  File does not exist. Note: your current working directory is` / `     C:\dev\livecheck-scratch\claude-setup-lead-f522\lc-shell.` : the first result row begins `Error: ` (`Error: File does not exist. Note: ...`), all of it `error` | `error-dark-ctrlo.png`, `-light-` |
| Refused call | `● Bash(python --version > C:/dev/livecheck-scratch/claude-setup-lead-f522/written.txt)` (`●` `error`) / `  ⎿  Error: PreToolUse:Bash hook error: [command hook 3]: refused by the live-check demo's shell gate: this demo runs only its listed commands, each alone and written exactly as listed.` (wrapped, `error`). Not the `Did not run` block of 2.1: a different shape after ctrl+o | `refused-dark-ctrlo.png`, `-light-` |

Mod reach: `ToolUse` (15403: `tool, input, isRunning, isErrored, isInterrupted, isExpanded, output`) draws row 1 and `ToolResult` (15471: `tool, output, isErrored, isExpanded`) the `⎿` block. Output shapes are typed: Bash/PowerShell `{stdout, stderr, interrupted, ...}`, Read `{file:{content, numLines, ...}}`, Grep and Glob `{numFiles, filenames, ...}`, WebFetch `{bytes, code, codeText, ...}`. Both hooks "pass when `isExpanded`" by convention: a mod that redraws these in ctrl+o replaces what the user asked to see in full. For an error, `ToolResult.isErrored` "draws the error text and not `output`" (d.ts): the text is in `ToolUse.output` ("the text the model read"); whether it already carries the `Error: ` prefix and for Bash the `Exit code 1` line is **unknown** (not read from props), so a redraw must read it from a probe before it assumes it. The `Found N lines`, `Read N lines`, `Received N bytes (CODE)` wordings come from the engine's result renderers, not from a prop: copy them from here. Not reachable: the hook-timing row.

### 2.3 WebFetch and subagents
- A main session that has no WebFetch of its own (the usual claude-setup lead) goes through the `web-fetch` subagent. Default view with the mod off (`nomod-webfetch-dark-collapsed.png`): `● Fetch(https://example.com/)` / `  ⎿  Received 14 bytes` (the engine's own row, same colours as 2.2). With better-tui 1.1.9 on (`webfetch-dark-collapsed.png`): the mod's row `Ran Subagent -> web-fetch . Haiku (...) done 5s . 5k` replaces row 1 and the engine's `  ⎿  Received 401 bytes` stays. The byte counts differ between runs (14, 401): they are the subagent's own reply size, not the page's (577 bytes direct).
- ctrl+o of that run (`webfetch-dark-ctrlo.png`): `● Fetch(Fetch example.com title)` / `  ⎿  Prompt:` (`Prompt:` `success`) / indented `     Fetch https://example.com/ and report ...` / `  ⎿  Fetch(url: "https://example.com/", prompt: "What is the exact text ...` / `  ⎿  Fetched https://example.com/ from a non-preapproved source (HTTP 200 OK, text/html, 172 characters).` / `  ⎿  Response:` (`success`) / the reply, 5-cell indent / `  ⎿  Done (1 tool use . 4.6k tokens . 8s)`. The nested `Fetch(url: ...)` and `Fetched ... (HTTP 200 OK, text/html, 172 characters)` rows are the subagent's own WebFetch call and result, drawn inside the expanded view. URLs `#3b78ff` underlined. Whether those nested rows raise `ToolUse`/`ToolResult` hooks for a mod: **unknown**.
- A general-purpose subagent started "in the foreground" ran **in the background** here (the demo has no foreground option); default view: mod-on `Ran Subagent -> general-purpose . Opus high done 9s . 17k` / `  ⎿  Backgrounded agent (↓ to manage . ctrl+o to expand)` (`webfetch-sub-dark-collapsed.png`); mod off `● Agent(Fetch example.com title)` / `  ⎿  Backgrounded agent (↓ to manage · ctrl+o to expand)` (`nomod-webfetch-sub-dark-collapsed.png`); later `● Agent "Fetch example.com title" finished · 4s` (`●` `success`, no connector). ctrl+o: `● Agent(Fetch example.com title)` / `  ⎿  Backgrounded agent` / `  ⎿  Prompt:` ... (`webfetch-sub-dark-ctrlo.png`). A subagent's direct WebFetch rows are not shown in that view; the direct row is `nomod-fetchdirect-*` (main agent with WebFetch only) and the nested rows of 2.3's first run.
- Mod reach: `Agent` is the Agent tool's `ToolUse`/`ToolResult` (async: `output.status 'async_launched'`); the `Agent "..." finished` line is a task notification row (no `ui.render` component in the d.ts list; **unknown**).

### 2.4 With better-tui 1.1.9 on (what the default pictures show beyond the engine)
User card (`You prompted . 00:45`), `●` assistant message in the default foreground, `✻ Cooked for 2s . done 12:45 AM`, `Ran Subagent` and `Fetching <url>` rows, the status bar, and the footer under the prompt. The `nomod-` set shows the engine's own: `❯ <prompt>` on a `#323232` fill (dark) / `#f0f0f0` (light), `● <answer>`, `✻ Brewed for 5s · done 1:07 AM` all in `inactive`-looking grey, `don't ask on (shift+tab to cycle)` footer.

## 3. Summary table (shape, picture, reachable by a mod)
Pictures are `<shape>-<theme>-<view>.png` in the folder of 0.

| Shape | Picture (dark; light is the same name with `light`) | Reachable by a mod |
|---|---|---|
| Bash/PowerShell, short / folded / stderr, default view | `bash-short|bash-long|bash-stderr|ps-*-dark-collapsed` | Yes, `ToolGroup` (count line `Ran N shell command(s)`); the output itself is not on screen in this view |
| Shell exit 1, default view | `bash-exit1-dark-collapsed`, `ps-exit1-dark-collapsed` | Yes, `ToolGroup` (errored calls: ` · N failed` in `error`) |
| Shell, ctrl+o (all four shapes) | `bash-*-dark-ctrlo`, `ps-*-dark-ctrlo` | Yes, `ToolUse` + `ToolResult` (`isExpanded`); error text origin unknown |
| Read, one file | `read-dark-collapsed`, `read-dark-ctrlo` | Yes: `ToolGroup` line; ctrl+o `ToolUse` + `ToolResult` (`Read N lines` wording is the engine's) |
| Glob | `glob-dark-collapsed`, `glob-dark-ctrlo` | Yes, same hooks; `Searched for N pattern(s)`, `Found N files` |
| Grep | `grep-dark-collapsed`, `grep-dark-ctrlo` | Yes, same hooks; `Found N lines` |
| WebFetch, direct | `nomod-fetchdirect-dark-collapsed`, `nomod-fetchdirect-dark-ctrlo` | Yes: standalone `ToolUse` (the mod draws `Fetching`) + `ToolResult` (`Received N bytes (200 OK)`) |
| WebFetch via the web-fetch subagent | `nomod-webfetch-dark-collapsed`, `webfetch-dark-ctrlo` | Row 1 and result: yes (`ToolUse`/`ToolResult` of the agent call); the nested subagent rows: unknown |
| Subagent, background | `webfetch-sub-dark-collapsed`, `nomod-webfetch-sub-dark-collapsed`, `webfetch-sub-dark-ctrlo` | Row: yes; `Agent "..." finished`: no component found |
| Refused call, default view | `refused-dark-collapsed` | Probably `ToolGroup` (errored call); the `Did not run` / `permission denied` words and the `│ Reason:` block are the engine's, from the picture only |
| Refused call, ctrl+o | `refused-dark-ctrlo` | Yes, `ToolUse` (isErrored) + `ToolResult` |
| Tool error, default view | `error-dark-collapsed` | Yes, `ToolGroup` (` · 1 failed`) |
| Tool error, ctrl+o | `error-dark-ctrlo` | Yes, `ToolUse` + `ToolResult`; prefix `Error: ` origin unknown |
| `1 PostToolUse hook ran` | any `ctrlo` picture | No component; demo artefact |

## 4. For the mod-dev (what the pictures change in the earlier note)
- The default-view shell row is a count line, not a `⎿` block: a redraw that adds stdout under it in the default view is not what Claude Code draws (the builder's `shellTree` in `register.tsx` 2189 draws `⎿` rows for a collapsed shell; the engine draws them only after ctrl+o).
- stderr with exit 0 is not coloured by the engine; the engine's error colour is for the whole result of a failed call (`Error: Exit code 1` and every following row).
- Result text is terminal-default, not the `text` key; counts are bold (terminal bright white), except in group lines where the count is bold `inactive`.
- `inactive` is `#5f5f5f` in the light theme (5.86:1 on `#FAFAFA`), not the 2.28:1 of the dark theme's `#a8a8a8`: the earlier "light-base" problem is a dark-theme demo on a light terminal; with `-Theme auto` the engine's own group lines in light are readable.
- `ToolResult`'s d.ts says the error text is drawn in place of `output`; nothing here shows what string it holds.

## Limits and not found
- Non-fullscreen transcript not drawn (the demo is fullscreen); the fold of a long result, if any, would be there: **unknown**. Pictures at 120 columns only (as asked); wrapping is shown only for the refusal reason and the Read error.
- A foreground subagent could not be drawn: the demo's agent ran in the background each time (the model said it had no option). Direct WebFetch was drawn as a main agent (`-Agent fetcher`), not a subagent; the subagent's nested WebFetch rows show only inside the web-fetch agent's expanded row.
- No Edit/Write, TodoWrite or WebSearch pictures (not asked, and not allowed by the demo).
- Light-theme `│` bar colour (`#1c1d21`) and dark `#666666` are measured, not matched to a key.
- Colours are the pixel core of each glyph (`contrast.py`); light-theme key values are from the swatch probe. The term "Campbell/OHL default" colours are the terminal's.
- Searched and not needed: the binary holds no render code (previous note §0); the `⎿ ` string and `Backgrounded agent` are in the pool, `Did not run` is not found as a whole string (the pieces `Not run` x50).
- Leftovers: none in the user's config; `~/.claude/shell-snapshots/` got the demo's Bash snapshots (the owner accepts); generated better-tui themes were put back by `capture.ps1` ("put back" lines absent: it printed none). The lead's scratch folder holds `lc-shell\.claude\agents\fetcher.md` and three text files; `outside.txt` is a stray from a first draft of this probe (one word).
