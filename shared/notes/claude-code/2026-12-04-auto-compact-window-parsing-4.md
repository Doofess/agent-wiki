# modelSettings across sources: a higher source wins whatever the spelling (engine 2.1.336, 2026-12-04)

For PR #171 round 2. Follows `...-parsing-3.md`. Setup (scratch `acw8/`): cwd `acw8/` holds `.claude/settings.json` (project scope, the LOWER source); the HIGHER source is the `--settings <file>` flag layer; `--setting-sources project` keeps the user file out. Run: `claude -p --model claude-opus-5-5 --setting-sources project --permission-mode dontAsk --disallowedTools Agent --settings <file> --debug-file <n>.log "say ok"`; `effectiveWindow` = window - 20000. Priority: flag settings > project (read from `Jeo()`/`Bor()` order: later in the list overrides; observed below with same key both ways). Control: project file alone (300000) loaded, gave 280000.

Read (`mPn`): per source, in priority order low to high: `r` = that source's own winners keyed by canonical model (canonical-spelled key wins, else first); then `e={default, byModel:{...e.byModel,...r}}` (or, if that source sets a top-level autoCompactWindow, `byModel:r` ONLY: a higher source with a top-level value drops every lower source's per-model entries). So a higher source's entry for a model overrides a lower one's whatever the spelling. The reviewer's reading is right for entries; the top-level case is an addition (not probed here).

Observed (entry values chosen so applied window shows: 120000->100000, 200000->180000, 150000->130000, 250000->230000, 300000->280000):
| Case | Lower (project) | Higher (flag) | effectiveWindow | Winner |
|---|---|---|---|---|
| same key, control | claude-opus-5-5: 120000 | claude-opus-5-5: 200000 | 180000 | higher |
| same key, swapped | claude-opus-5-5: 200000 | claude-opus-5-5: 120000 | 100000 | higher (so flag > project) |
| 1 | claude-opus-5-5: 300000 | claude-opus-5-5[1m]: 200000 | 180000 | higher (200000), though the lower is the canonical key. (300000 used for the lower, not 400000, so it differs from the 380000 default.) |
| 2 | my-claude-opus-5-5: 150000 | claude-opus-5-5-20251101: 250000 | 230000 | higher (250000) |
| 3 | claude-opus-5-5-20251101: 250000 | my-claude-opus-5-5: 150000 | 130000 | higher (150000) |

Answer: within one source the tie-break of `-3.md` applies (canonical key, else first); across sources the higher-priority source's winner replaces the lower's for that model, in any spelling. Not probed: a higher source with a top-level `autoCompactWindow` (read: it discards lower sources' per-model entries), the user scope and local scope as the pair.
