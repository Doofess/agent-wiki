# Auto-compact window parsing (engine 2.1.336, 2026-12-04)

Binary: C:\Users\Home Office\.local\bin\claude.exe. Probes: `claude -p --model sonnet|claude-sonnet-5-5 --permission-mode dontAsk --disallowedTools Agent --debug-file <log> "say ok" < /dev/null`, CLAUDECODE/CLAUDE_PID/CLAUDE_CODE_* stripped (the env var under test added AFTER the strip; first attempt wrongly stripped it). Debug line read: `autocompact: ... effectiveWindow=<window-20000>`. The user's ~/.claude/settings.json (top-level autoCompactWindow 300000) was loaded by every probe, so "falls back" shows as 280000.

## 1. Env var (observed + read)
Read: `oe(e){return Dyi(e,{bareThousands:!1})}`; `w0=1e5`; Dyi: suffix k=1000, m=1e6 via parseFloat*suffix, else `ny` (parseInt/RSl); bareThousands is false so no x1000; p<1e5 -> below_minimum; `Dus` returns w0 for below_minimum, undefined for unusable. Reviewer's quotes are accurate. (bareThousands:!0 appears only in telemetry `below_minimum_flag_accepts`.)

Observed (effectiveWindow = window - 20000):
- `=400`: stderr "CLAUDE_CODE_AUTO_COMPACT_WINDOW="400" reads as 400 tokens, so Claude Code treats it as the 100k minimum..." ; effectiveWindow=80000 (window 100000).
- `=99999`: same warning, 80000.
- `=400k`: 380000 (window 400000). `=0.4M`: 380000. `=1000000.0`: 980000.
- `=abc`: "isn't a usable size, so Claude Code ignores it"; fell back (280000).
Answer: bare 400 = 400 tokens clamped to 100000, NOT 400k. `400k` and `0.4M` = 400000.

