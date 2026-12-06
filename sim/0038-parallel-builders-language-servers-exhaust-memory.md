---
id: 0038
name: parallel builders each start their own language servers, and together they exhaust the PC's memory
opened: 2026-12-06
---

## Attempt 1 (2026-12-06)
- what: Doofess/marshell `CLAUDE.md`. Running agents: at most two builders at once, both Rust or both TypeScript, never mixed; a ticket that changes both runs alone. Ticket routing: from 2026-12-06 a ticket changes one language, and a Rust and a TypeScript ticket are joined by "Blocked by", TypeScript after Rust. Tickets cut earlier stay as they are.
- why: on 2026-12-06 Claude Code killed the lead's background CI wait because the PC was critically low on memory during parallel builder runs. Each builder's worktree starts its own rust-analyzer and tsc when it uses LSP; #334 measured tsc at 5.6 GB and rust-analyzer at 1.9 GB on 2026-12-05. The owner chose to cap parallelism instead of dropping a tool, without measuring first; see [2026-12-06 four fix PRs shipped](../marshell/2026-12-06-four-prs-shipped.md). Related, but a separate root cause: [0031](0031-parallel-test-runs-starve-each-other.md).
- predicted: no low-memory kill of a background task during builder runs. The owner reports from real runs.
- accepted: by the user, 2026-12-06.
- provenance: marshell, lead (Opus 5.5), session of 2026-12-05/06.
- observed: due at the owner's report from the next parallel builder runs.
- status: current.
