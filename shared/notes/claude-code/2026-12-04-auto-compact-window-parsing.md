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
