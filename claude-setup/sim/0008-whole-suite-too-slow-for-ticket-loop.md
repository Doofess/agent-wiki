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
- observed:
- status: current
