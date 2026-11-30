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
- observed:
- status: current
