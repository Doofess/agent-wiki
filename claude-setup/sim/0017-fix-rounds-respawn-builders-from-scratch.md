---
id: 0017
name: review fix rounds respawn builders from scratch
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: review fixes on a PR go back to the ticket's own builder, resumed with SendMessage so its context is intact, in the same worktree. The lead leaves that worktree in place (the merger tidies only when told) until the PR merges, then removes it. Changes `CLAUDE.md` (the Builders bullet and `## Flow`) and the five builders' ticket loops where a resumed run needs a line. Ticket for skill-writer.
- why: in the 2026-11-30 plans-and-roster session (PRs #121, #123, #125, #128), the lead spawned a fresh builder for each review-fix round: 10 spawns at 40–55k tokens each, about 480k in all. Each one re-read the ticket, CLAUDE.md, its agent file and the files involved to change a few lines. The practice also contradicted CLAUDE.md's "fresh per ticket: one ticket, one spawn" (flagged again in #127 item 1). Retro the same day, see [2026-11-30 plans and the roster](../2026-11-30-plans-and-the-roster.md).
- predicted: at the next PR with a review-fix round, the fix goes to the resumed builder. That round's builder tokens are about half a fresh spawn's, with no re-read of the ticket. One ticket keeps one builder.
- accepted: yes, by the user, 2026-11-30 (retro, candidate 1).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@9a522b4.
- observed: due at the next PR with a review-fix round.
- status: current
