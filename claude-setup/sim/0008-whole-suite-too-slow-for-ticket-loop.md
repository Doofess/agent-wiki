---
id: 0008
name: the whole test suite is too slow for the ticket loop
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: two changes, one ticket for the lead to file on integration branch `setup-review-r1-nits`. (a) The ticket loop skips a rerun when the tree didn't change (a builder's step 8 after a no-op merge of the integration tip; the merger's run on a tree a builder already ran). (b) The Python suite gets faster, for example by running test modules in parallel.
- why: setup-review round 1 measured the Python suite at about 250-333 s, three full runs per ticket, and the Bash tool moved whole-suite runs to the background after about 180 s in the PR #87 batch (see [round 1](../2026-11-30-setup-review-round-1.md)). [sim 0006](0006-agent-text-copies-drift.md) attempt 1 only raised the stated timeout to match.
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
- observed: 2026-11-30, setup-review round 3 ([the round's page](../2026-11-30-setup-review-round-3.md)): held. Serial per-cycle commands measured at 1a1111d: the slowest test_install class 51 s, test_pre_merge 27 s; none reaches 120 s. A new gap: four whole-suite runs at once take about 192 s each (three at once, 134 s). That passes the 180 s cap 2.1.332 puts on a background subagent's foreground command, which the agent files' "timeout 600000" advice can't lift (attempt 3).
- status: current

## Attempt 3 (2026-11-30)
- what: the seven agent files that run the whole suite say what happens at 180 s: the run moves to the background, so wait for its completion notice and never report before it ends. They drop or correct the stale timings. The builders' step 6 keeps its place before the merge, with its reason in one line (the user ruled it a deliberate design: wording only). #111, skill-writer.
- why: setup-review round 3's Speed and cost factor. The transcripts hold 41 capped tool results, all before attempt 1's speedup. The suite has grown to 935 tests: about 192 s each with four runs at once. All nine builders in PR #108's batch ran the whole suite twice.
- predicted: in the next batch, no agent polls a suite run the engine moved, or reports before it ends. The confirming round finds the files' timings consistent with a measurement.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 3's findings).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@1a1111d.
- observed:
- status: current
