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

## Attempt 2 (2026-12-01, omnichannel-platform)
- what: the agent files read tickets and specs with `gh issue view <n> --json ...` (author and each comment's `authorAssociation` included), and `docs/agents/issue-tracker.md` says the same, plus how to read the issue author's standing (the fix pass's D2). #254 (agent files), #263 (agent docs).
- why: matches the record: a bare `gh issue view` in an agent's shell drops the body or the comments. Here #258 and #261 carried owner comments with follow-ups (the fail-closed warning, the #261 list) that a read dropping comments would miss. The user had the tracker doc match marshell's after the lead raised sim 0012.
- predicted: in the first implement-spec run's tickets, no builder misses a comment item or an issue body; setup-review round 1 finds no ticket or spec read that drops the body or the comments.
- accepted: the user, 2026-12-01 (Matt's per-repo setup: "the user had the tracker doc match marshell's (issue reads keep `author` and each comment's `authorAssociation`)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, #254 (e1ee2610, head), #263 (merged 76423c17), fix pass D2 (integration tip 924d3715; D2's own merge not on the page).
- observed: 2026-12-04, held (found by the 2026-12-08 sweep). #272's setup-writer (`6788147a` subagent `agent-ac306fa10e069e13d`) ran `gh issue view 272 --json number,title,author,body,labels,comments`, got the body and the owner's round-3 comment, and its commit d1bedcb7 builds that comment's Windows item. The #274, #277, #281, #283, #284 and #285 builders used the same JSON form, though the lead's briefs wrote the bare `gh issue view <n> --comments`.
- observed (earlier note): due at the first #279 builder transcript that reads a ticket's comments. Round 1 (2026-12-04) did not show it: no finding on ticket reads, and it lists issue-body handling as not checked (the round-1 report (OS temp, as [the round's page](../omnichannel-platform/2026-12-04-setup-review-round-1.md) cites it)).
- status: current

---
