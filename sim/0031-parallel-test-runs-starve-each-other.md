---
id: 0031
name: parallel agents' test suites starve each other into timeouts
opened: 2026-12-04
---

## Attempt 1 (2026-12-04, marshell)
- what: marshell's `route-cargo.mjs` routes a whole-suite `pnpm test` through the machine-wide lock (`cargo-lock.mjs`, one slot), so two full suites never run at once; `pnpm test <path>` stays unlocked. `AGENTS.md` and `CLAUDE.md` say what the lock covers. Doofess/marshell#296, setup-writer.
- why: during spec #284 (2026-12-04) the full `pnpm test` hit Vitest timeouts three times (once 4) while builders ran tests in parallel in other worktrees; each passed on a rerun ([the slice page](../marshell/2026-12-04-slice-6aa-2-unread.md)). Related to [0008](0008-whole-suite-too-slow-for-ticket-loop.md) and [0020](0020-a-pwsh-test-flakes-under-the-parallel-runner.md), but the load here comes from other agents' suites, not one suite's own runner.
- predicted: in the next marshell spec with three or more builders, no full `pnpm test` run in a report shows a timeout that passes on a rerun. Cost to watch: builders' reports show waits on the lock before their full suite, and (raised by marshell-reviewer on 2026-12-04, PR #300) a full suite waits out a whole live check, which holds the lock for its run.
- accepted: yes, by the user, 2026-12-04 ("Full suite under lock").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@da52e96a, issue #296.
- observed: due at the next marshell spec with three or more builders.
- status: current
