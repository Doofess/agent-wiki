# 2026-11-30 plans and the roster

On 2026-11-30 the user asked whether the way plans are written fits the roster. This page covers the review that followed, the three tickets it led to, and the user's decisions. The problem and its predictions are in [sim 0015](../sim/0015-plan-chain-does-not-route-to-the-roster.md); the plan line is under [sim 0003](../sim/0003-lead-spawns-too-few-agents.md), attempt 2.

## The finding (2026-11-30, as of Doofess/claude-setup@16a95f3, mattpocock-skills 1.3.1)

- The global two plan lines fit plans the lead shows the user. Builders read tickets, not plans.
- The hand-written setup-review tickets (#88 to #117) fit the roster: one builder area each, area-prefixed titles, `file:line` pointers, acceptance criteria that start with a failing test.
- Matt's chain did not fit:
  - `to-tickets` cuts vertical slices "through every layer" and bans file paths, so its tickets name no builder;
  - `implement-spec` step 7 sends every review finding to one implementer.
- `implement-spec` had never run with the roster.

## What was built

- **#120, PR #121**, merged as Doofess/claude-setup@64d5464:
  - a `### Ticket routing` subsection in the CLAUDE.md `## Agent skills` block;
  - `skills/chief-of-staff/roster-routing.md`, beside a `SKILL.md` that was at its 7168-byte budget;
  - a third Plans line: name the agent for each step and mark which steps run in parallel.

  It took three `/code-review high` rounds. The user chose to merge at round 3 and file the rest as #122.
- **#122, PR #123**, merged as Doofess/claude-setup@557b7f6:
  - the plan lines' order, with the agent line marked in GLOSSARY.md as this setup's own;
  - research routed (a scout, Explore, or WebSearch / web-fetch, with the lead filing what lasts);
  - a fallback for files the roster says nothing of;
  - glossary and licence changes go to the user whatever the roster says.

  It took four rounds. At round 3 the user chose to trim the live-check sentence from the routing rule, review once more, merge, and grill the live-check flow separately as #124.
- **#124**, the live-check flow. On 2026-11-30 the user decided in grilling (recorded in the owner's comment on #124):
  1. A live check runs on the builder's worktree before the merger when a worktree can show it. Otherwise it runs after the merge and the install from main.
  2. A PR with a check still pending says "Refs #N", and the lead closes the ticket after the check passes.
  3. A failed check goes to a fresh builder of that area on the same ticket.
  4. All five builders mark such a criterion "needs a live check" and name their worktree.

  Built as PR #125 and merged as Doofess/claude-setup@990f5cc after four `/code-review high` rounds. The rounds added the failed-check mechanics (the fresh builder's brief names the failed branch; after the merge, a new integration branch from main) and the closing rule's one home in `docs/agents/issue-tracker.md`. On the user's decision (2026-11-30), "Live check" in GLOSSARY.md now means proof on the real thing: a Claude Code or Windows Terminal window, or this PC after an install. The user chose to merge after round 4, and its valid nits are #127 (needs-triage).

## Lesson (2026-11-30)

In review fix rounds on prose rules, every clause the lead added to answer a finding drew new findings in the next round:
- #121 round 2: the end-to-end "last ticket" and the NO_BUILDER fallback;
- #123 round 2: "live check before the merger".

What converged was removing text or pointing at material that already exists (the roster table, `NO_BUILDER`). A process question hiding under the wording (the live-check flow) went to the user instead. The #124 brief told the builder to say each decision once, at the place an agent acts on it.

The user accepted this lesson as [sim 0016](../sim/0016-prose-review-rounds-do-not-converge.md) on 2026-11-30. Its environment fix, #126, is a line in `pre-merge-review`'s fix step. A workflow or policy finding goes to the user, whose decision is its verdict's reason, in step 4. It was merged as Doofess/claude-setup@9a522b4 (PR #128) on 2026-11-30, after three review rounds whose third found only nits.

## Marshell

The marshell lead session got the findings and both merges by message on 2026-11-30. On 2026-11-30 it reported that 90 of marshell's 150 merged PRs touch both the frontend and crates/core, so it will likely draw builder areas by product area. See [marshell rollout](../marshell/2026-11-30-agent-workflow-rollout.md).

## Retro (2026-11-30)

The user ran `/mattpocock-skills:retro` on this session. The lead offered four environment fixes; the user chose the first.

1. Accepted: review fixes resume the ticket's own builder instead of a fresh spawn ([sim 0017](../sim/0017-fix-rounds-respawn-builders-from-scratch.md)).
2. Declined: a repeated review finding keeps its earlier verdict (sim 0016's root cause; see Declined offers below).
3. Declined: move CLAUDE.md's lead-only sections out of builders' context. As of Doofess/claude-setup@9a522b4, CLAUDE.md was 16.5 KB, with `## Agents` 9.0 KB and `## Flow` 1.8 KB, and all five builders load it.
4. Declined: a CLAUDE.md line naming where Matt's installed skills live (`~/.claude/plugins/cache/claude-plugins-official/mattpocock-skills/<version>/skills/`).

A fifth, the user's own: give each project's lead session a stable name, because the marshell lead's address changed at a restart.

On 2026-11-30, #129 (candidate 1) was built and merged as Doofess/claude-setup@0422ce8 (PR #130, four review rounds), with every fix round going to the resumed builder. In round 3 the user revised #124 decision 3: a failed pre-merge live check also goes back to the resumed builder. The remaining findings are #131, and #127 item 1 gained a repeat. Lead lesson: piping a suite into `tail` hid its failing exit code, and the lead committed and pushed a red head (08cb1b0). It was caught before the review and fixed in 63d6e6e. Check the suite's exit code before committing.

## Review leftovers (2026-11-30 to 12-01)

On 2026-11-30 the user asked to work on the open follow-ups. #119 was split under the routing rule: item 1 became #132 for installer-dev, items 2 to 7 went to skill-writer, and item 8 to the live checker.
- **The user's triage rulings** (owner comments on #119 and #127):
  - git_guard refuses `gh api` with a runner word;
  - setup-review asks to quote an ambiguous path and accepts github.com issue URLs only;
  - any visible bar or mod change gets a live check;
  - GLOSSARY's "Demo window" and "Verifier" are aligned to the widened "Live check".
- **#119 item 8:** one live-check try could not reach the idle background pill. A prompted demo runs in dontAsk with a system prompt that allows no tool calls. Closed with that reason, so #116's labels stay unconfirmed on 2.1.332.
- **The build:** four builders (#131, #132, #119, #127) ran in parallel on integration branch `review-leftovers` and merged as Doofess/claude-setup@3a7845e (PR #133, three review rounds; the user chose to merge after round 3, and its 3 valid nits are #134). Every review-fix round resumed the ticket's own builder: five resumes across three builders, each in its own worktree.
- **dontAsk and Agent:** the review found dontAsk does not block Agent. Read from the 2.1.332 binary, `--disallowedTools` is honoured in any mode and takes every word up to the next option. Every documented `claude -p` session (engine-scout probes, the prompted demo, the skill-name check) now passes `--disallowedTools Agent` before another option.
- **Installed:** the install on 2026-12-01 passed every check.

## Declined offers

Offers the user declined, moved out of the SIM records on 2026-12-01 (attempts there hold accepted changes only; see [SIM records](../shared/sim-design-history.md)).

- **A repeated review finding keeps its earlier verdict** (offered 2026-11-30), for [sim 0016](../sim/0016-prose-review-rounds-do-not-converge.md):
  - what: in `pre-merge-review` step 4, a finding that repeats one judged in an earlier round keeps that verdict, citing the round, with no re-check unless the lines it names changed.
  - why: in PRs #121 to #128 the same "not changed" findings came back 2 to 4 times (title prefixes, the Plans line's scope, the failed builder's worktree). `/code-review` reads only the diff, so it cannot see earlier verdicts (engine facts, Code review, 2.1.332).
  - predicted: the lead's re-checks of repeated findings drop to none, though the reviewer's tokens do not.
  - accepted: no, by the user, 2026-11-30 (retro: only candidate 1 chosen).
  - provenance: claude-setup, lead, claude-opus-5-5, retro of the plans-and-roster session.
  - observed: n/a.
  - status: removed
