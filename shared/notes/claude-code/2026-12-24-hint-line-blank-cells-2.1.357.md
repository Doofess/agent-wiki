# Hint line blank cells, Claude Code 2.1.357 (2026-12-24)

For Doofess/better-tui#36. Which blanks survive in a mod's rewrite of `PromptHint`'s `hint` and `tail`.

## Answer

- Every run of whitespace in a rewritten `hint` or in `tail` is drawn as one U+0020. NBSP, figure space and en space are no exception.
- For two blank cells after a symbol, in both props: `symbol + U+0020 + U+2800 + word` (braille blank). `symbol + U+2800 + U+2800 + word` also works and gives no wrap or split point.
- A hook's own `<Text>` (not passed through `next`) keeps two ordinary spaces. It gives up the engine's live pills.

## Method

Observed, in an interactive session under a ConPTY harness (no window), bytes read and replayed. `claude --model haiku --effort low --no-chrome --permission-mode dontAsk --disallowedTools Agent --strict-mcp-config --settings <flag> --plugin-dir <probe mod> --debug-file <log>`, cwd `C:\dev\livecheck-scratch\better-tui-lead-8ef5\hint-blanks`, 120, 60 and 150 columns, installed better-tui off in the flag file, empty status line. No prompt sent. The mod stepped through marked strings on a timer. All idle: a running turn was not tested. Harness, mod and bytes: `...\scratchpad\hint-blanks\` (`drive.py`, `analyze.py`, `mod\`, `out\`).

## 1. Two ordinary spaces (both props): squeezed to one (observed)

- Sent in `hint` and in `tail`: `|a  b|...|m   n|...`. Bytes written by the engine: `#01|a b|c d|e f|g h|i j|k l|m n|...`. The squeeze is before the terminal, not ConPTY's.
- Leading blanks of either string are lost too: `"  #15|..."` and `"\u00a0\u00a0#17|..."` were drawn as `· #15|` and `· #17|`, with the one space of the engine's ` · `.
- Width: the engine lays out the squeezed text. A long `wd<sp><sp>` repeat fills the row to the same end column as the other long strings, then `…`.
- Where the squeeze is: not found. The d.ts `PromptHint` entry says `hint` is "Read from the drawn line the way the screen reader reads it, one space between parts" (read) and says nothing about `tail`'s spaces. The binary's UI code is bytecode: searches for `PromptHint`, `isShellMode`, `.tail,` and `? for shortcuts` found no readable source. That it acts like a JS `\s+` replace is inferred from the set below.

## 2. U+00A0 (both props): not kept (observed)

Each of these was drawn as ONE ordinary space: `sp+sp`, `sp+NBSP`, `NBSP+NBSP`, `NBSP+sp`, one NBSP (as U+0020). So neither `symbol, space, U+00A0, word` nor `symbol, U+00A0, U+00A0, word` gives two cells.

## 3. Other blanks (both props, observed)

- Squeezed to one space like U+0020: U+2007, U+2002 (each doubled, and mixed with a space), U+202F, U+2009, U+3000, U+FEFF (each doubled).
- Drawn as visible inverse text `<U+200B>`, so unusable: U+200B, U+2060, U+034F, U+3164, U+FFA0, U+180E, U+200D, U+200E, U+00AD.
- An ESC sequence (`\x1b[0m`) in `hint`: the hook is skipped. Debug log: `ui.render hook skipped: threw blanks: next() passed an argument with a props.hint with a control character`.
- **U+2800 is kept**, as written, alone, doubled or beside a space: bytes `\uf132\u2800\u2800word`, `\uf132 \u2800word`, `A\u2800 \u2800C`.
- Width: counted as one cell. A long `wd⠀⠀` repeat is cut at the same column as `wdxx` in both props at 120 and 60 columns (the `wdxx` string is the control).

## 4. Truncation and wrapping (observed)

- A kept U+00A0 does not occur, so there is nothing for it to change.
- With U+2800: the line is cut with `…` exactly as with letters. It was not seen to wrap. At 60 columns an overlong `hint` pushes the mode label `don't ask on` onto two rows, with `wdxx` too, so the length does that, not the blank.

## A hook's own Text (observed, `hint` row only)

Returning `<Box flexDirection="row"><Text>#03|G  word|a\u00a0\u00a0b|   three|end</Text></Box>` drew all of it as written: two spaces, two NBSPs, three spaces. better-tui's `placeRow` path is of this kind (read, `register.tsx` around line 2690 in worktree `agent-a73491ea66134228a`).

## For the plugin

- `tail`: `symbol + " \u2800" + word`. Its own `.replace(/ {2,}/g, ' ')` leaves U+2800 alone (read).
- `hint` passed through `next` (the shield before a plain or engine hint): the same.
- `hint` drawn as the hook's own Text: two U+0020 are enough.
- `[...shown].length` counts U+2800 as 1, which matches the engine (inferred from 3).

## Not checked

- Pixels: bytes only. That U+2800 looks empty depends on the font (some draw hollow dots), and a screen reader may announce it. Worth a live-checker picture in a Nerd Font and in Consolas.
- A running turn (`isWorking`), and whether `hintPieces` / `isPlainHint` treat U+2800 as the plugin expects.

## What the probes left (real config)

- `~/.claude/projects/C--dev-livecheck-scratch-better-tui-lead-8ef5-hint-blanks/` with `d24bf78f-a427-44f3-9675-00bc18cceb38.jsonl` and `f73840fb-79d7-458d-a795-a20bb4e4b8e4.jsonl`.
- A project entry `C:/dev/livecheck-scratch/better-tui-lead-8ef5/hint-blanks` in `~/.claude.json`.
- `~/.claude/plugins/known_marketplaces.json`: `claude-plugins-official` changed (the first compare showed only `lastUpdated`). `enabledPlugins` unchanged.
- `~/.claude/history.jsonl` has no `hint-blanks` entry.
- The probe subfolder under the lead's livecheck folder was removed.
