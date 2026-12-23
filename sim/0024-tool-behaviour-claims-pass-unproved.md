---
id: 0024
name: a claim about what a program does passes from agent to agent unproved
opened: 2026-12-03
---

Related: [0018](0018-a-contract-test-pins-text-not-effect.md) (a test pins text, not effect), [0005](0005-text-guards-get-bypassed.md) attempt 11 (the mechanical check for guard readings).

## Declined offers
- [marshell/2026-12-01-setup-review-round-1.md](../marshell/2026-12-01-setup-review-round-1.md), "Declined offers": a `CLAUDE.md` Flow line on briefs stating a claim about an outside program as proved or "prove first" (offered 2026-12-03).
- [marshell/2026-12-01-setup-review-round-1.md](../marshell/2026-12-01-setup-review-round-1.md), "Declined offers": `setup-writer.md:56` widened from Claude Code to bash and git, and a `marshell-reviewer.md` line to check each changed guard reading in Git Bash (offered 2026-12-03).

## Attempt 1 (2026-12-03, claude-setup)
- what: one rule in `skills/pre-merge-review/SKILL.md` step 4 (Doofess/claude-setup): a finding's claim about what another program does (a shell, git, the OS) is settled by running that program, and the verdict quotes the command and its output. Built in [Doofess/claude-setup#148](https://github.com/Doofess/claude-setup/issues/148).
- why: retro on marshell's `76ea0e12` (PR #278, 2026-12-03). The `/code-review high` round-1 finding claimed that bash reads a `'` in `"${x:-…}"` as text. Its run only probed the guard, and its prompt does no verification ("Dedup only (no verify)"). The lead's triage probe also checked only the guard. The lead's brief stated the claim as fact, and the writer's 16 tests asserted only guard output. Bash reads that `'` as a quote, so the change reopened `echo "${x:-'}'"<<A"}"`. Only a `marshell-reviewer` briefed to "Check in Git Bash, with `echo RAN`", and pre-merge round 2, ran bash. As of Doofess/marshell@2379d4fb no file asked for a claim about bash to be proved by running bash: `setup-writer.md:56` covers Claude Code only, and `pre-merge-review` step 4 says "decide from the code".
- predicted: at the next pre-merge review (any project) whose findings claim how a shell, git or the OS behaves, each such verdict in the recorded triage quotes a command run and its output. No fix is built on such a claim unrun.
- accepted: yes, by the user, 2026-12-03 ("Triage line only"), after the retro on `76ea0e12`. The user asked to make sure the fix was really important. The lead's assessment: one occurrence, and the guard-reading part is covered mechanically by 0005 attempt 11. So only the triage line, which reaches other programs and projects, was taken.
- provenance: marshell lead session (setup-276), claude-opus-5-5. Sources are the transcripts of the lead session `4ad07863` and its subagents `a08b1f265f5a33d2d` (writer), `a2a4c6dbbbca5658a` (round 1), `acda9f47eed882ed1` (round 2) and `a4e1c4e39b13ec9b4` (reviewer).
- outcome (2026-12-04): built in claude-setup#148's PR, Doofess/claude-setup#149, merged as Doofess/claude-setup@1406e48 (squash; reviewed head 0f57c57, four review rounds; round 4's leftovers, mostly edge cases of step 2's detach, are claude-setup#152). `install.ps1` from 1406e48 exited 0, so the installed `pre-merge-review` skill carries the step 2, 4 and 5 lines. Reported by the claude-setup lead session to the omnichannel lead.
- observed: 2026-12-04, held, as reported by claude-setup's lead session (not read by the omnichannel lead): in the pre-merge reviews of Doofess/claude-setup#153 (#150, merged f610b45) and #154 (#151, merged 57d894f), the first after #149 installed the rule, the step-4 rule settled three program-behaviour claims by running the program: git on a detached HEAD, `gh pr view` there, and a Claude Code engine probe (2.1.336) whose result became claude-setup#155 and #156.
- status: current

## Attempt 2 (2026-12-23, claude-setup)
- what: one clause in the `chief-of-staff` skill's `public-writing.md`, Steps: each fact in a public-writing brief is checked against the code, or by running the thing, before the owner gives the brief to the writing Project; one that cannot be checked is marked so. Ticket [Doofess/claude-setup#513](https://github.com/Doofess/claude-setup/issues/513).
- why: matched here because the cause is the same, a claim about what a program does handed on as fact, this time through a brief to the Project. Doofess/better-tui#12's brief (2026-12-22) listed its facts as "all true as of version 1.2.2". Nine facts in the returned README were wrong or too broad, most of them the brief's own; the placing builder found six and the review round three ([PR 15](https://github.com/Doofess/better-tui/pull/15)'s table).
- predicted: the next text the writing Project returns from a brief written after this lands needs no wrong-fact change at placing or in review.
- accepted: by the owner, 2026-12-23 ("Yes to both").
- provenance: better-tui, lead session `better-tui-lead-2ad4` (Opus 5.6), 2026-12-23.
- outcome (2026-12-23): built by claude-setup's lead session `claude-setup-lead-d83a` in Doofess/claude-setup#545, merged as Doofess/claude-setup@30fb3c5 (squash; reviewed head b576f94, fixes at 40e5388, one review round). Before the build the owner settled two points the ticket left open, recorded on #513 ("yes to both"): a fresh agent does the checking, builder-reported facts included, and the owner confirms or cuts a fact that cannot be checked before sending the brief. `install.ps1` from 30fb3c5 exited 0 on the dev PC the same day, so the installed `public-writing.md` carries the sentence.
- observed: due at the first public text placed from a brief written after Doofess/claude-setup#513 lands.
- status: current
