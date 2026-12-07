---
id: 0006
name: agent files copy facts from their sources, and the copies drift
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: pin the two drifted facts with roster tests in `tests/test_roster.py`.
  - #84: the machine-checker names setup-check's steps by title, and a test checks that each title exists in `skills/setup-check/SKILL.md`.
  - #83: the whole-suite runtime in seven agent files is restated as measured, and a test refuses a whole-suite timeout below 600000 ms.
- why: setup-review round 1 (see [the round's page](../claude-setup/2026-11-30-setup-review-round-1.md)) found two copies that had gone stale since #80.
  - `machine-checker.md:22` still mapped setup-check's pre-#80 step numbers, so it skipped the new step 8, Global layer. Both lines landed in the same squash, from parallel tickets.
  - Seven agent files said the suite takes "about 100 s" with a 300000 ms timeout, while it was measured at 275-333 s.
  - The same round's nits found more copies of this kind: agent bodies repeating their preloaded skill, global rules repeating chief-of-staff, and installer-dev's settings-merge line missing `skillOverrides`.
- predicted: setup-review round 2 finds no stale setup-check step mapping or suite timing, and a later change to either fails `test_roster.py` before review. Copies that no test pins keep drifting, so round 2 still reports some duplication nits.
- accepted: yes, by the user, 2026-11-30 ("file the 5 problems as issues through gh and send them to builders in parallel").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@3d1d8a5. Builders: skill-writer on #83 and #84, integration branch `setup-review-r1`. Merged in Doofess/claude-setup@2011798 (PR #87).
- observed: 2026-11-30, setup-review round 2: held as predicted. No stale setup-check step mapping or suite timing. Copies no test pins kept drifting: skill-writer's standing seams lack the workflow seam though #96 added `workflows/` to its scope, mod-dev lost its pointer to the surfaces a mod cannot change, the manual's 'User level vs project level' and the `plugin validate` warning lines went stale, and builders' step 1 (copied into five files) drops ticket comments.
- status: current

## Attempt 2 (2026-11-30)
- what: more roster pins. (a) Each builder's step 1 reads the ticket with comments (#101). (b) Every tracked top-level file and folder falls in some builder's scope, after the user gave `tests/run.py` to skill-writer and the lint and package pins to installer-dev (#103). (c) skill-writer's standing seams name `tests/test_workflows.py` (#103).
- why: round 2's drift findings above; the copies a test pins held, the others drifted.
- predicted: setup-review round 3 finds none of these three drifted. Prose copies with no pin (the manual, README) still yield drift nits.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 2's findings as in round 1).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@460929f. Builders: skill-writer on #101 and #103.
- observed: 2026-11-30, held (found by the 2026-12-08 sweep). Setup-review round 3's Drift factor re-checked round 2's findings and recorded "test_workflows is a pinned skill-writer seam" and "tests/run.py and the lint pins have owners (pinned by OWNED_FILES)" (`%TEMP%\setup-review\setup-review-claude-setup-round-3-20261130-173300.md`, L779 and L344). Prose copies with no pin still drifted, as predicted: README's mod line count (L759) and the manual's pnpm step (L742).
- status: current

## Attempt 3 (2026-12-01, marshell)
- what: in marshell, copies become pointers where a pointer serves, and the copies that stay get a contract-test pin (`.claude/hooks/setup-contract.test.mjs`):
  - `ticket-loop`'s list of shared files points at `CLAUDE.md`'s "Shared, no owner" line, with a test comparing the two;
  - `AGENTS.md` says CI runs what `ci.yml` runs; a test compares marshell-ship's step-1 commands with `ci.yml`'s run steps (the `-j 4` difference allowed);
  - README drops its code counts and points at the road map and spec issues;
  - `SCOPE.md` drops the retired plan-file and §9 lines, and the test's sweep for the retired method reads it;
  - builder bodies keep only area facts that `AGENTS.md` lacks; Antigravity's rule file points at `AGENTS.md`.
  In the fix spec of marshell's setup-review round 1.
- why: marshell setup-review round 1 (Context focus, Drift; [the round's page](../marshell/2026-12-01-setup-review-round-1.md)). `ticket-loop:11` missed shared files that `CLAUDE.md:47` lists, so a builder would refuse its own route's test; three copies of CI's list disagreed; README's counts and `SCOPE.md`'s lines outlived #250. The contract test checked only five of the shared files.
- predicted: marshell's setup-review round 2 reports none of these copies drifted, and a later change to `CLAUDE.md`'s shared line or to `ci.yml` fails `pnpm test:claude` before review. Unpinned prose copies still yield a few drift nits.
- accepted: yes, by the user, 2026-12-01 ("All confirmed, one spec"; "Point at ci.yml, test it"; "Wording that doesn't age"; "Replace as worded").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@df841296.
- observed: due at marshell's setup-review round 2.
- status: current

## Attempt 4 (2026-12-01, omnichannel-platform)
- what: copies become pointers. (a) `AGENTS.md` shrinks from 25,283 to 10,825 bytes: the product sections that repeat `docs/pilot/README.md` and the D-rows point at them, each removed passage mapped to its D-rows, five rules with no single D-row kept (#262, Opus). (b) `CLAUDE.md`'s roster table has one line per agent and points at `.claude/agents/`, where each file sets model, tools and turn limit (#261). Always-loaded instructions go from 39.7 KB to 27,954 bytes.
- why: matches the record's root cause (copied facts drift): the pre-rollout setup repeated the pilot scope, the roster and the plan flow across `CLAUDE.md`, `AGENTS.md`, `STATUS.md` and the rules, and STATUS's header and "Next step" had already drifted from the merges.
- predicted: omnichannel-platform's setup-review round 1 finds no copied fact in `AGENTS.md` or `CLAUDE.md` that disagrees with its source, and no roster fact in `CLAUDE.md` beyond the table. Unpinned prose copies still yield a few drift nits (the spec chose no text-pinning tests, sim 0018).
- accepted: the user, 2026-12-01 (grilling round 3: "`AGENTS.md`'s product sections that repeat `docs/pilot/README.md` and the D-rows shrink to pointers", the lead's recommended option).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #262 (merged 00626f19) and #261 (merged ca3bd06a).
- observed: 2026-12-04, held with two nits: round 1 found no `AGENTS.md` copy or `CLAUDE.md` roster fact disagreeing with its source; it found `CLAUDE.md:63` against `docs.md:11` (the known leftover, L756) and `CLAUDE.md:61` against `session-start.mjs:30` (L773), within the predicted nits (the round-1 report (OS temp, as [the round's page](../omnichannel-platform/2026-12-04-setup-review-round-1.md) cites it)).
- status: current

---
