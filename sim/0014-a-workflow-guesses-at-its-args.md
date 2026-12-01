---
id: 0014
name: a saved workflow guesses at args it cannot read
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: (a) setup-review's parser reads `round N`, `spec N` or `#N`, and `project <path>` from free text. It takes leftover text as the project only when it looks like a path, and otherwise throws before any agent starts. (b) A before snapshot that finds no repository stops the run. (c) The docs give the plain forms. Ticket #110, skill-writer, integration branch `setup-review-r3`.
- why: setup-review round 3 (2026-11-30, [the round's page](../claude-setup/2026-11-30-setup-review-round-3.md)). The lead passed the slash command's text, `for round 3`; the parser made it the project and dropped the round. All 19 agents then ran with the wrong target, in first-round mode, with no spec and no integrity check. Round 2's lead had avoided this by passing an object, and its page noted the gap, but nothing fixed it.
- predicted: `/setup-review round 4` (or `for round 4`) reaches the workflow as round 4, with the session's directory as the target. Text the parser can't read fails within seconds, with no agent spawned.
- accepted: yes, by the user, 2026-11-30 ("yes on all three").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@1a1111d.
- observed: due at the next `/setup-review` run.
- status: current
