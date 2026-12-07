---
id: 0008
name: the whole test suite is too slow for the ticket loop
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: two changes, one ticket for the lead to file on integration branch `setup-review-r1-nits`. (a) The ticket loop skips a rerun when the tree didn't change (a builder's step 8 after a no-op merge of the integration tip; the merger's run on a tree a builder already ran). (b) The Python suite gets faster, for example by running test modules in parallel.
- why: setup-review round 1 measured the Python suite at about 250-333 s, three full runs per ticket, and the Bash tool moved whole-suite runs to the background after about 180 s in the PR #87 batch (see [round 1](../claude-setup/2026-11-30-setup-review-round-1.md)). [sim 0006](0006-agent-text-copies-drift.md) attempt 1 only raised the stated timeout to match.
- predicted: a ticket pays at most two whole-suite runs when its integration tip didn't move. One whole run finishes in the foreground, under the Bash tool's background threshold, even with three builders running at once.
- accepted: yes, by the user, 2026-11-30 ("Cut reruns and speed it up").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798.
- observed: 2026-11-30, setup-review round 2 measured the whole suite at about 43 s through `tests/run.py`: held for whole runs. But the per-cycle commands run one file serially: `tests.test_install` takes 216-225 s and `tests.test_agent_hooks` 74 s, past the shell's 120 s default (attempt 2).
- status: current

