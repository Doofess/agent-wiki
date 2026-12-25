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
- observed: 2026-12-07, spec #353 (more than three builders over two days). The prediction held for `pnpm test`: no builder report showed a Vitest timeout that passed on a rerun (#359: 8942 passed; #360: 8918 passed). A cargo-side variant appeared instead. During PR #380's local run on 2026-12-07, 80 `github_api.rs` tests failed with "Git took too long" while other agents' cargo work ran, and CI passed the same head. The lock serialises cargo, so the load likely came from other processes' git and IO, not from a second suite. Unproven. See [2026-12-07 harnesses implement-spec](../marshell/2026-12-07-harnesses-implement-spec.md).
- status: current

## Seen in claude-setup, 2026-12-10 (no attempt yet)
With four or five agents running claude-setup's suites at once (the retro batch, #273 to #278), runs failed that passed alone: a 5-second hook-timeout test (`test_a_long_command_stays_far_inside_the_hooks_timeout`, 0.8 s alone, in a 412 s run), a demo's 30-second second-turn wait (`tests/test_agent_hooks.py:2441`), and the mod's 60-second `bounds.test.tsx` test, each time beside another suite. Builder and merger reports, same day. claude-setup has no attempt on this root cause; marshell's attempt 1 does not reach it.

## Attempt 2 (2026-12-10, claude-setup)
- what: a whole-suite `python tests/run.py` takes a machine-wide OS file lock (freed when its holder dies), so two whole runs never overlap; `-p` runs and `--list` stay unlocked; a waiting run says so. Doofess/claude-setup#282, skill-writer. Matched here: the same root cause as marshell's attempt 1, in claude-setup's runner.
- why: the claude-setup failures of 2026-12-10 recorded above.
- predicted: in the next claude-setup batch with three or more builders, no whole-suite run fails a test that passes on a rerun. Cost to watch: builders' reports show waits before their whole suite.
- accepted: by the owner, 2026-12-10 ("yes").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-10; Doofess/claude-setup#282.
- landed: 2026-12-10, `Doofess/claude-setup@f9320bc` (PR #283, two review rounds: round 1 took the lock before discovery, repeated the waiting line every 60 s with no give-up, and kept forked workers from sharing it); `install.ps1` ran from main the same day.
- observed: 2026-12-16, spec #334's first batch (three installer-devs and a skill-writer at once): partly. No Python whole-suite run in a report failed (#342's builder: 1559 OK; #337's reported green). But the merger's `claude plugin test mods/session-cards`, which the lock does not cover, failed three runs in a row (3, 5 and 3 of 248, 5 s timeouts in `bar.test.tsx` and `overflow.test.tsx`) on a merge with no diff under `mods/`; not yet shown passing alone. The merger's friction: `claude plugin test` takes a folder only, no single file. See [the slice page](../claude-setup/2026-12-06-light-mode-and-mod-status-bar.md).
- status: current

## Attempt 3 (2026-12-16, claude-setup)
- what: the mod suite's whole run (`claude plugin test mods/session-cards` as a builder's whole-suite step and the merger's green step) takes `tests/run.py`'s machine-wide lock, so it never overlaps a whole Python run; mod-dev's per-cycle harness run stays unlocked. Doofess/claude-setup#345, skill-writer, on spec #334's integration branch. Widens attempt 2 to the mod suite.
- why: attempt 2's observation of 2026-12-16 above: the merger's mod suite timed out in three runs while builders' Python suites ran, on a merge with no mod diff.
- predicted: in the next claude-setup batch with three or more builders after #345 lands, no locked mod-suite run fails a test that passes alone. Cost to watch: merger and builder reports show waits before the mod suite.
- accepted: by the owner, 2026-12-16 (Q148, "yes").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-16; the #342 merger's report.
- observed: due at the next claude-setup batch with three or more builders, once #345 lands.
- status: current

## Attempt 4 (2026-12-25, marshell)
- what: marshell's machine-wide lock (`cargo-lock.mjs`) becomes a queue in arrival order with two stages, compile and test run, at most one job in each; a stage starts beside the other only with 8.6 GB of commit free and the CPU under about 60%. It lands with the overlap off; a file in the lock folder turns it on. Doofess/marshell#591, setup-writer. Replaces attempt 1's single slot; also meets [0032](0032-cargo-killed-for-low-memory-under-the-lock.md) and [0038](0038-parallel-builders-language-servers-exhaust-memory.md).
- why: on 2026-12-25 (spec #400, seven builders) a full `pnpm test` waited over 30 minutes while later core runs went first, since any waiter could take a freed slot. The owner: "We must somehow make it dynamic because of the fact that the resources head room is also dynamic". Measured that day: commit is the limit (free commit fell from 11.2 to 2.4 GB with one job), a compile and link took up to 5.6 GB, running tests almost none.
- predicted: in the next marshell spec with three or more builders, no report shows a job passed in line by a later one of the same stage, no low-memory kill happens, and at most two tests fail under overlap and pass alone. Cost to watch: builders' waits, and failures under overlap.
- accepted: by the owner, 2026-12-25 ("yes to all").
- provenance: marshell, lead (Opus 5.6), session of 2026-12-25; the case pass and decisions on Doofess/marshell#591.
- observed: 2026-12-25, partly, at the end of spec #400 (merged as `Doofess/marshell@b3e00e84`). The two stages never overlapped: the overlap stays off until #625, so that half is untested. In the last lead session (19:32 to 22:45) no builder's report named a job passed in line by a later one, a low-memory kill, or a local test that failed beside another and passed alone; the earlier sessions' reports were not read again for this. The cost showed: a live check's running app holds the queue, so two builders' red runs waited on it. See [the slice page](../marshell/2026-12-25-current-directory-implement-spec-11.md).
- observed: due when the overlap is switched on, after #625.
- status: current
