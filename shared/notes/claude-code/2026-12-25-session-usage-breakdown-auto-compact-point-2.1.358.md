# Does `$.session.usage({ breakdown: 'summary' })` give the auto-compact point? (Claude Code 2.1.358, 2026-12-25)

For Doofess/better-tui#51. By engine-scout, two runs. All findings are 2.1.358, 2026-12-25, headless (`claude -p` stream-json), against a stub API unless said. **Observed** = a probe ran. **Read** = text only.

## Answer
- **Yes.** `context.breakdown.rawMaxTokens` is the window Claude Code uses; `autoCompactThreshold` = that - 33000 with auto-compact on; absent with it off (**observed**).
- **The threshold is not compared with `context.tokens` alone.** Compaction fires when `context.tokens` + the last response's output tokens + Claude Code's estimate of the messages added since >= `autoCompactThreshold` (**observed**). A meter on `context.tokens` can be below 100% when it fires.
- **Changes:** `/model` and `/autocompact` show on the very next call. A hand edit of `autoCompactWindow` never showed in that session, and the engine itself kept the old window. `autoCompactEnabled` edited by hand does show (**observed**).
- **Cost:** about 200 ms for the first call in a process (with an API key), 2 to 16 ms after, at 420k tokens too (**observed**).
- **Auto-compact off:** prompts are refused at model window - 23000 (977000 of 1M; 177000 of 200k), whatever window is configured (**observed**).

## For a meter that re-reads after each step
- Limit (on): `autoCompactThreshold`. Limit (off): `rawMaxTokens` - 23000.
- Count after a response: the sum of `breakdown.apiUsage` (input + cache read + cache write + output) = `context.tokens` + output. That is the trigger's count before anything new is added.
- Count with new messages (before a step): `breakdown.totalTokens` + the last response's `apiUsage.output_tokens` matched the trigger in the one real compaction (367501 + 5 = `pre_tokens` 367506). `totalTokens` holds added messages, not output. Caveat: when the reported usage was tiny (1000), `totalTokens` was the larger local estimate (about 20000).
- Read the limit from the breakdown each time, not from the settings files: after a hand edit the files and the engine disagree.
- Nothing configured, with an API key: `session.start` says 1000000 / `model-default`; `before-step` of the first turn already says 400000 / `experiment`.

## Trigger (observed)
Window 400000 (the bug case), threshold 367000. One run each: turn 1's reply reports the usage, turn 2's prompt is checked against it. The debug line `autocompact: ... level=ok|warn|compact` gives the decision.

| input | cache read + write | output | turn 2 prompt | level |
|---|---|---|---|---|
| 366000 | 0 | 5 | "again" | warn |
| 366900, 366980, 366990 | 0 | 5 | "again" | warn |
| 366995, 367000, 367500 | 0 | 5 | "again" | compact |
| 363000 | 0 | 5000 | "again" | compact |
| 361000 | 0 | 5000 | "again" | warn |
| 2 | 340000 + 24000 | 5 | "again" | warn |
| 2 | 340000 + 24000 | 5000 | "again" | compact |
| 350000 | 0 | 5 | 30000 chars (total 358314) | warn |
| 350000 | 0 | 5 | 100000 chars (total 377720) | compact |

- The cache pair read `context.tokens` 364002 (all input kinds), `apiUsage` sum 364007 and 369002, `totalTokens` 364003 before the second step.
- With history (4 turns first, then 367500): a real compaction, `compact_boundary` `trigger: auto`, `pre_tokens: 367506`.
- With one exchange only, compaction failed (`compact_error: too_few_groups`) and the request was sent anyway.
- The log's `effectiveWindow` = window - 20000, so threshold = effectiveWindow - 13000.

## Auto-compact off (observed unless marked)
Bug-case settings plus `autoCompactEnabled:false`; breakdown `raw=1000000 src=auto`, no threshold.
- A refused prompt: result `is_error`, "Prompt is too long", `terminal_reason: blocking_limit`, no `/v1/messages` request.
- 1M model (`claude-opus-5-6`): input + 5 output: 976990 and lower accepted (380000 too, so the configured 400000 is not used); 976994, 976995, 976999, 977000 refused. Output counts: 971000 + 5000 output accepted, 972000 + 5000 refused.
- 200k model (`claude-haiku-4-5`): 176000 accepted, 177000 refused.
- `DISABLE_COMPACT=1` and `DISABLE_AUTO_COMPACT=1`: 977500 refused. `CLAUDE_CODE_BLOCKING_LIMIT_OVERRIDE=400000`: 500000 refused.
- `/context` when refused: `Tokens: 977k / 1m (98%)`, `977.5k / 1m (98%)`, `177k / 200k (89%)`. The denominator is the model's window.
- **`/context` leaves out output,** so a refusal can come below a displayed 977k: with 972000 + 5000 output the prompt was refused while `/context` showed `972k / 1m (97%)`.
- With auto-compact on, `/context`'s denominator is the compaction window (`3.3k / 400k` after a compaction).
- Warning: **read** only. The binary has `Context low (` ... `% context used`; it is interactive UI, and its threshold with auto-compact off is unmeasured (headless logs no level when off).
- Not checked: a model whose max output is under 20000.

