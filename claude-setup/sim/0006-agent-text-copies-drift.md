---
id: 0006
name: agent files copy facts from their sources, and the copies drift
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: pin the two drifted facts with roster tests in `tests/test_roster.py`.
  - #84: the machine-checker names setup-check's steps by title, and a test checks that each title exists in `skills/setup-check/SKILL.md`.
  - #83: the whole-suite runtime in seven agent files is restated as measured, and a test refuses a whole-suite timeout below 600000 ms.
- why: setup-review round 1 (see [the round's page](../2026-11-30-setup-review-round-1.md)) found two copies that had gone stale since #80.
  - `machine-checker.md:22` still mapped setup-check's pre-#80 step numbers, so it skipped the new step 8, Global layer. Both lines landed in the same squash, from parallel tickets.
  - Seven agent files said the suite takes "about 100 s" with a 300000 ms timeout, while it was measured at 275-333 s.
  - The same round's nits found more copies of this kind: agent bodies repeating their preloaded skill, global rules repeating chief-of-staff, and installer-dev's settings-merge line missing `skillOverrides`.
- predicted: setup-review round 2 finds no stale setup-check step mapping or suite timing, and a later change to either fails `test_roster.py` before review. Copies that no test pins keep drifting, so round 2 still reports some duplication nits.
- accepted: yes, by the user, 2026-11-30 ("file the 5 problems as issues through gh and send them to builders in parallel").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@3d1d8a5. Builders: skill-writer on #83 and #84, integration branch `setup-review-r1`. Merged in Doofess/claude-setup@2011798 (PR #87).
- observed:
- status: current
