# Does `$.session.usage({ breakdown: 'summary' })` give the auto-compact point? (Claude Code 2.1.358, 2026-12-25)

**Partial.** Stopped early for a Claude Code restart. For Doofess/better-tui#51. By engine-scout.

## Answer so far
**Yes for a configured window; not at `session.start` when nothing is configured.**
- `context.breakdown.rawMaxTokens` is the window Claude Code uses, whichever `modelSettings` key, settings source or env variable gave it. The bug case gives 400000, `autocompactSource` 'settings'.
- `autoCompactThreshold` = `rawMaxTokens` - 33000 in every case with auto-compact on (**observed**). It is absent when auto-compact is off.
- With no value set (or an entry `"auto"`), `session.start` answers 1000000 / `model-default`; after the first request it answers 400000 / `experiment`, while the engine's own log said `effectiveWindow=380000` for that request. So the pre-first-response figure can be wrong there.
- **Not shown:** that the threshold is on the `context.tokens` scale (the compaction-trigger runs did not run). Equality with better-tui's `window - HEADROOM` is arithmetic only.

## Method (observed unless marked)
- One scratch `CLAUDE_CONFIG_DIR` and cwd per case, no login, a localhost stub of the Messages API (`ANTHROPIC_BASE_URL`, dummy key, reply usage input 1000, output 5). Real config untouched.
- `claude -p` stream-json, `--permission-mode dontAsk --disallowedTools Agent --strict-mcp-config --setting-sources user,project,local --plugin-dir <probe mod>`, prompt "say ok". `flag` = `--settings` file.
- The probe mod logs the breakdown with `$.ui.log(..., {to:'debug'})`. The debug log redacts the value of a key named `tokens`.
- Harness, all under `C:\Users\Home Office\AppData\Local\Temp\claude\s\726967674634\scratchpad\autocompact-probe\`: `mod\hooks\register.tsx`, `stub.mjs`, `run.mjs` (`node run.mjs <name> '<case json>'`), `cases.sh` (every case's JSON), `results.txt`, `cases\<name>\debug.log`. The scratchpad may be cleared by a restart.

## Cases (observed, 2.1.358, 2026-12-25)
`O` = `opus` {400000, effort high}; `X` = `claude-opus-5-6` {effort high}; BUG = top 300000 + X + O, user settings. Model `opus` (claude-opus-5-6) unless said; `context.window` 1000000 in all. Values are the same at `session.start` and after the first response unless two are shown (`then`).

| case | set | rawMaxTokens | source | threshold |
|---|---|---|---|---|
| bug | BUG | 400000 | settings | 367000 |
| toponly | top 300000 | 300000 | settings | 267000 |
| none | nothing | 1000000 then 400000 | model-default then experiment | 967000 then 367000 |
| autoentry | top 300000, `opus` "auto" | 1000000 then 400000 | model-default then experiment | 967000 then 367000 |
| env250 | BUG, env 250000 | 250000 | env | 217000 |
| env500k | BUG, env `500k` | 500000 | env | 467000 |
| envbad | BUG, env `abc` | 400000 | settings | 367000 |
| exactown | top 300000, exact {200000}, O | 200000 | settings | 167000 |
| user-opus_flag-exact | user O, flag exact 200000 | 200000 | settings | 167000 |
| user-exact_flag-opus | user exact 200000, flag O | 400000 | settings | 367000 |
| user-opus_project-exact | user O, project exact 200000 | 200000 | settings | 167000 |
| user-exact_local-opus | user exact 200000, local O | 400000 | settings | 367000 |
| user-opus_flag-top | user O, flag top 250000 | 250000 | settings | 217000 |
| user-opus_project-top | user O, project top 250000 | 250000 | settings | 217000 |
| off-setting | BUG + `autoCompactEnabled:false` in settings.json | 1000000 | auto | absent |
| off-global | BUG, `autoCompactEnabled:false` in `.claude.json` | 1000000 | auto | absent |
| off-DISABLE_AUTO_COMPACT | BUG, env =1 | 1000000 | auto | absent |
| off-DISABLE_COMPACT | BUG, env =1 | 1000000 | auto | absent |
| over | top 2000000 | 1000000 | settings | 967000 |
| haiku (claude-haiku-5-5) | top 400000 | 400000 | settings | 367000 |
| sonnet (claude-sonnet-5-6) | top 300000, O | 300000 | settings | 267000 |

- Off: `isAutoCompactEnabled` false, `autoCompactThreshold` absent, `rawMaxTokens` falls back to the model's window (the configured 400000 is not reported), source `auto`.
- The engine's `effectiveWindow=` log line (on cases with auto-compact on) = the window - 20000, so threshold = effectiveWindow - 13000.
- `context.tokens` is absent at `session.start`, 1000 after the first response (the stub's input, without its 5 output tokens). `apiUsage` summed 1005. `totalTokens` (the breakdown's estimate, about 19900) does not follow either: use `context.tokens`, not `totalTokens`.
- `breakdown.model` was the resolved id (`claude-opus-5-6`), equal to `$.session.model()`.
- The bare `$.session.usage()` carries `context.window` (the model's 1000000), never the compaction window.

## Availability and cost
- **Observed:** the call answers with a breakdown at `session.start`, before any request, before each step, after it, at `turn.complete`, and in a plugin command.
- **Observed cost:** first call in a session 190 to 230 ms; 11 warm calls 2 to 9 ms each. Bare `usage()` 0 to 2 ms. Scratch config (no memory files, MCP or user skills) and a near-empty conversation: a lower bound.
- **Observed:** no request is sent. The stub saw only `/api/hello` and the one `/v1/messages` of the turn, across 20+ summary calls per case.

## 2.1.353 (read)
`SessionContextBreakdown`, `SessionContextUsage`, `SessionUsage`, `SessionUsageArgs`, `ContextBreakdownDetail`, `ContextWindowSource` are identical in the four 2.1.353 `claude-code.d.ts` copies under `%LOCALAPPDATA%\Temp\claude\bundled-skills\2.1.353\` and in 2.1.358's. Types only: no run on 2.1.353.

## Still unmeasured, and how
Run from the harness folder above (`node run.mjs ...`; JSON in `cases.sh`).
1. **Where compaction really fires (the scale).** `cases.sh` lines `trig-366000`, `trig-367500`, `trig-small-166000`, `trig-small-167500`: look for `COMPACT` in the `requests:` line.
2. **No stub** (does a custom base URL change window or source): `cases.sh` line `nostub`.
3. **Cost on a long conversation:** a `run.mjs` case with many large `steps` strings, then `"/bdprobe"`; read `BD-BURST-END`.
4. **After `/model` and `/autocompact`, mid-session:** a `run.mjs` case with `steps` `["say ok","/model sonnet","/bdprobe","/autocompact 200k","/bdprobe"]` (and a `{"write":{...}}` step to edit the settings file). `/autocompact` writes only the scratch config. This is headless; an interactive session was not probed (no TTY; a scratch interactive session would meet a trust prompt).
5. **What his account gets with no value set:** `experiment` / `clientdata` may depend on the account; a no-login run cannot show it.

## Notes for the design
- The `bug` case ran the summary call in `session.start` with nothing configured wrong; only the unconfigured cases change after the first request, so re-read after each step (the bar already gathers there).
- With auto-compact off there is no threshold: the meter needs its own fallback.

## Leftovers
None in the real config. Probe processes stopped by PID. The harness and scratch configs stay in the scratchpad (dummy key only).
