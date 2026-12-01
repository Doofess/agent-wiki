---
id: 0017
name: review fix rounds respawn builders from scratch
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: review fixes on a PR go back to the ticket's own builder, resumed with SendMessage so its context is intact, in the same worktree. The lead leaves that worktree in place (the merger tidies only when told) until the PR merges, then removes it. Changes `CLAUDE.md` (the Builders bullet and `## Flow`) and the five builders' ticket loops where a resumed run needs a line. Ticket for skill-writer.
- why: in the 2026-11-30 plans-and-roster session (PRs #121, #123, #125, #128), the lead spawned a fresh builder for each review-fix round: 10 spawns at 40–55k tokens each, about 480k in all. Each one re-read the ticket, CLAUDE.md, its agent file and the files involved to change a few lines. The practice also contradicted CLAUDE.md's "fresh per ticket: one ticket, one spawn" (flagged again in #127 item 1). Retro the same day, see [2026-11-30 plans and the roster](../claude-setup/2026-11-30-plans-and-the-roster.md).
- predicted: at the next PR with a review-fix round, the fix goes to the resumed builder. That round's builder tokens are about half a fresh spawn's, with no re-read of the ticket. One ticket keeps one builder.
- accepted: yes, by the user, 2026-11-30 (retro, candidate 1).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@9a522b4.
- observed (2026-11-30, PR #130, its own PR): the prediction held. All three of #130's fix rounds went to the resumed builder:
  - each resume began by checking `git rev-parse --show-toplevel` and the branch, and found its own worktree;
  - its usage counter rose about 12k, 15k and 16.5k tokens per round, against 40–55k for each fresh fix builder on #121, #123, #125 and #128 (assuming the counter is cumulative);
  - one builder served the ticket throughout.
  Engine-scout probed the mechanism the same day: a resumed isolated agent keeps its worktree, and the resume is refused if the worktree is gone (engine facts, 2.1.332).
  The rule merged as Doofess/claude-setup@0422ce8. The same day, the user also sent a failed pre-merge live check back to the resumed builder (comment on #129, revising #124 decision 3). Round 4's leftovers are #131.
- status: current

## Attempt 2 (2026-12-01, omnichannel-platform)
- what: `CLAUDE.md` says fix rounds resume the same builder in its worktree (#261, merged ca3bd06a): one builder per ticket, kept until the ticket merges, then the worktree is removed with `git worktree remove`.
- why: matches the record: without it each review round respawns a builder; 105 of 189 merged PRs had review-fix commits and 67 had two or more, so the volume is high here.
- predicted: at the first spec's review fix pass and in the first slice, every fix goes to the ticket's own resumed builder in its worktree, at about a third of a fresh spawn's tokens.
- accepted: the user, 2026-12-01 (grilling round 3: "a failure becomes a fix ticket for that builder, failing test first", the lead's recommended option; the resume rule itself is accepted in sim 0017 attempt 1).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #261 (merged ca3bd06a).
- observed: 2026-12-01, held in the #251 run: the lead resumed builders with SendMessage for #263, #253 and fix-pass groups A and B, each in its own worktree.
- status: current

---
