---
id: 0012
name: gh prints less in an agent's shell than in a terminal
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: every ticket and spec read uses the tracker doc's JSON form, `gh issue view <n> --json number,title,body,labels,comments`: step 1 of the five builders (#101, with a roster pin) and the setup-review workflow's spec read (#102).
- why: setup-review round 2 (important). With no TTY, a bare `gh issue view` prints the body and no comments, and `--comments` prints the comments and no body. Builders would miss #98's 11 items kept in comments; the round 2 reviewers likely never saw spec #75's body, which has no comments.
- predicted: setup-review round 3 finds no ticket or spec read that drops the body or the comments.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 2's findings as in round 1).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@460929f.
- observed: due at the next setup-review of claude-setup. Its event, setup-review round 3 (2026-11-30), ran, but the round-3 page did not record this check.
- status: current