## 2. Settings schema (observed + read)
Read: model entry `autoCompactWindow:ft([x("auto"),Ji()])`, `Ji=()=>C().int().min(w0).optional().catch(void 0)`; top-level `autoCompactWindow:()=>Ji().describe("Auto-compact window size")`. So top-level accepts ONLY an integer >= 100000 (no "auto"); the per-model entry accepts "auto" or such an integer. Anything else becomes undefined silently (no clamp, no warning), so lookup falls back.
Observed (flag --settings, model claude-sonnet-5-5, user top-level 300000):
- top 350000 -> 330000. top 150000 -> 130000.
- top "400k" -> 280000 (dropped, user's 300000). top "auto" -> 280000 (dropped). top "400000" (string) -> 280000 (dropped). top 400 (int) -> 280000 (dropped, NOT clamped to 100k).
- model 400000 (top 300000) -> 380000. model "auto" -> 380000 (model default 400k). model "400k" / "0.4M" -> 280000 = falls back to top-level 300000. model "400k" with top 350000 -> 330000.
Answer: yes to both. Strings like "400k"/"0.4M"/"400000" are dropped, falling back to the top-level value; the top-level uses the same Ji, with no "auto".

## Disagreements with claude-setup (read only, repo unchanged)
- install.ps1 ConvertTo-WindowTokens (~2176) and statusbar.py _parse_window (~185): the engine's settings schema drops every string, so "400k", "1M", "400000" in a settings file are windows only in our parser; the engine ignores them. Also "auto" at top level is accepted by ours, dropped by the engine.
- Bare number < 1000 as thousands (string or int): engine drops a settings value < 100000 entirely (falls back); ours turns 400 into 400000. In the env var, 400 means 100000 (clamp), ours 400000.
- Values 1000..99999 in settings: ours accepts; engine drops. In env var the engine clamps to 100000; ours uses the value as is (and statusbar's env parse).
- Env var suffix handling (k, m, decimals) agrees. Env "abc"/0: both ignore.
- Not checked: whether the engine accepts uppercase "K" (code lowercases the last char, so yes in env), "1,000" etc.

# Follow-up: reviewer's extra spellings (engine 2.1.336, 2026-12-04, observed + read)

Method as above: `claude -p --model claude-sonnet-5-5 --permission-mode dontAsk --disallowedTools Agent --debug-file <log> "say ok" < /dev/null`, CLAUDECODE/CLAUDE_PID/CLAUDE_CODE_* unset, then `export CLAUDE_CODE_AUTO_COMPACT_WINDOW="<v>"`, cwd a scratch folder. Script: scratchpad/acw2/probe.sh. Result = `effectiveWindow` in the debug log (window - 20000). The user's top-level 300000 loads too, so "ignored" = 280000.

Read (binary): `bn=/^[+-]?(\d+(\.\d*)?|\.\d+)[eE][+-]?\d+$/` (exponent form, Number() must be an integer); `Ge=/^[+-]?\d{1,3}([_,\u00A0\u202F ])\d{3}(?:\1\d{3})*$/` (digit groups, one separator kind throughout, then separators stripped); `RSl` (len<=32) tries bn then Ge; `ny(e)=RSl(trim)??parseInt(trim,10)`; `Dyi`: last char lowercased, m->1e6, k->1000 via `parseFloat(r)*suffix`, else `ny`; `Math.round`; must be a safe integer and >=1; <1e5 -> below_minimum (clamped to 100000 with warning).

| Value | Window used | Note |
|---|---|---|
| `400_000` | 400000 (eff 380000) | no warning |
| `400,000` | 400000 | no warning |
| `400 000` | 400000 | no warning |
| `1e6` | 1000000 (eff 980000) | |
| `4e5` | 400000 | |
| `+400000` | 400000 | |
| `400 k` | 400000 | parseFloat("400 k")=400, x1000 |
| `400abc` | 100000 (eff 80000) | parseInt gives 400, below min: stderr `reads as 400 tokens, so Claude Code treats it as the 100k minimum` |
| `100.0006k` | 100001 (eff 80001) | rounds, not truncates |
| `400K` | 400000 | |
| `0.4M` | 400000 | |
| `  400k  ` | 400000 | trimmed |
| `0.5` | ignored (eff 280000) | stderr `isn't a usable size, so Claude Code ignores it` (rounds to 1? no: p<1 is unusable; 0.5 parseInt=0) |
| `auto` | ignored (280000) | same "isn't a usable size" warning |
| `` (empty) | ignored (280000) | no warning |

Settings file (`--settings <scratch json>`, top-level key, no env var):
- `{"autoCompactWindow": 100000000000000000000}` -> effectiveWindow=280000: dropped (falls back to user's 300000), no warning.
- `9007199254740991` (2^53-1) -> 980000: kept, clamped to the 1M model window.
- `9007199254740993` (above 2^53) -> 280000: dropped.
So the cutoff is the safe-integer limit (schema `int()`), not the model window.

# Follow-up: shell env vs settings `env` entry (engine 2.1.336, 2026-12-04, observed)

Question: shell has `CLAUDE_CODE_AUTO_COMPACT_WINDOW=400000`; a `--settings` file has `"env": {"CLAUDE_CODE_AUTO_COMPACT_WINDOW": ""}` plus top-level `"autoCompactWindow": 300000`. Which window?

Answer: 300000 (effectiveWindow=280000). The empty settings entry hides the shell's 400000; it is not "unset", it overrides the shell value with "", which the engine ignores silently, so the top-level 300000 applies. Settings `env` beats the shell env. "abc" there overrides too (ignored with a warning, then 300000).

Method: script scratchpad/acw3/probe.sh: unsets every CLAUDE_CODE_* var plus CLAUDECODE/CLAUDE_PID, then exports CLAUDE_CODE_AUTO_COMPACT_WINDOW (only when a shell value is given), then
`claude -p --model claude-sonnet-5-5 --permission-mode dontAsk --disallowedTools Agent --settings <file> --debug-file <name>.log "say ok" < /dev/null`, and greps `effectiveWindow=` in the log (window - 20000). Model default window is 400000 (would show 380000). The user's own ~/.claude/settings.json (top-level 300000) also loads, same value as the scratch top-level, so 280000 = 300000 used.

Settings files (scratch): empty.json `{"env":{"CLAUDE_CODE_AUTO_COMPACT_WINDOW":""},"autoCompactWindow":300000}`; abc.json same with `"abc"`; control.json `{"autoCompactWindow":300000}`.

| Shell env | Settings file | effectiveWindow | Window | stderr |
|---|---|---|---|---|
| 400000 | empty.json (env "") | 280000 | 300000 | none |
| 400000 | abc.json (env "abc") | 280000 | 300000 | `CLAUDE_CODE_AUTO_COMPACT_WINDOW="abc" isn't a usable size, so Claude Code ignores it. Set it to a size of at least 100k...` |
| 400000 | control.json (no env entry) | 380000 | 400000 | none (shell env wins over top-level) |
| unset | empty.json | 280000 | 300000 | none |
| unset | control.json | 280000 | 300000 | none |

Reading: the engine merges settings `env` into process.env over the shell's value, so the shell value is gone before parsing; the warning for "abc" names the same var, confirming the settings value is what was parsed. Not checked: whether an empty entry also hides other CLAUDE_CODE_* vars the same way (assumed, same mechanism); project/local settings scopes.

# Follow-up: values that round up to the minimum (engine 2.1.336, 2026-12-04, observed + read)

Question: does `99.9996k` (99999.6 before rounding, 100000 after) warn, or pass silently at 100000?

Read: `if(p<w0)return{kind:"below_minimum",tokens:Math.min(w0-1,Math.round(p))}` compares the UNROUNDED p, so it is below_minimum; the clamp `Math.min(w0-1, ...)` caps the printed count at 99999. The window used is still w0 = 100000 (`case"below_minimum":return w0`).

Method: scratchpad/acw4/probe.sh (unsets CLAUDECODE, CLAUDE_PID, every CLAUDE_CODE_*, exports the var under test, then `claude -p --model claude-sonnet-5-5 --permission-mode dontAsk --disallowedTools Agent --debug-file <n>.log "say ok" < /dev/null`, stderr kept, `effectiveWindow=` grepped; window = effectiveWindow + 20000). Run from a scratch folder.

| CLAUDE_CODE_AUTO_COMPACT_WINDOW | effectiveWindow | Window | stderr |
|---|---|---|---|
| `99.9996k` | 80000 | 100000 | `reads as 99,999 tokens, so Claude Code treats it as the 100k minimum. Set it to a size of at least 100k, such as 200k or 200000, or unset it.` |
| `99999.4` | 80000 | 100000 | same, 99,999 tokens |
| `99999.6` | 80000 | 100000 | same, 99,999 tokens (bare uses parseInt, so 99999; the rounding never matters) |

Answer: the engine warns, and prints 99,999 (not 100,000); the window is clamped to 100000. The builder's reading is right. Not checked: a value whose rounded count is exactly 100000 but unrounded < 1e5 via other spellings (same code path, so same).

# Follow-up: non-integer exponent and sub-1 suffixed values (engine 2.1.336, 2026-12-04, observed + read)

Claims tested: (a) a non-integer exponent result (`1.5e0`) falls through to parseInt, giving 1, raised to 100000; (b) the engine rounds before its "at least 1" check, so `0.0007k` (0.7) becomes 1 and is raised to 100000, while `0.0004k` is ignored. Both are wrong.

Read (binary): `function RSl(e){if(e.length<=32){if(bn.test(e)){let n=Number(e);return Number.isInteger(n)?n:NaN}if(Ge.test(e))return parseInt(e.replace(Be,""),10)}return}` and `ny(e)=RSl(n)??parseInt(n,10)`. A matching exponent form with a non-integer value returns NaN, not undefined, so `??` does NOT fall through to parseInt. In Dyi: `if(!Number.isSafeInteger(Math.round(p))||p<1)return{kind:"unusable"}`: the "at least 1" test is on the unrounded p (Math.round appears only inside the safe-integer test, which NaN also fails).

Method: scratchpad/acw5/probe.sh (copy of acw4's): unsets CLAUDECODE, CLAUDE_PID and every CLAUDE_CODE_*, exports CLAUDE_CODE_AUTO_COMPACT_WINDOW="<v>", runs `claude -p --model claude-sonnet-5-5 --permission-mode dontAsk --disallowedTools Agent --debug-file pN.log "say ok" < /dev/null`, keeps stderr, greps `effectiveWindow=` (window = effectiveWindow + 20000; the user's top-level 300000 loads too, so ignored = 280000 / window 300000).

| CLAUDE_CODE_AUTO_COMPACT_WINDOW | effectiveWindow | Window | stderr |
|---|---|---|---|
| `1.5e0` | 280000 | ignored (300000 from settings) | `... isn't a usable size, so Claude Code ignores it. Set it to a size of at least 100k, such as 200k or 200000, or unset it.` |
| `4.00005e4` | 280000 | ignored | same "isn't a usable size" (40000.5 non-integer -> NaN) |
| `4e5` | 380000 | 400000 | none |
| `0.0007k` | 280000 | ignored | same "isn't a usable size" |
| `0.0004k` | 280000 | ignored | same "isn't a usable size" |

Answer: the reviewer is wrong on both counts. `1.5e0` is unusable (ignored with the warning), not 1 raised to 100000. `0.0007k` is unusable too (0.7 < 1 on the unrounded value), identical to `0.0004k`. Not checked: an exponent form that is integer but below 1e5 (e.g. `4e4`): by the same code it is below_minimum, clamped to 100000 with the "reads as 40,000 tokens" warning.
