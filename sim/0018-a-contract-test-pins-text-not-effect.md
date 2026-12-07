---
id: 0018
name: a contract test pins a setting's text, not what the engine does with it
opened: 2026-12-01
---

## Attempt 1 (2026-12-01, marshell)
- what: two of marshell's settings get a test of their effect beside the text pin. (a) `.claude/settings.json` lists the three `.mcp.json` servers in `disabledMcpjsonServers`; the contract test asserts every `.mcp.json` name is listed, and a live check in a fresh bypass-mode lead session confirms no project server loads while each roster agent still gets its inline servers. (b) The pre-merge gate's command no longer swallows its exit status; the contract test asserts that, and a payload test with the gate's script missing expects a refusal. `CLAUDE.md:128` and `AGENTS.md:84` are corrected to match. In the fix spec of marshell's setup-review round 1.
- why: marshell setup-review round 1 ([the round's page](../marshell/2026-12-01-setup-review-round-1.md)), four factors. #251's contract test checked that `settings.json` held no MCP approval keys and that the gate had `onFailure: block`, and both passed while neither held: Claude Code 2.1.333 approves pending project servers by itself under `bypassPermissions` with `skipDangerousModePermissionPrompt` (both set on the desktop), and the gate's `; exit 0` meant `onFailure` never fired. The scout's note `docs/research/2026-12-01-mcp-disable.md` (branch `research-mcp-disable`, e7a848b5) read the disable order in the binary.
- predicted: after the fix merges, the lead's first session in marshell lists no `mcp__webview`, `mcp__context7` or `mcp__microsoft-learn` tools, the live checker and a builder still list theirs, and marshell's setup-review round 2 finds no setting whose test passes while its effect is missing.
- accepted: yes, by the user, 2026-12-01 ("Fail closed"; the shared summary for the MCP fix).
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@df841296.
- observed: due at the lead's first marshell session after the fix merges. Not yet seen on 2026-12-01 (Claude Code 2.1.333): the session that merged #274 started at 13:03, before the fix, and still had the three servers' tools after `/clear` and `/login`, since neither restarts the process. In it, `claude mcp list` run from the integration worktree at ec7bd7c6 printed "No MCP servers configured". The check needs a new `claude` process. 2026-12-01, lead part held (Claude Code 2.1.333): the lead's first new `claude` process after the merge, a bypass-mode session in the worktree `fix-heredoc-wrapped-shell` at Doofess/marshell@d39a398b, listed 0 `mcp__` tools, deferred tools included. Same session, agent part held: the `setup-writer` spawned for #265 item 1 listed its inline servers' five tools (`mcp__context7__resolve-library-id`, `mcp__context7__query-docs` and three `mcp__microsoft-learn__microsoft_*`). Still due: marshell's setup-review round 2.
- status: current

## Attempt 2 (2026-12-01, omnichannel-platform)
- what: no test pins agent-file, settings or instruction text. Seams: the hook suite (`pnpm test:hooks`) with allow and deny payloads and a lock contention test; a live proof of each agent in a fresh session as the only check of roster shape (#264); CI's own run for the Android job. Spec #251 as published.
- why: matches the record: the lead cited sim 0018 at the spec and the user chose the seams (recommended option); marshell's #250 contract test passed while its settings had no effect.
- predicted: setup-review round 1 finds no setting whose test passes while its effect is missing, and the #264 live proof shows every roster agent's tools, MCP servers and guards as its file says.
- accepted: the user, 2026-12-01 (the setup spec: "Seams", recommended option, after the lead cited sim 0018).
- provenance: omnichannel-platform, lead, claude-opus-5-5, spec #251 and #264 (merge commit not on the page).
- observed: 2026-12-01, held and paid off: #264's live proof found the lead still loading context7 from the main checkout's `.mcp.json` one folder up (Claude Code reads parent folders' `.mcp.json`), an effect a text test of the worktree's `.mcp.json` would have passed. The other agents' shape is due at setup-review round 1.
- observed: 2026-12-04, partly held (found by the 2026-12-08 sweep). Round 1 (`%TEMP%\setup-review\setup-review-agent-rollout-round-1-20261204-121255.md`) found no settings entry whose test passes while its effect is missing. It did find a hook test of that shape: `guard-bash.test.mjs:102-109` ("denies a path inside parentheses") passes on `.env.local`, while the guard lets `Get-Content ('apps/api/.env')` through. The roster agents' shape went unchecked: the round lists live probes of every isolated agent but test-runner under "Not checked".
- status: current

---
