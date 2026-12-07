---
id: 0038
name: parallel builders each start their own language servers, and together they exhaust the PC's memory
opened: 2026-12-06
---

## Attempt 1 (2026-12-06)
- what: Doofess/marshell `CLAUDE.md`. Running agents: at most two builders at once, both Rust or both TypeScript, never mixed; a ticket that changes both runs alone. Ticket routing: from 2026-12-06 a ticket changes one language, and a Rust and a TypeScript ticket are joined by "Blocked by", TypeScript after Rust. Tickets cut earlier stay as they are.
- why: on 2026-12-06 Claude Code killed the lead's background CI wait because the PC was critically low on memory during parallel builder runs. Each builder's worktree starts its own rust-analyzer and tsc when it uses LSP; #334 measured tsc at 5.6 GB and rust-analyzer at 1.9 GB on 2026-12-05. The owner chose to cap parallelism instead of dropping a tool, without measuring first; see [2026-12-06 four fix PRs shipped](../marshell/2026-12-06-four-prs-shipped.md). Related, but a separate root cause: [0031](0031-parallel-test-runs-starve-each-other.md).
- amended 2026-12-06, before it merged (PR #342, review round 2): the claim that each worktree starts its own servers was the lead's, unverified. Claude Code's docs say nothing on whether servers belong to each agent or to the session (claude-code-guide check, 2026-12-06), and #334's servers were children of the lead's session. The owner added session hygiene: after a spec or a run of many worktree agents, the next work starts in a new `claude` session, not only `/clear`. Also mentioned generically to Doofess/claude-setup#232.
- predicted: no low-memory kill of a background task during builder runs. The owner reports from real runs. If one still happens, sample which process owns each language server first.
- accepted: by the user, 2026-12-06.
- provenance: marshell, lead (Opus 5.5), session of 2026-12-05/06.
- observed: due at the owner's report from the next parallel builder runs.
- evidence (2026-12-07, lead, not the owner's report): during spec #353 the PC ran low on memory and stopped a scout's background `find /` search. That was the `research-mod-without-install` scout, reported by the previous lead session. Builders ran within the two-same-language cap at the time. Which process held the memory wasn't sampled.
- status: current.