## Attempt 2 (2026-11-30)
- what: `tests/run.py` gets a file filter so one file runs through the pool; installer-dev's per-cycle command becomes one test class plus the parse pair, with the whole file only at the end through the pool, and any per-file line that can pass 120 s carries a timeout; the same for skill-writer's hook seam. Ticket #104, skill-writer (the user gave it `tests/run.py` on 2026-11-30).
- why: round 2's Speed and cost factor (see attempt 1's observed).
- predicted: setup-review round 3 finds no per-cycle command in an agent file that outruns its shell's timeout.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 2's findings as in round 1).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@460929f.
- observed: 2026-11-30, setup-review round 3 ([the round's page](../claude-setup/2026-11-30-setup-review-round-3.md)): held. Serial per-cycle commands measured at 1a1111d: the slowest test_install class 51 s, test_pre_merge 27 s; none reaches 120 s. A new gap: four whole-suite runs at once take about 192 s each (three at once, 134 s). That passes the 180 s cap 2.1.332 puts on a background subagent's foreground command, which the agent files' "timeout 600000" advice can't lift (attempt 3).
- status: current

## Attempt 3 (2026-11-30)
- what: the seven agent files that run the whole suite say what happens at 180 s: the run moves to the background, so wait for its completion notice and never report before it ends. They drop or correct the stale timings. The builders' step 6 keeps its place before the merge, with its reason in one line (the user ruled it a deliberate design: wording only). #111, skill-writer.
- why: setup-review round 3's Speed and cost factor. The transcripts hold 41 capped tool results, all before attempt 1's speedup. The suite has grown to 935 tests: about 192 s each with four runs at once. All nine builders in PR #108's batch ran the whole suite twice.
- predicted: in the next batch, no agent polls a suite run the engine moved, or reports before it ends. The confirming round finds the files' timings consistent with a measurement.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 3's findings).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@1a1111d.
- observed: 2026-12-01, in marshell (matched by marshell's lead). marshell's `test-runner.md` (Haiku at low, `maxTurns: 40`) already carried attempt 3's line: a check that moves to the background is waited for through its completion notice. On #250's ship run (head f8229354) it still polled the backgrounded `cargo test --workspace` until its 40 turns ran out, and it was resumed to finish ([the rollout page](../marshell/2026-11-30-agent-workflow-rollout.md)). So the line didn't hold for a Haiku agent at low effort (attempt 4).
- status: revised

## Attempt 4 (2026-12-01, marshell)
- what: marshell's `.claude/agents/test-runner.md` gets `maxTurns` 100 (from 40) and a plain rule in place of the wait line: never read the output file of a check that is still running; end the turn and wait for its completion notice. It goes into the fixes of marshell's setup-review round 1.
- why: attempt 3's observed result in marshell. It is the same root cause, a whole-suite run moved to the background at 180 s, with the agent polling it.
- predicted: the next spec's test runner finishes marshell-ship's full list in one run without hitting its turn limit, and its transcript shows no reads of a running check's output file.
- accepted: yes, by the user, 2026-12-01 ("Fold into setup-review").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@df841296 (PR #264 merged).
- observed: 2026-12-01, held as far as its reports show. #266's test runner (Haiku, `maxTurns` 100) ran marshell-ship's ten commands at 9375664f in one run. When `cargo test --workspace` and `pnpm tauri build` moved to the background, it said so and ended its turn to wait for the completion notice. It hit no turn limit, and was resumed once only to sum cargo's counts. The transcript wasn't audited for file reads.
- status: current

## Attempt 5 (2026-12-01, marshell)
- what: attempt 4's rule reaches the rest of marshell's roster: one line in `ticket-loop` (all builders and writers), `merger.md`, `marshell-reviewer.md` and the `marshell-live-check` skill says a call still running at 180 s moves to the background, and its output file is never read before the completion notice. Pinned by the contract test beside its cargo-lock assertion. In the fix spec of marshell's setup-review round 1.
- why: marshell setup-review round 1 (Speed and cost, Drift; [the round's page](../marshell/2026-12-01-setup-review-round-1.md)). Those files told agents to run cargo "in the foreground", but a fresh worktree's `cargo test -p marshell-core` passes 180 s every time seen, longer behind the one-slot cargo lock, so each agent improvised and polled. Claude Code 2.1.333 still has the cap.
- predicted: in the first spec built after this lands, no builder, merger, reviewer or live checker transcript shows a read of a running check's output file, and none stops at its turn limit while waiting on one.
- accepted: yes, by the user, 2026-12-01 ("Rule in all four").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@df841296.
- observed: 2026-12-01, held as far as the reports show, in #266's run. The builders (#272 several times, #267), the merger and `marshell-reviewer` each said when a call moved to the background, then reported only after its completion notice. None hit its turn limit. The transcripts weren't audited.
- status: current

## Attempt 6 (2026-12-01, omnichannel-platform)
- what: the `test-runner` agent runs CI's checks and the Android gate, moves long checks to the background and waits for the completion notice, and has turn limit 100 (#254). Haiku at low, as grilling round 3 drafted.
- why: matches the record: attempts 4 and 5 found marshell's Haiku-at-low test runner polling a backgrounded check until its 40-turn limit; the same model and effort are chosen here, and omnichannel's whole `check` (typecheck, `test:hooks`, `test`, `test:desktop`, `test:db`, `test:api`, Android gate) passes 180 s.
- predicted: the first spec's `test-runner` run finishes the full list in one run without hitting its turn limit, and its transcript shows no read of a running check's output file.
- accepted: the user, 2026-12-01 (grilling round 3: "Models as drafted ... test runner Haiku low", the lead's recommended option; the turn limit under "`maxTurns` on every agent").
- provenance: omnichannel-platform, lead, claude-opus-5-5, #254 (e1ee2610, head; merge commit not on the page).
- observed: partly: on #256's merged tip the `test-runner` returned "484 pass, 0 fail" (2026-12-01). Whether it polled or hit a limit is not on the page; due at the first spec's whole-spec test run (step 6).
- observed: 2026-12-01, partly held (found by the 2026-12-08 sweep). #251's whole-spec `test-runner` (`153fea1b` subagent `agent-a4e399ec3938a240a`) ran the gate in one background call, stopped well short of its turn limit and waited for the completion notice before reporting. Once, though, 23 s after the gate moved to the background, it read the running task's output file (`tasks/bp17hyotj.output`), against the rule. Docker was down, so the db and api suites didn't run. The next two specs held fully: #279's runner ran in the foreground, and #291's read its output only after the notice.
- status: current

---

## Attempt 7 (2026-12-05, claude-setup)
- what: the seven agent files that run a whole suite (`.claude/agents/` docs-writer, installer-dev, merger, mod-dev, skill-writer, statusbar-dev, test-runner) gain a rule: a suite result counts only when its output holds the runner's counts line, a completion notice with empty output is no result, and no second whole-suite run starts while one is going. Pinned in `tests/test_roster.py`. Doofess/claude-setup#222, skill-writer, integration branch `followups-2026-12-05`.
- why: matched to this record, since the friction is a backgrounded whole-suite run whose end the agent misread. In PR #204's round 4 (2026-12-04), the setup-check skill-writer got "completed (exit 0)" notices with empty output long before its runs ended, and started three duplicate runs: up to 4 suites at once, CPU at 100% ([the designer run](../claude-setup/2026-12-04-designer-implement-spec.md), fourth session). Attempt 3's wait-for-the-notice line doesn't cover an early or empty notice. The early notice's cause is unknown; the owner runs `/mattpocock-skills:retro` on that session (800703f4, subagent a0728570125959ceb).
- predicted: in the next claude-setup batch with three or more builders, no report gives a suite result without its counts line, and no agent starts a second whole-suite run while one of its own is going (its transcript's shell calls).
- accepted: yes, by the user, 2026-12-05 ("Rule now, retro too").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@60a4c14.
- observed: 2026-12-06, held, on thin evidence (found by the 2026-12-08 sweep). The batch ran four builders at once (#236 to #239, session `696be117`). The only one to report, #239's (`agent-ae18c1a091a3470cc`), quoted "Ran 1508 tests, OK (9 skipped)" from one foreground `tests/run.py` run. #238's (`agent-acd9aa78c8c40c181`) ran the whole suite twice, one after the other, after a tip merge. No builder overlapped two whole-suite runs of its own. The owner paused #236 to #238 before they reported, so three of the four reports were never written.
- status: current
