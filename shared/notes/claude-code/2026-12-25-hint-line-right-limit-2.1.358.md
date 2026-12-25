# Hint line right limit against the status line, Claude Code 2.1.358

For Doofess/better-tui#52. Probed 2026-12-25, Windows 11, by engine-scout.

Columns are 0-based and `end` is exclusive (last filled column = end - 1). `C` = terminal width.

## Answer

- A hook's own `PromptHint` tree can fill to **end `C-2`**, the same last column as the hook's status line (observed).
- The engine's dim `tail` can fill only to **end `C-3`**, one short (observed).
- `placeRow`: `columns - 4` can become `columns - 2`, if the mode label count is exact. **In default mode it is not** (below).
- `SessionMode` labels at the right never narrowed a hook's own tree; they cut the `tail`.
- `fitPieces`: cannot move up with it. It is already one cell too generous (below).

## Measured (observed)

| Mode | C | status line | own tree: last whole end | tail: last whole end |
|---|---|---|---|---|
| default | 60 / 100 / 136 / 200 | 2..C-2 | 58 / 98 / 134 / 198 | 57 / 97 / 133 / 197 |
| acceptEdits | 60 / 100 / 136 / 200 | 2..C-2 | 58 / 98 / 134 / 198 | 57 / 97 / 133 / 197 |
| bypassPermissions | 60 / 100 / 136 / 200 | 2..C-2 | 58 / 98 / 134 / 198 | 57 / 97 / 133 / 197 |

- Same at 100 in plan, auto and dontAsk (own tree and tail); with a draft typed; in shell mode (`!`, **tail only**: the own-tree limit was not reached there); during a turn (100 and 60); in the default (non-fullscreen) renderer (default and bypass, 100); and from about 1 s to 10 s after startup (bypass, 100).
- Own tree tried both as one `<Text wrap="truncate-end">` and as a row `Box` (Button + truncate-end Text), the plugin's two shapes: same limit.

## Past the limit (observed)

- Own tree, 1 cell over: cut with `…` at end `C-2`, one row.
- Own tree, 2 or 3 over: still cut, but the engine's mode label also loses its trailing space.
- Own tree, further over: the mode label wraps (`on ·` or `·` on a second row) and the footer grows by one row. Bypass mode: at C=60 from 4 over (3 did not); at C=100 not at 4 over, wrapped at 8 over. So a label count 19 cells short wraps the line.
- `tail`: cut with `…` at end `C-3`, one row, label intact.

## Mode label cells in front of the hook's own tree (observed, incl. the ` · `)

bypass 27, acceptEdits 21, auto 18, dontAsk 18, plan 17, **default 19** (`⏸ manual mode on · `). Shell mode draws no label: `! for shell mode` is the hint itself (the plugin reserves `LABEL_CELLS[mode]` there all the same, on the tail path, so it only errs short).

`LABEL_CELLS.default` in `register.tsx` is 0. The default mode's native hint here was `← for agents` (or empty), not `? for shortcuts`. The `? for shortcuts` hint was never seen in these probes (user settings excluded).

In the engine's kept line (the `tail` path), a hint that starts `(shift+tab to cycle)` follows the label with one space, no ` · `: the label is 2 cells shorter (bypass 25, acceptEdits 19). Other hints keep the ` · `.

## What draws at the right end

