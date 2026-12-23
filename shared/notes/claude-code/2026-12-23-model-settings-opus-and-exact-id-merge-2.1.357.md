# `opus` and exact-id `modelSettings` entries in one file merge key by key (Claude Code 2.1.357, 2026-12-23)

For Doofess/claude-setup#524. By engine-scout. Follows `2026-12-23-opus-5-6-keys-and-claudeai-sync-floor-2.1.357.md`. Every claim: 2.1.357, 2026-12-23, **observed**.

## Answer
- Two entries in the same user `settings.json`, `opus` and `claude-opus-5-6`, merge **key by key**. The exact entry wins on the keys it holds; the `opus` entry supplies the keys it leaves out. File order made no difference.
- The asked case (`opus` {400000, effort}, exact {effort only}): window 400000, effort from the exact entry.
- `opus` alone: both its window and its effort apply to Opus 5.6.

## Method
- One scratch `CLAUDE_CONFIG_DIR` per case, no login, holding only the case's `settings.json` (`"model": "opus"`). Empty scratch cwd.
- `claude -p --setting-sources user --permission-mode dontAsk --disallowedTools Agent --debug-file <log> "say ok" < /dev/null` (c7: plus `--model claude-opus-5-6`), with `CLAUDECODE`, `CLAUDE_PID`, `CLAUDE_EFFORT` and `CLAUDE_CODE_*` (bar `PLUGIN_DIRS`) removed.
- Read `effectiveWindow=` (value minus 20000) and `dispatching to firstParty model=` from the log, `perTurnEffort` from the transcript. Every run dispatched `claude-opus-5-6`, ended "Not logged in", and left its `modelSettings` unchanged, order included.

## Results
`O` = `"opus": {"autoCompactWindow": 400000, "effortLevel": "low"}`; `X` = `"claude-opus-5-6": {"effortLevel": "high"}`; `W` = `"claude-opus-5-6": {"autoCompactWindow": 200000}`. Top-level `autoCompactWindow` 300000 unless said. Unset effort is medium.

| case | modelSettings, in file order | effectiveWindow | effort |
|---|---|---|---|
| c0 | `{}` | 280000 (top-level) | medium |
| c1 | O | 380000 | low |
| c1b | O with `"high"` | 380000 | high |
| c2 | X | 280000 | high |
| c3 | O, X | **380000** | **high** |
| c4 | X, O | 380000 | high |
| c5 | O, W | 180000 | low |
| c5r | W, O | 180000 | low |
| c6 | O, X, no top-level | 380000 | high |
| c6r | X, O, no top-level | 380000 | high |
| c7 | O, X, `--model claude-opus-5-6` | 380000 | high |
| c7r | X, O, `--model claude-opus-5-6` | 380000 | high |

## For #524
- A template `opus` entry {`autoCompactWindow`: 400000, `effortLevel`: "high"} still supplies 400000 on a PC whose own `claude-opus-5-6` entry holds only an effort level, and that PC's effort level wins (inferred from c3/c4 for a file holding both; how `install.ps1` merges the file was not checked).
- A person's own exact-id window also wins over `opus` (c5).
- The reverse does not hold: a person's own `opus` entry loses to a template exact-id entry on the keys that entry holds (follows from c3 to c5).

## Not shown
- Logged-in and interactive runs (the earlier note: window application matched between logged-in and no-login runs for an exact key).
- `opus` in one settings source and the exact id in another. The 2.1.336 cross-source reading in engine-facts was not re-checked.
- `maxEffortLevel`, and `"auto"` as a window.
- The resolver's code: the binary searches showed no readable source for it.

## Leftovers
None in the real config: every run used a scratch config folder, removed afterwards.
