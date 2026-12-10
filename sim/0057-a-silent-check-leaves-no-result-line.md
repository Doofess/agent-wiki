---
id: 0057
name: a check that passes silently leaves no result line to quote
opened: 2026-12-11
---

On 2026-12-10 (session 7) a merger ran `pnpm check:generated`, which prints nothing on success, and could quote no result line; the lead reran it for the exit code.

## Attempt 1 (2026-12-11, marshell)
- what: `scripts/check-generated.mjs` prints one result line on success. Doofess/marshell#485, setup writer, after #400.
- why: the event above.
- predicted: merger and builder reports quote that line, and the lead no longer reruns it.
- accepted: by the owner, 2026-12-11 ("recommended", at the retro of #400 session 7).
- provenance: marshell, lead session 7 of #400, Opus 5.5, `/mattpocock-skills:retro`.
- observed: due at the first merger report after #485 lands that runs the check.
- status: current
