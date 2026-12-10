---
id: 0055
name: the lead hand-writes each workflow and re-encodes the roster's rules
opened: 2026-12-11
---

On 2026-12-10 (session 7) the lead wrote three Workflow scripts, each re-encoding the slot rule, the merger chain and the schemas. Workflow 1 missed a review gate; workflows 2 and 3 stopped on a builder question marked as not blocking, a lost merge cycle each.

## Attempt 1 (2026-12-11, marshell)
- what: a saved project workflow under `.claude/workflows/` taking a ticket list (area, language, risk), with blocking questions split from owner notes. Doofess/marshell#482, setup writer, after #400. Related: [[0054-a-high-risk-review-gate-lives-only-in-the-leads-head]].
- why: the event above.
- predicted: the next spec's workflow runs use the saved workflow with no hand-written script, and none stops on a non-blocking question.
- accepted: by the owner, 2026-12-11 ("recommended", at the retro of #400 session 7).
- provenance: marshell, lead session 7 of #400, Opus 5.5, `/mattpocock-skills:retro`.
- observed: due at the next marshell session where the owner opts into workflows, after #482 lands.
- status: current
