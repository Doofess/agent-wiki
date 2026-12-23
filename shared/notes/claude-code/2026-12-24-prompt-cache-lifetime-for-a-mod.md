# What a mod can know about the prompt cache (Claude Code 2.1.357)

Date: 2026-12-24. Engine: 2.1.357. For Doofess/better-tui#30.

Sources: `claude-code.d.ts` 2.1.357 (line numbers below), docs `code.claude.com/docs/en/prompt-caching.md` and `statusline.md`, API prompt-caching page, live probes (`claude -p`, stream-json, real config, a probe mod loaded with `--plugin-dir` logging `$.session.usage().promptCache` on each event). Probe account: subscription within plan usage (inferred from the 1h default; no account file read).

## Headline: the engine already hands a mod the answer

**read** `SessionUsage.promptCache` (`SessionPromptCache`, d.ts 18048-18095), from `$.session.usage()`:

- `isWarm`: last request cached something and `expiresAt` still ahead.
- `expiresAt?`: `$.clock.now()` ms; absent when nothing is cached.
- `ttl`: `'5m' | '1h'`.
- `lastMissCauses?`, `recacheTokens?`.
- Absent before the main conversation's first response.

`session.measure` (d.ts 17754-17785) carries the same object and `changed` can name `promptCache`. The 2.1.353 d.ts (the plugin's minimum) has `SessionPromptCache`, `AgentRequest` and the usage split too (name matches only, shapes not diffed). better-tui already calls `$.session.usage()` after each main `turn.step` and on `session.measure` (`plugin/hooks/register.tsx` 1354, 1561, 1744).

Time left as a share: `(expiresAt - now) / (ttl === '1h' ? 3_600_000 : 300_000)`.

## 1. Which lifetime applies

**read** (docs, "Which TTL each request gets" and "Choose the TTL yourself"): per request, two buckets.
- Main conversation: 1h on a Claude subscription within included usage; 5m on usage credits, API key, cloud provider.
- Everything else (subagents, forks, compaction, titles): 5m, except some server-controlled helper requests.
- Precedence: `FORCE_PROMPT_CACHING_5M=1`; `CLAUDE_CODE_PROMPT_CACHE_TTL` / `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`; settings `promptCacheTtl` / `subagentPromptCacheTtl`; a subagent's `experimental.cacheTtl`; `ENABLE_PROMPT_CACHING_1H=1`; the default. The model does not decide the TTL per these docs; `DISABLE_PROMPT_CACHING*` turns caching off per model.

A mod does not need to work this out: `promptCache.ttl` says it. **observed**: `ttl:"1h"` by default; `ttl:"5m"` with `CLAUDE_CODE_PROMPT_CACHE_TTL=5m`.

Per response, `turn.step`'s `usage.ephemeral_5m_input_tokens` / `ephemeral_1h_input_tokens` (`TurnUsage`, d.ts 22391-22415) split the writes; present only when a write named its lifetime, so a pure cache read says nothing. **observed**: `[input 2, read 0, create 40137, 5m 40137, 1h 0]`; stream-json of a 1h session: `ephemeral_1h_input_tokens:19865`.

A mod can also read `$.env.get('<literal>')` and `$.settings.read({key:'promptCacheTtl'})` (d.ts 5243-5320), which would not show usage-credit fallback. `rateLimits` is separate; no overage flag was looked for beyond the miss cause `overage_changed`.

## 2. When the cache was last refreshed

**observed** `expiresAt` = request start + ttl (e.g. step began at 1798062930965, `expiresAt` 1798063230980 with 5m). The API page: lifetime counts from the request's start, and each read refreshes it.

Events: `turn.step` (main has no `agentId`; `usage` in the result, read `$.session.usage()` after `next`; take the time from `$.clock.now()` before `next`), `session.measure`, or simply `promptCache.expiresAt` on any redraw.

What moved the main `expiresAt` (**observed**):
| Request | Moves it |
|---|---|
| main step | yes |
| subagent step (haiku, own prefix, 5m) | no |
| `$.model.fork` | yes |
| `$.model.complete` | no |
| `/compact`'s summary request | yes |

A subagent's own cache is separate: `$.agent.list()[].lastRequest = { at, model, effort, cacheTtl }` (d.ts 539-570). **observed** `{"at":...,"model":"claude-haiku-5-5","effort":"low","cacheTtl":"5m"}`.

Not probed: the Agent tool's `fork` subagent type, `/btw`, session titles, `/recap`, progress summaries, idle precompute. **read**: docs put a fork on the parent's prefix (so it can refresh it) and `AgentRequest.cacheTtl` says "A progress summary reading the same prompt later renews it unseen". A mod cannot tell which side call moved `expiresAt`; it only sees the new value.

## 3. What the engine knows or shows about expiry

- **observed**: after expiry `isWarm:false`, `expiresAt` stays at the past value, and no `session.measure` was raised at the moment of expiry (60s ticks, 36s past). The mod needs its own timer (the d.ts example at 18062 does exactly this).
- **read** status line: `prompt_cache.expires_at`, `warm`; the script is rerun when a warm cache reaches `expires_at`. A mod is not the status line.
- **read** `PreModelSwitch`/`PostModelSwitch` hook inputs (d.ts 12590-12640): `prompt_cache_warm`, `cache_ttl`, `context_tokens`, `estimated_cache_write_usd`. **observed** `prompt_cache_warm:false` after expiry.
- **read** `SessionStart` on resume/fork (d.ts 18455-18478): `seconds_since_last_response`, `prompt_cache_likely_expired`, `context_tokens`, `estimated_cache_write_usd`.
- **read** miss causes `ttl_expired_5m` / `ttl_expired_1h` (d.ts 13232). **observed** not reported when the model also changed after expiry: only `model_changed`.
- **read** (binary strings, docs): idle compaction ("Compacted while idle, before the prompt cache expired", setting `idleCompaction`, 1h TTL) and a "Resume this conversation?" dialog once the cache has expired. Docs also describe `/usage`'s "Prompt cache (main)" line and a model-switch confirmation only while warm. Which `session.compact` trigger an idle compaction raises (`manual|auto|plugin|precompute`): not settled.

## 4. After /model, /clear, /compact, resume

All **observed** in `-p`:
- `/model`: `promptCache` unchanged (still `isWarm:true`, old `expiresAt`) until the next response, although the docs say the new model misses. `classic.PreModelSwitch`, `PostModelSwitch` and `command.run` fire. In one run the next response carried `lastMissCauses:["model_changed"]`, in another run none. A mod that wants "cold after /model" must infer it from the switch.
- `/clear`: `promptCache` absent until the next response; `classic.SessionStart` `source:"clear"`; no `session.measure` seen between.
- `/compact`: `expiresAt` moves (the summary request), `isWarm` stays true, `recacheTokens` absent until the next response; `session.compact` and `classic.SessionStart` `source:"compact"`. The docs: the conversation layer is rebuilt on the next request, the system prompt layer can still hit.
- Resume: `promptCache` absent until the first response, even resumed 12s after the last one. `classic.SessionStart` gave `seconds_since_last_response` and `prompt_cache_likely_expired:false`. A first resume with different flags read 0 (prefix differed), a second read 39602: "not expired" is not "will hit".
- Effort change (**read** docs): keeps the cache on the newest models with API key or subscription, not on others; fast mode toggles miss.

`changed` on `session.measure` did not include `promptCache` on the first measurement of a session (although the object was there) nor on the compaction's measurement (although `expiresAt` had moved). Compare `expiresAt` itself rather than rely on `changed`.

## Not settled
- Usage-credit fallback to 5m, API key and cloud accounts: docs only.
- Interactive-only paths: `/btw`, titles, idle compaction, the `/model` picker, an interactive `/resume` of an expired session.
- Whether `promptCache` is right on 2.1.353 at run time (types only).

## Commands
Probe mod and logs: session scratchpad `cache-probe/` (not durable). Runs: `claude -p --model sonnet --permission-mode dontAsk --allowedTools "Read" --disallowedTools Agent --input-format stream-json --output-format stream-json --verbose --plugin-dir <mod> --debug-file <log>`; the subagent run allowed `Agent` with a haiku/low `--agents` entry. `/model` in `-p` said "for this session only"; user settings unchanged.
