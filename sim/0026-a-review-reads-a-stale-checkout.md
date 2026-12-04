---
id: 0026
name: a pre-merge review reads a checkout that is not at the PR's head
opened: 2026-12-04
---

Related: [0024](0024-tool-behaviour-claims-pass-unproved.md) (findings pass unproved), [0016](0016-prose-review-rounds-do-not-converge.md) (fix rounds that do not converge).

## Attempt 1 (2026-12-04)
- what: one line in `skills/pre-merge-review/SKILL.md` step 2 (Doofess/claude-setup): before the review, the session's checkout is at the PR's head (`git switch --detach <headRefOid>` on a clean tree), so `/code-review` reads the files it judges. The builder first checks that omnichannel-platform's git-guard allows that switch in the lead's checkout. Built with claude-setup#148, before omnichannel-platform's setup-review round 1.
- why: retro on omnichannel-platform's #276 builder (2026-12-04). The skill runs `/code-review high <PR url>` in the lead's session, and on 2026-12-03 the lead's checkout `agent-rollout` sat at e5dbf735, not at the head of PR #275 or PR #278. The four reviews of those PRs read files at the old commit or only the diff. Round 2 of #278 said: "My worktree doesn't have the PR's files, so every finding comes from the diff alone." A #275 round searched the old checkout for `271.2085`. The built-in review warns that its checkout "may be on another branch", so it fell back to the diff and did not misread. The lead then had to judge findings made without the code around them.
- predicted: at the next standalone PR the lead reviews (a ticket outside a spec, from `origin/main`), no review result says it worked from the diff alone. Its reads name files at the PR's head.
- accepted: yes, by the user, 2026-12-04 (retro, "2: review at the PR head"; "With #148").
- provenance: omnichannel-platform lead session `63cf10c9` (2026-12-03 to 12-04), claude-opus-5-5; review subagents `a3c2aa4a5dba3791b`, `a9d6a0efb570dcc74`, `aa5cee9ef864beee1`, `ab42ef53c8ce8261c`, `add975cd155d922b4`.
- outcome (2026-12-04): built in claude-setup#148's PR, Doofess/claude-setup#149, merged as Doofess/claude-setup@1406e48 (squash; reviewed head 0f57c57, four review rounds; round 4's leftovers, mostly edge cases of step 2's detach, are claude-setup#152). `install.ps1` from 1406e48 exited 0, so the installed `pre-merge-review` skill carries the step 2, 4 and 5 lines. Reported by the claude-setup lead session to the omnichannel lead.
- note (2026-12-04, claude-setup lead): `git switch --detach` ran in claude-setup's lead checkout four times with no guard refusal; while the lead's checkout is detached for a review, no merger or builder may start from it (#152).
- observed (2026-12-04, read from the record comments of Doofess/claude-setup#153, #154 and #161 to #164 by the claude-setup lead; the review transcripts were not read): held as far as the records show. No record says a review worked from the diff alone. #163 round 1's finding on `statusbar.py:170` read the file as it was at that round's head (de14539, before the branch merged c79a693 at 01aeef7), so it was at the PR's head.
- status: current
