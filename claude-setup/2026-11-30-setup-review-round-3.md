# 2026-11-30: setup-review round 3 (claude-setup)

The third of three planned `setup-review` rounds ([rollout](../shared/agent-workflow-rollout.md)), on Doofess/claude-setup@1a1111d. Earlier rounds: [round 1](2026-11-30-setup-review-round-1.md), [round 2](2026-11-30-setup-review-round-2.md).

## The run

- **The lead passed the slash command's text, `for round 3`, as the args.** The script's string parser took it as the project path and dropped the round, as the round-2 page had warned ([sim 0014](sim/0014-a-workflow-guesses-at-its-args.md)).
  - Every reviewer and verifier was told the target was `for round 3`, that this was a first review, and that there was no spec (#75 unread).
  - The before and after snapshots failed (`git -C "for round 3"`), so integrity came out "not checked".
  - All 8 reviewers still reviewed C:\dev\claude-setup. Four of them (context focus, correctness, safety, drift) re-checked round 2's findings on their own, and found them fixed or partly fixed.
- **The lead's own check afterwards:** a clean tree and HEAD at 1a1111d. Ignored files were not checked. The drift reviewer disclosed running the Python suite, `install.ps1 -Check` and `-Check -Project` on the marshell clone in place.
- 19 agents, none failed, about 30 minutes, about 2.5M subagent tokens.
- 32 findings raised, 24 confirmed (7 important, 17 nit), 8 refuted. Some findings were raised more than once: the args parser by five factors, the manual's pnpm step by two. That leaves 19 distinct issues.
- The report was saved as `%TEMP%\setup-review\setup-review-for-round-3-round-1-20261130-173300.md`. The lead copied it to `setup-review-claude-setup-round-3-20261130-173300.md`, so the next round's reviewers find it. It is not durable: the tickets carry the evidence.

## The important findings

- **The args parser** (`workflows/setup-review.js:138`): free text becomes the project, and a path that isn't absolute is only logged. #110.
- **Builders build from anyone's comments.** Step 1 of the five builders lists "every item and acceptance criterion in its body and comments", with no author filter. The repo is public and builders run in bypass mode ([sim 0013](sim/0013-outside-text-reads-as-the-owners.md), attempt 2). #111.
- **`-Project` fails on `@skills-dir` plugins.** On the marshell clone (a junction to C:\dev\Airport), `-Check -Project` gave three FAIL rows for its `.claude/skills` plugins, which the engine lists as enabled. marshell is the rollout's next step. #115.

## SIM predictions due at round 3

- [0008](sim/0008-whole-suite-too-slow-for-ticket-loop.md) attempt 2 held: no per-cycle command reaches 120 s. A new gap: four whole suites at once take about 192 s each, past the 180 s cap the engine puts on background subagents (attempt 3).
- [0009](sim/0009-guard-reach-has-gaps.md) attempt 2 held: no tool runs a shell command outside the gate's matcher. New reach gaps: the merger's edits are never linted, and probes and demos start sessions without the agent's guards (attempt 3).
- [0013](sim/0013-outside-text-reads-as-the-owners.md) attempt 1 partly held: authors are kept and the rule exists, but the builders' more specific step 1 overrides it (attempt 2).
- [0005](sim/0005-text-guards-get-bypassed.md) attempt 5: no locator-subshell spellings were reported, but #109 hadn't recorded the ruling yet. The round found a plain workaround, `npx kill-port` past demo_guard (attempt 6).

## Decisions (the user, 2026-11-30)

- "Yes on all three":
  - Count this run as round 3 and fix the findings first.
  - File all 19 as tickets by area, as in rounds 1 and 2. The double whole-suite run in the builders' loop and pre-merge-review's whole-PR re-review are deliberate designs, so their tickets fix only the wording.
  - Open a SIM record for the parser, and add attempt 2 to sim 0013.
- **The confirming round:** the lead had proposed it as `{project, spec: 75, round: 3}`. Since this run counts as round 3, the lead will run it as round 4 instead, after the merge and install, so it re-checks this round's report.
- The lead folded #109's six deferred items into the batch (#112, #115 item 5), as round 2 did with #98.

## Tickets

Integration branch `setup-review-r3`, cut from main at 1a1111d.

- #110 setup-review workflow: plain-word args, stop on a failed before snapshot, outside comments in the spec read, the arg forms in the docs (skill-writer; sims 0014, 0013).
- #111 builders' ticket loop: build only from the owner's comments, the 180 s cap in place of the 600000 advice, one line of reason for step 6 (skill-writer; sims 0013, 0008).
- #112 git_guard and gate: #109 items 1-4 and 6, and pre-merge-review's re-review cost wording (skill-writer; sims 0005, 0007).
- #113 demo_guard: port killers; probe and demo sessions without the agent's guards (skill-writer; sims 0005, 0009).
- #114 roster: `omitClaudeMd` on merger, live-checker and machine-checker; `Skill` dropped from statusbar-dev and installer-dev; merger.md:38's push text; check_edit on the merger; a real project folder name (Airport) out of advisor-switch and test_clean_slate, plus its hash in the deny-list test (skill-writer; sims 0006, 0009).
- #115 installer: `@skills-dir`, UTF-8 from the claude CLI, install.sh with spaces, ruff `py310`, #109 item 5 (installer-dev).
- #116 session-cards: the background pill's 2.1.332 labels (mod-dev).
- #117 docs: the manual's pnpm step, the README's counts (docs-writer).

Wave 1, started 2026-11-30: #110, #111, #115, #116; then #112, #113, #114, #117 as slots and files free up.
