# Auto-compact window, round 2: null env, Opus 5.5, modelSettings key matching (engine 2.1.336, 2026-12-04)

Follow-up to `2026-12-04-auto-compact-window-parsing.md` (Write cannot append, so a new file). For claude-setup #166 items 1-4 and #168.

Method: scratchpad `acw6/probe.sh`: unsets CLAUDECODE, CLAUDE_PID, every CLAUDE_CODE_*, then `claude -p --model <m> --setting-sources project --permission-mode dontAsk --disallowedTools Agent --settings <file> --debug-file <n>.log "say ok" < /dev/null`, stderr kept, `effectiveWindow=` grepped (window = value + 20000). NEW: `--setting-sources project` leaves out the user's ~/.claude/settings.json, which has top-level 300000 AND `modelSettings.claude-opus-5-5.autoCompactWindow: 400000` (that entry would have faked every Opus result). Isolation checked: sonnet-5-5 with `{}` gave 380000; with user settings loaded 280000. All values observed unless marked read.

## 1. settings.json `env` with null / number / true (observed)
Settings file `{"autoCompactWindow":300000,"env":{"CLAUDE_CODE_AUTO_COMPACT_WINDOW":<v>}}`, model claude-sonnet-5-5:

| env value | effectiveWindow | Window | stderr |
|---|---|---|---|
| `null` | 280000 | ignored (top-level 300000) | `CLAUDE_CODE_AUTO_COMPACT_WINDOW="null" isn't a usable size, so Claude Code ignores it. Set it to a size of at least 100k, ...` |
| `true` | 280000 | ignored | same, with `"true"` |
| `150000` (number) | 130000 | 150000 | none |
| `"150000"` (string, control) | 130000 | 150000 | none |
| no env (control) | 280000 | 300000 | none |

Answer: the env schema coerces every scalar to a string. null becomes "null" and the engine warns at every start (so the -Check row should fail a null as an ignored value); a number is its decimal string and works; true becomes "true" and warns. Not probed: a nested object/array value.

## 2. Opus 5.5 window (observed)
- Nothing set (user settings excluded, `{}`): effectiveWindow 380000 = window 400000. Same with `--model claude-opus-5-5[1m]` and no entry: 380000.
- Entry `"autoCompactWindow": "auto"` on claude-opus-5-5: 380000 = window 400000. Entry 400000: 380000. Entry 200000: 180000 (so the probe can see an entry).
Answer: yes, Opus 5.5 "auto" and the unset default are both 400000. The -Check row should pass "auto" for Opus 5.5 (and sonnet-5-5, per the earlier note); for a model whose default is not known to us, it stays unverifiable. Not probed: other models' defaults, the 1M-context default for Opus (the `[1m]` run with nothing set was still 400000).

## 3. Match direction (observed + read)
Read: model entries are keyed through `mP(key)` when settings load (`mPn`: `r[mP(g)]=window`, an exact-key spelling wins over a canonicalised one), and the running model is looked up as `byModel[mP(model)]` (`settingsKey:mP(e)`). So BOTH sides are canonicalised, which is not what statusbar.py does. Inside: `Ao(e)=e.replace(/\[(1|2)m\]/gi,"")`, then `trim().toLowerCase()`, then a model-family resolver (`BR`/`eyn`).

Observed, entry value 200000 (eff 180000 = applied; 380000 = not applied), entry key -> running model:
- `claude-opus-5-5[1m]` -> `claude-opus-5-5`: applied. `claude-opus-5-5` -> `claude-opus-5-5[1m]`: applied. `[1m]` -> `[1m]`: applied.
- `claude-opus-5-5-20251101` -> `claude-opus-5-5`: applied. `claude-opus-5-5-20991231` -> `claude-opus-5-5`: applied (any date, not a real one only).
- Running a dated id (`claude-opus-5-5-20251101`, with or without `[1m]`): rc=1 (the API refuses the id) but the window line still printed, entry applied for `claude-opus-5-5`, the same dated key and `-20991231`.
- Control, no match: keys `claude-opus-4-5`, `claude-opus-5`, `claude-opus-5-50`, `sonnet` -> not applied (380000).
Answer: the engine matches in BOTH directions: an entry's key is canonicalised, and so is the running model. `install.ps1`'s row (strips each entry's key) is the right direction; `statusbar.py`'s `compact_window` (strips only the running model's id, looks up the raw key) is wrong for an entry keyed `...[1m]` or `...-YYYYMMDD`.

## 4. Case and digits (observed): the engine is looser than a strip
- `claude-opus-5-5[1M]` key -> running `claude-opus-5-5`: applied. Running `claude-opus-5-5[1M]` with key `claude-opus-5-5`: applied. Key `[1M]` with running `[1m]`: applied. So `[1M]` is stripped (the regex has the `i` flag): case-insensitive. Keys `CLAUDE-OPUS-5-5` and `Claude-Opus-5-5[1m]`: applied (lowercased).
- Digits: key `claude-opus-5-5-` + 8 fullwidth digits, + 8 Arabic-Indic digits, + 7 digits, + 9 digits: ALL applied. So there is no `\d{8}$` strip at all; the resolver finds the model id inside the string.
- Also applied: `claude-opus-5-5[2m]` (the strip is `[12]m`), `claude-opus-5-5[1m` (unclosed), `claude-opus-5-5-foo`, `my-claude-opus-5-5`, and the alias key `opus` (resolves to Opus 5.5 today). Not applied: `claude-opus-5-5-0` is untested; `claude-opus-5-50` is not applied (a digit after the 5-5 ends the match).
Answer: not case-sensitive; the date strip is not a digits-only rule either, because anything after `claude-opus-5-5` that is not another digit still resolves. #166 item 4's premise (use `-creplace` / `[0-9]{8}` to match the engine) is therefore wrong: the engine ignores case and does not need an ASCII-digit date. Matching it fully means resolving the family, not stripping a suffix.

## What this means for claude-setup (read only, repo unchanged)
- `install.ps1` ~207: keep stripping the entry's key, but make the strip case-insensitive (the current `-replace` already is, matching the engine; do NOT switch to `-creplace`), and accept `[2m]`. `\d{8}` matching non-ASCII digits agrees with the engine (which accepts them, and more).
- `statusbar.py` line 167-168 `re.sub(r"-\d{8}$", "", re.sub(r"\[1m\]$", ...))` is case-sensitive and applied to the running model only. To agree with the engine, apply a case-insensitive `\[[12]m\]` strip (anywhere, not only at the end) plus lowercase and the date strip to BOTH the running model and every entry key, and prefer an entry whose raw key equals the model (engine: exact spelling wins over a canonicalised one).
- Row for null: fail it ("null" is warned and ignored). Row for numeric env: pass (works). Row for "auto" on opus-5-5: pass, window 400000.
- Not checked: tie-breaking when two entries canonicalise to the same key in different spellings within one file (read: the exact spelling wins, else the first seen); whether the `[1m]` model's default ever exceeds 400000 on another account/plan.
