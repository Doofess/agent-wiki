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

## Attempt 3 (2026-12-03, marshell)
- what: a cap on attempt 1's rule. A builder or reviewer is resumed for at most two fix rounds. From the third round on, or sooner when its context is already large, a fresh agent of the same area takes over, with a brief that names the old branch, the findings so far and the scratch files. `CLAUDE.md`'s Flow states the rule once, and the files that describe resuming point to it. Filed as Doofess/marshell#277 (ready-for-agent), blocked by #276.
- why: in marshell's #265 item 1 fix (2026-12-01 to 2026-12-03), one `setup-writer` was resumed for four fixes and one `marshell-reviewer` for four reads, reaching about 214k and 251k tokens. The fourth read died on the weekly limit with its sweep done but unjudged. On 2026-12-03 the user said: "make sure that each session/subagent doesn't get too big of a task and gets confused while doing it. Our new setup is made just for that reason." The lead gave the last read to a fresh reviewer with a 20-line scope. Attempt 1 traded context size for tokens, and that trade had no limit.
- predicted: at the next marshell ticket with three or more review rounds, the third round goes to a fresh agent of the same role, no subagent's reported usage passes about 150k tokens, and a fresh round costs about 40-55k tokens (attempt 1's figure for a fresh spawn).
- accepted: yes, by the user, 2026-12-03 ("Cap at two rounds (Recommended)").
- provenance: marshell, lead, claude-opus-5-5, the branch `fix-heredoc-wrapped-shell` (builder head `3bacbed2`).
- observed: 2026-12-04, partly held (found by the 2026-12-08 sweep). PRs #299 (#295) and #300 (#296) had four rounds each. Each setup-writer was resumed for exactly two fix rounds (the round-2 SendMessage says "your second and last fix round", `C--dev-Airport\e2a0dc5f`) and ended near 117k and 107k tokens. The round-3 fixes (d6379759, 6694731d), though, were the lead's own doc lines, not a fresh agent's. On PR #290 (spec #284, five rounds) every round's fixes went to a fresh builder, at about 67k to 159k tokens each against the predicted 40-55k.
- status: current
- 2026-12-04: merged as Doofess/marshell@f81229f3 (PR #281). The pre-merge rounds changed the wording: as of that commit, `CLAUDE.md`'s Flow says "An agent is resumed for at most two fix rounds", and "a fresh agent of the same kind takes over". How a fresh agent takes over the old branch, and keeping round counts through a compaction, are open on Doofess/marshell#283.

## Attempt 4 (2026-12-03, omnichannel-platform)
- what: attempt 3's cap in omnichannel-platform. A builder or reviewer is resumed for at most two fix rounds. From the third round, or sooner when its context is already large, a fresh agent of the same area takes over. Its brief names the old branch, the findings so far and the scratch files. The rule is one line in `CLAUDE.md`'s How work runs, beside attempt 2's "Fix rounds resume the same builder in its worktree". In the fix spec of omnichannel-platform's setup-review round 1 (setup-writer).
- why: matches the record. Marshell's lead session relayed the user's 2026-12-03 guidance ("make sure that each session/subagent doesn't get too big of a task and gets confused while doing it") and attempt 3. Attempt 2 here sets no cap.
- predicted: at the next omnichannel-platform ticket with three or more fix rounds, the third round goes to a fresh agent of the same area, and no subagent's reported usage passes about 150k tokens.
- accepted: yes, by the user, 2026-12-03 ("Same cap here (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, agent-rollout at eebfa21d; relayed from marshell's lead session (branch `fix-heredoc-wrapped-shell`).
- observed: 2026-12-04, at #276 (PR #278), which had three fix rounds after the first build: the lead's tightening before review, then review rounds 1 and 2. Not as predicted on the first part: the lead resumed the same `setup-writer` for the third round as well, not a fresh agent. The cap is not yet in `CLAUDE.md` (it waits for round 1's fix spec), and the lead did not apply it by hand. As predicted on the second part: the builder's reported usage was 140,957 tokens at its last report, under about 150k, and its fixes held: round 3 found two nits, both not changed. One case. It shows that a cap the lead must remember gets missed, which points at building the CLAUDE.md line (or a mechanical count), as attempt 4 plans.
- status: current

---