- `SessionMode`: "The dim mode labels at the right of the prompt footer (`focus`, `memory paused`), joined by ` & `" (d.ts, read).
- Probed by a hook adding labels to `SessionMode.modes` (observed; no real `/focus` or memory pause), bypass mode, C=100 and 60, with the status line's own tree full width (`C-4` cells), 30 cells, and an empty Box:
  - The hook's own `PromptHint` tree kept its limit `C-2` in all three: the labels never took its room.
  - Full-width status line: the labels sit on their **own row under the hint row**, ending at `C-2`.
  - Short or empty status line: with a short hint they sit at the right of the row **above** the hint row (the status line's); a wide hint line (end `C-4` or `C-2`) moves them under it, adding a row.
  - The **`tail` is cut shorter** by the labels' length, in all three; where the hint already fills that room, no tail is drawn.

| labels | C=100 tail end | C=60 tail end (hint `← for agents` or none) |
|---|---|---|
| none | 97 | 57 |
| `focus` (5) | 92 | 52 |
| `focus & memory paused` (21) | 76 | 36 |

  So tail end = `C-3 - len(labels)`. A mod can read `props.modes` in a `SessionMode` hook.
- `viewMode: "focus"` in flag settings drew no label (modes stayed `[]`).
- `/snow to turn off` draws above the prompt box, not on this row.
- Nothing appeared at the right end by itself in any run.
- Not triggered: `/rc active` (string in the binary, read; Remote Control was off in every probe), update, IDE and login notices (autoupdater off).

## `placeRow` and `fitPieces`

Code at `4996655` (read).

- `placeRow`: `end = columns - 4 - origin` is an absolute end of `C-4`, two short of the status line's `C-2`. That is the ticket's two cells. `columns - 2 - origin` ends both in one column. Same `end` bounds `under` and `bars` (`inRow`), so they gain the two cells too; their columns do not move.
- Condition: `label` exact. bypass, acceptEdits, auto, dontAsk, plan match the table.
- **Default mode: `LABEL_CELLS.default` must be 19** for a hint drawn behind the label. An idle hint of a pill alone (`1 shell`) takes `ownPill` and so `placeRow` (read). With label 0 the group overshoots about 17 cells today and 19 after the change; a probe Box of the pill's shape built that way in default mode wrapped the label onto two rows at both ends (observed, not with the plugin or a live pill). `? for shortcuts` was never seen, so the label drawn before it is unknown: do not apply 19 to it without seeing it.
- `cells = [...shown].length` counts code points. The shields (`U+F0BC5`, `U+26CA`, `U+265C`) are one cell each by `cellsOf` (read), so it is right today; `widthOf`/`cellsOf` would keep it right if a two-cell one came.
- `fitPieces(pieces, label + cells + 1, columns - 4)`: a width counted from screen column 2, so end `C-2` at an exact fit, **one past** the tail's `C-3`. It is reached only for non-plain hints (label with ` · `), so the last cell becomes `…`. `columns - 5` matches the engine, less the labels' length while `SessionMode` has any. Derived from the measured limits and the code; the plugin itself was not run.
- Default mode: `label` comes out 0 while 19 cells are drawn, so `fitPieces` allows about 19 cells too many there and the engine cuts the tail. Same derivation, not run.

## Not checked

- A live pill hint (`1 shell`); the plugin itself; macOS/Linux; widths under 60; real `/focus`, memory pause, Remote Control.
- A real window: whether Windows Terminal draws `⏵⏵`, `⏸` and the icon symbols at the cell widths ConPTY did, and the two right edges visibly line up. For the live checker, on the built change.

## Method

Real interactive TUI under a ConPTY harness (no window), bytes replayed onto a 30-row grid. `claude --model haiku --effort low --tools "" --no-chrome --strict-mcp-config --setting-sources project,local --disallowedTools Agent --settings <flag> --plugin-dir <probe mod> --permission-mode <mode>`, cwd `C:\dev\better-tui`. Flag file: empty `statusLine`, installed better-tui off, `prefersReducedMotion`. The probe mod draws a `columns`-cell ruler as the status line and, step by step, rulers of chosen ends in `PromptHint` (own tree or `tail`). Running turn: `ANTHROPIC_BASE_URL` at a local stub that never answers, `ANTHROPIC_AUTH_TOKEN=dummy` (stub log: only `/api/hello` and `/v1/messages`).

**Fallback:** the brief asked for a scratch `CLAUDE_CONFIG_DIR`. It stops at the folder-trust dialog, which a probe does not accept, so the runs used the real config from the trusted repo.

Harness: `C:\Users\Home Office\AppData\Local\Temp\claude\s\662140818372\scratchpad\scout-52\` (`probe.py`, `matrix.py`, `extra.py`, `reparse.py`, `render.py`, `mod\`, `out\`). An early renderer bug (SGR cleared the pending wrap) showed rows shifted to column 1; fixed, and all the numbers above are from the fixed renderer.

## Left on the real config

- Transcripts in `~/.claude/projects/C--dev-better-tui/` from the two turn probes (`b51345c5-d410-4545-8d38-dd3c2a66ffc0.jsonl`, `24a368ec-b78e-43de-bc71-7db7e0afd164.jsonl`; written times match the two runs), and their `say hi` prompts in `history.jsonl`.
- `known_marketplaces.json`: `claude-plugins-official` `lastUpdated` changed. `enabledPlugins` unchanged.
