---
id: 0016
name: review fix rounds on prose rules do not converge
opened: 2026-11-30
---

## Declined offers
- [plans and the roster](../claude-setup/2026-11-30-plans-and-the-roster.md), "Declined offers": a repeated review finding keeps its earlier verdict (offered 2026-11-30).
- [the DevOps manifest rule](../claude-setup/2026-12-09-devops-manifest-rule.md), "Declined offers": one full review round for prose-only PRs, then defect-only fixes (offered 2026-12-09).

## Attempt 1 (2026-11-30)
- what: one line in the `pre-merge-review` skill's fix step (`skills/pre-merge-review/SKILL.md`, step 5). On prose (rules, skills, docs), fix a finding by removing text or pointing at what already says it before adding a clause, and bring a finding that is really a process question to the user. Filed as a skill-writer ticket, to build after PR #125 merges.
- why: on 2026-11-30 every PR the lead drove ran three or more `/code-review high` rounds on prose rules, and each clause added to answer a finding drew new findings in the next round:
  - #121: the round-1 fixes "last ticket for the end-to-end check" and "the builder of the change that caused it" became round 2's important findings;
  - #123: round 1's "live check before the merger" became round 2's important finding;
  - #125: each round found the closing-rule mechanics one layer further on.

  What converged was deleting the clause, pointing at the roster table or `NO_BUILDER`, and taking the live-check flow to the user (#124). Earlier, PR #108 (round 3 deferred to #109) and PR #118 (four rounds, #119 for the rest) followed the same shape. See [2026-11-30 plans and the roster](../claude-setup/2026-11-30-plans-and-the-roster.md).
- predicted: on the next PR that changes prose rules, fix rounds remove or point more often than they add. The PR closes within two review rounds, or a third round's findings are nits only.
- accepted: yes, by the user, 2026-11-30 ("Log it and add the line").
- provenance: claude-setup, lead, claude-opus-5-5; PRs #121, #123, #125 (Doofess/claude-setup@64d5464, @557b7f6).
- outcome (2026-11-30): merged as Doofess/claude-setup@9a522b4 (PR #128) and installed the same day. PR #128 was the first PR its own line steered:
  - round 1's important finding was fixed by a clause;
  - round 2's important finding was fixed by moving the process-question routing into step 4 and removing step 5's sentence;
  - round 3 found 4 nits, none needing a change.
  That matches the prediction, but it is the change's own PR, so it is early evidence only.
- observed: missed, mostly (2026-11-30 to 12-01). On the prose PRs after the line was installed:
  - PR #130 (#129): round 3 had 1 important finding;
  - PR #133 (#119, #127, #131, #132): round 3 found nits only, the one that held;
  - PR #137 (#135): round 3 had 3 important findings, all in clauses round 2 had added; round 4 had 3 more, filed as #138.
  - PR #139 (#138): round 3 found nits only, so this PR held (2026-12-01).
  Fix rounds did remove and point more often, as predicted. The clauses the lead still added each drew the next round's findings. Filled 2026-12-01 by the lead's sweep before #138.
- status: current

## Attempt 2 (2026-11-30)
- moved (2026-12-01): a declined offer, not an attempt; now under Declined offers above.

## Attempt 3 (2026-12-04)
- what: attempt 1's line widened to code, in `skills/pre-merge-review/SKILL.md` step 5 (Doofess/claude-setup): a code finding counts as fixed only by a change a failing test shows. A fix no test can show stays unchanged, named in the PR's Known limits, or goes to the user. Built with claude-setup#148 (sim 0024 attempt 1), before omnichannel-platform's setup-review round 1.
- why: retro on omnichannel-platform's #276 builder (PR #278, 2026-12-03). The lead relayed the round-1 reviewer's own suggested fix as an order: pause the server's stderr when the launcher's write is backed up, and resume it on 'drain'. The brief said "test what you can cheaply; say what you couldn't". The builder's probe printed `write() returned false 0 of 200 times`, so the pause could never fire on Windows, and it built the pause anyway. Round 2's important findings (the 2 s timer destroying a paused stream, a paused stream wedging the server) all came from that clause, and round 2 removed it. Round 3 found nits only. The same shape as attempt 1's prose rounds: each added clause drew the next round's findings, and removing converged. Two related claims were not run: the lead's first brief made exit 7 alone mean "expired", and its round-1 verdict said the opposite ("I recall it as the licence-error code, not checked here"). That is [sim 0024](0024-tool-behaviour-claims-pass-unproved.md)'s case, which claude-setup#148 covers.
- predicted: on the next code PR with a fix round, every finding marked fixed quotes a failing test in the recorded triage, and no fix round adds code without one. The PR closes within two review rounds, or a third round's findings are nits only.
- accepted: yes, by the user, 2026-12-04 (retro, "1: test-shown code fixes"; "With #148").
- provenance: omnichannel-platform lead session `63cf10c9`, claude-opus-5-5; builder `a5c54e89c4dca0901` (commits d52ec28d, b1907aa5), review rounds `a9d6a0efb570dcc74`, `a3c2aa4a5dba3791b`, `add975cd155d922b4`.
- outcome (2026-12-04): built in claude-setup#148's PR, Doofess/claude-setup#149, merged as Doofess/claude-setup@1406e48 (squash; reviewed head 0f57c57, four review rounds; round 4's leftovers, mostly edge cases of step 2's detach, are claude-setup#152). `install.ps1` from 1406e48 exited 0, so the installed `pre-merge-review` skill carries the step 2, 4 and 5 lines. Reported by the claude-setup lead session to the omnichannel lead.
- observed (2026-12-04, read from the PRs' record comments by the claude-setup lead): did not hold. The first code PR with a fix round after #149 merged was Doofess/claude-setup#154. Its fixed code findings quoted an engine probe's output, not a failing test, its two docs fixes quoted neither, and it ran three rounds, the third ending with every finding left to #155 and #156 by the user's decision, not with nits only. Later code PRs: #161 held (two rounds, each fix quoting a probe), #163 ran four rounds (round 3 fixed a defect round 2 brought in).
- status: current

## Attempt 4 (2026-12-04, claude-setup)
- what: `skills/pre-merge-review/SKILL.md` step 5 (Doofess/claude-setup#158). Full review rounds cap at 2. A later round reviews the new head, but in it only a regression (the PR broke something that worked before it) gets fixed. Every other finding goes into one follow-up issue, recorded as "not changed: left to #N", and the PR merges without asking. The user is asked only when a regression survives. It replaces the old "third round still finds something: ask the user" sentence.
- why: on 2026-12-04, claude-setup PRs #149 (4 rounds), #153 (5) and #154 (3) did not converge: each round found new edge cases of the clauses the previous round had added. At every stop the owner chose "merge and file the rest" (leftovers in claude-setup#152, #155, #156, #157). A round-3 fix on #153 also caused a regression (`tdd` dropped from roster-routing), which round 4 caught. Asked what would have made it easier, the owner answered "fewer rounds".
- predicted: the next claude-setup PR reviewed under the installed rule merges within 2 full rounds plus at most one regression-only round, with leftovers in one follow-up issue and no question to the user.
- accepted: by the user, 2026-12-04 ("2 rounds, then merge", chosen over "lower the cap to 2, still ask" and "1 round for prose PRs"), as relayed by claude-setup's lead session to the omnichannel lead, who records it.
- provenance: claude-setup lead session, claude-opus-5-5; PRs #149, #153, #154.
- outcome (2026-12-04): built as Doofess/claude-setup#159, merged as Doofess/claude-setup@91e41aa (squash, reviewed head 7fa4898); `install.ps1` from 91e41aa exited 0. The final wording, after round 1: full rounds cap at 2; from round 3 only a defect the PR introduces (a fix round included) is fixed, other findings go to one follow-up issue and the PR merges without asking; the user is asked if round 4 or later still finds a defect, or there is no tracker. "Regression" became "defect the PR introduces", since a round-2 fix that adds a broken guard is not a regression of pre-PR behaviour. PR #159 ran under its own rule: rounds 1-2 full fixes, round 3 fixed 3 defects (one from round 2) and sent 1 gap to claude-setup#160, round 4 found none and merged without asking. Reported by the claude-setup lead session.
- observed (2026-12-04, read from the PRs' record comments by the claude-setup lead): partly. Doofess/claude-setup#161, the first after 91e41aa, closed in two full rounds, so the cap never came into play. #163 held: rounds 3 and 4 fixed only a defect the PR brought in, the rest went to one issue (#166), and it merged without a question; it took two rounds past the cap, not one, since the round after a defect fix is the one that finds none. #162 and #164 did not hold: each round 4 still found defects the PR brought in (from round 2 and 3 fixes), so the skill asked the user, who chose to merge and file them (#165, #167). omnichannel #279's PR not checked here.
- status: revised (attempt 7, 2026-12-13)

## Attempt 5 (2026-12-09, claude-setup)
- what: a case pass before building a rule change. Before the lead briefs a builder on new or reworked rule, skill or agent text, a fresh read-only agent lists the edge cases the design leaves open; the lead grills the owner on all of them in one round, and the brief points at the answers. In `skills/chief-of-staff` (Doofess/claude-setup#255, skill-writer).
- why: on 2026-12-09 PRs #247, #251 and #253 (the DevOps manifest rule) each took four review rounds under attempt 4's cap. Most findings were design gaps, not wording, and each round-3 fix opened new cases. When #252's brief asked the builder to check the hard cases first, round 1 fell to five nits ([page](../claude-setup/2026-12-09-devops-manifest-rule.md)).
- predicted: the next PR that adds or reworks a rule after the case pass merges within two review rounds.
- accepted: by the owner, 2026-12-09 (A1 alone, "1"; the one-round cap for prose PRs, A2, was passed over).
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-09; Doofess/claude-setup#255.
- observed: 2026-12-23, held in its letter, in better-tui: Doofess/better-tui#20, one new `## Flow` step built after a case pass of three cases, merged after the one review round attempt 8 allows (pull request 21, `Doofess/better-tui@f153ee1`). That round still raised seven findings on the one line, four of them cases the pass had not listed (a version merged but not yet published, two leads publishing at once, no check for a missing release, a template that pointed at a live release); all were fixed unreviewed.
- status: current

## Attempt 6 (2026-12-10, claude-setup)
- what: the case pass's skip (`skills/chief-of-staff/case-pass.md`, When) covers a fix or rewording of existing text only; a new rule line, even one, gets at least the clash question. Doofess/claude-setup#275, skill-writer.
- why: on 2026-12-10 the lead skipped the pass for #270, a new one-line rule; its wording clashed with every builder file's exceptions, and PR #271 took two review rounds to narrow it (rounds 1 and 2, same finding). Attempt 5's observation is still due: #270 was not built after a case pass.
- predicted: the next one-line new rule is checked for clashes before its brief, and its PR's review finds no rule-clash finding.
- accepted: by the owner, 2026-12-10 (retro, "the recommended on all these points").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-10 retro of the #259/#250 session; Doofess/claude-setup#275.
- landed: 2026-12-10, `Doofess/claude-setup@ca2c1a6` (PR #280, four review rounds; rounds 1 to 3 fixed two stale manifest entries, an unguarded branch delete and a resume that could reach the base reset); `install.ps1` ran from main the same day.
- observed: 2026-12-23, held, in better-tui: Doofess/better-tui#20's one-line rule got the clash question before its brief, and pull request 21's three reviews found no clash with another rule; one finding was a clash with a glossary term ("released").
- status: current

## Attempt 7 (2026-12-13, claude-setup)
- what: `pre-merge-review` fixes only round 1's findings; every later round files its real findings in one follow-up issue and the PR merges without asking; after round 1 the head moves only for a merge conflict, failing CI or a stale manifest entry, and that head's review files everything. In `plugins/lead/skills/pre-merge-review/SKILL.md` steps 4 and 5 (Doofess/claude-setup#306, skill-writer). Revises attempt 4.
- why: on 2026-12-13 PR #300 (spec #285) ran six rounds under attempt 4: rounds 3 to 6 each found a defect the PR introduced, most from the previous round's fix (launcher quoting, `-Project` disable rules, a gate-less `lead`). The owner: "its really slowing me down". The owner had earlier passed over "one full round for prose PRs" (declined 2026-12-09); this is the owner's own request, and it covers code too.
- predicted: the next PR reviewed under the installed rule merges after at most two reviews (three when the head must move for a conflict, CI or the manifest), with every later finding in one follow-up issue and no question to the owner.
- accepted: by the owner, 2026-12-13 ("yes to all" to the lead's ten decisions after a case pass of 34 cases; decisions on #306).
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-13; PR #300's record comments; Doofess/claude-setup#306.
- observed: 2026-12-13, held. PR Doofess/claude-setup#309 (#308), reviewed in a lead session started after #306's install, merged after two reviews. Round 1 fixed its three findings, one after a question to the owner, which round 1 allows. Round 2 found three real defects and filed them in #310 without asking. Two of them came from round 1's own fixes, so a fix still draws the next round's defect, but the rule now stops the loop at one follow-up issue.
- status: revised (attempt 8, 2026-12-16)

## Attempt 8 (2026-12-16, claude-setup)
- what: `pre-merge-review` runs one round only: Claude Code's built-in `/code-review high` and Matt's `/mattpocock-skills:code-review` both review the PR's head, in parallel, in that one round; the lead checks every finding, fixes the real ones (prose: remove or point first; code: a test that fails without it) and merges without a second review, the fix commits recorded by `gate.py record --fixes-of <reviewed sha>` with a comment saying they were not re-reviewed; round counting (`gate.py round`, `-r<k>` files, `--pending`) goes; one follow-up issue keeps what the round does not fix. In `plugins/lead/skills/pre-merge-review/` (SKILL.md, gate.py) and `tests/test_pre_merge.py`, a skill-writer ticket under spec #334. Revises attempt 7.
- why: the owner's request of 2026-12-16 ("simply one round"; Matt's review beside the built-in, so the built-in's correctness hunt stays: Q141). Case pass of 31 cases, answered Q124-Q145 on 2026-12-16 ("yes to all" but Q141, changed to both reviews in one round); decisions on #334.
- predicted: each of the next five PRs reviewed under the installed rule merges after one round of the two reviews, its fixes recorded as fixes of the reviewed commit, with no question to the owner beyond workflow or policy findings. Counts against it: a defect a fix commit brought in that turns up after the merge.
- accepted: by the owner, 2026-12-16 (Q145, "yes to all").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-16; spec #334.
- observed: due at the fifth PR reviewed after the ticket lands and `install.ps1` runs from main.
- status: current