## No stub, custom base URL (observed)
| run | `session.start` | at the first turn |
|---|---|---|
| nothing set, no key, real URL | 1000000 model-default | unchanged ("Not logged in"), `effectiveWindow=980000` |
| nothing set, dummy key, real URL | 1000000 model-default | 400000 experiment, `effectiveWindow=380000` |
| nothing set, dummy key, stub URL | 1000000 model-default | 400000 experiment |
| bug case, with or without stub | 400000 settings | unchanged |

- The custom base URL changes neither window nor source. A 4 s wait changes nothing: the change comes with the first turn, not with time.
- What differs in the no-key run is having no key: both reach the same auto-compact check. The cause is unknown.
- `experiment` showed although the Bootstrap fetch failed (401).
- **The dummy key `sk-ant-probe-dummy` reached api.anthropic.com:** in the real-URL keyed run, and in stub runs too, whose debug log shows a Bootstrap fetch failing 401 although the stub only answers 200 or 404. No real credentials were used.

## Cost on a long conversation (observed)
`autoCompactWindow` 1000000; the stub reports input = request bytes / 4. Two shapes: 8 prompts of 200000 chars (ctx 418751) and 400 prompts of 4000 chars (ctx 427833). Each then resumed 3 times with `--continue`.

| call | ms |
|---|---|
| first in a new process, `session.start`, long history loaded (6 runs) | 199 to 211 |
| same, empty conversation (2 live runs) | 208, 209 |
| first call, no key (2 runs, empty conversation) | 8, 19 |
| `before-step` with new content | 3 to 16 |
| `after-step`, just after the conversation changed | 3 to 8 (408 calls live) |
| unchanged, bursts of 11 | 2 to 10 |

- The summary call sent nothing to the API base URL: no `count_tokens`, no other request there. (`/context` does send `count_tokens`.) Traffic that bypasses the base URL, such as the Bootstrap fetch, is not visible to the stub.
- A logged-in session's first call is unmeasured. A scratch config has no memory files, MCP or user skills.

## Changes mid-session (observed, headless)
Bug case unless said. Sampled at once, after a sleep, and after a turn.

| change | next call |
|---|---|
| `/model sonnet` ("for this session only") | at once: 300000, threshold 267000, `claude-sonnet-5-6` |
| `/autocompact 200k` | at once: 200000 / 167000; writes `modelSettings."claude-opus-5-6".autoCompactWindow` to user settings |
| hand edit of the `opus` entry's window, the top-level window, the exact-id entry's window, or adding a window where there was none | never (5 to 15 s and a further turn); log says `Settings changed from userSettings`; engine's `effectiveWindow` unchanged |
| the same (top-level window), then `/clear` | still the old window |
| the same (`opus` entry), then `/model sonnet`, `/model opus` | still the old 400000 |
| hand edit `autoCompactEnabled:false` | not within 10 ms; after 3 s: 1000000 / `auto`, no threshold (file watcher logged it after 1 s) |
| start off, edit to on with a new window | on again, with the window read at start (400000), not the new 250000 |

- A new process (`--continue`) reads the files afresh: inferred, not run for this.
- Interactive sessions were not probed: whether they also ignore a hand-edited window is unknown.

## Settled cases, first run (observed)
`O` = `opus` {400000, effort high}; `X` = `claude-opus-5-6` {effort high}; BUG = top 300000 + X + O, user settings. Model `opus` unless said; `context.window` 1000000 in all.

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
| off (setting, `.claude.json`, `DISABLE_AUTO_COMPACT`, `DISABLE_COMPACT`) | BUG + off | 1000000 | auto | absent |
| over | top 2000000 | 1000000 | settings | 967000 |
| haiku (claude-haiku-5-5) | top 400000 | 400000 | settings | 367000 |
| sonnet (claude-sonnet-5-6) | top 300000, O | 300000 | settings | 267000 |

- `context.tokens` is absent at `session.start`; after a response it is the input side (with cache) without output.
- `breakdown.model` is the resolved id, equal to `$.session.model()`. The bare `$.session.usage()` carries `context.window` (the model's), never the compaction window.

## 2.1.353 (read)
`SessionContextBreakdown`, `SessionContextUsage`, `SessionUsage`, `SessionUsageArgs`, `ContextBreakdownDetail`, `ContextWindowSource` are identical in 2.1.353's and 2.1.358's `claude-code.d.ts`. Types only.

## Unmeasured
- What the owner's account gets with no value set: `experiment` / `clientdata` may depend on the account.
- Interactive sessions: hand edits, the "Context low" warning.

## Method and leftovers
- One scratch `CLAUDE_CONFIG_DIR` and cwd per case, no login, `--permission-mode dontAsk --disallowedTools Agent --strict-mcp-config`, probe mod logging with `$.ui.log(..., {to:'debug'})`.
- Harness: `C:\Users\Home Office\AppData\Local\Temp\claude\s\662140818372\scratchpad\scout-51\autocompact-probe\` (`run.mjs <name> '<case json>'`, `stub.mjs`, `show.mjs <name>`, `cost.mjs`, `trig.sh`, `off.sh`, `cases\<name>\debug.log`).
- Real config untouched. No leftovers but the scratchpad (dummy key only).
