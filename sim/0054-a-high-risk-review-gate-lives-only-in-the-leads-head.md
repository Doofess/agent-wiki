---
id: 0054
name: a high-risk ticket's review gate lives only in the lead's head
opened: 2026-12-11
---

On 2026-12-10 ([session 7](../marshell/2026-12-10-current-directory-implement-spec-7.md)) the lead's workflow 1 merged #458 without `marshell-reviewer`, though session 6 had marked it high risk. Nothing refused the merge.

## Attempt 1 (2026-12-11, marshell)
- what: a `high-risk` label, a recorded reviewer pass per head, and a merger hook that refuses a labelled branch without one. Doofess/marshell#481, setup writer, after #400.
- why: the event above.
- predicted: no high-risk ticket merges without a recorded pass of its head; the first refusal, if any, names the missing review.
- accepted: by the owner, 2026-12-11 ("recommended", at the retro of #400 session 7).
- provenance: marshell, lead session 7 of #400, Opus 5.5, `/mattpocock-skills:retro`.
- observed: due at the first high-risk ticket merged after #481 lands.
- status: current
