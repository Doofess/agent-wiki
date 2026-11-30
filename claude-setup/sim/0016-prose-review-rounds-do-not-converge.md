---
id: 0016
name: review fix rounds on prose rules do not converge
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: one line in the `pre-merge-review` skill's fix step (`skills/pre-merge-review/SKILL.md`, step 5). On prose (rules, skills, docs), fix a finding by removing text or pointing at what already says it before adding a clause, and bring a finding that is really a process question to the user. Filed as a skill-writer ticket, to build after PR #125 merges.
- why: on 2026-11-30 every PR the lead drove ran three or more `/code-review high` rounds on prose rules, and each clause added to answer a finding drew new findings in the next round:
  - #121: the round-1 fixes "last ticket for the end-to-end check" and "the builder of the change that caused it" became round 2's important findings;
  - #123: round 1's "live check before the merger" became round 2's important finding;
  - #125: each round found the closing-rule mechanics one layer further on.

  What converged was deleting the clause, pointing at the roster table or `NO_BUILDER`, and taking the live-check flow to the user (#124). Earlier, PR #108 (round 3 deferred to #109) and PR #118 (four rounds, #119 for the rest) followed the same shape. See [2026-11-30 plans and the roster](../2026-11-30-plans-and-the-roster.md).
- predicted: on the next PR that changes prose rules, fix rounds remove or point more often than they add. The PR closes within two review rounds, or a third round's findings are nits only.
- accepted: yes, by the user, 2026-11-30 ("Log it and add the line").
- provenance: claude-setup, lead, claude-opus-5-5; PRs #121, #123, #125 (Doofess/claude-setup@64d5464, @557b7f6).
- observed: due at the next prose PR after the line is installed.
- status: current
