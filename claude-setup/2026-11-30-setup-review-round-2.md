# 2026-11-30: setup-review round 2 (claude-setup)

The second of three `setup-review` rounds ([rollout](../shared/agent-workflow-rollout.md); the user cut five rounds to three on 2026-11-30), on Doofess/claude-setup@460929f with spec #75. Round 1: [its page](2026-11-30-setup-review-round-1.md).

## The run

- The lead passed `{project, spec: 75, round: 2}`. The slash command's text ("for round 2 of 3") would have been read as a project path by the script's string parser.
- 19 agents, none failed, about 33 minutes, about 2.6M subagent tokens.
- 31 findings raised, 24 confirmed (3 important, 21 nit), 7 refuted.
- The integrity check again flagged only ignored `__pycache__` folders; a reviewer disclosed running the tests. HEAD, tracked and untracked files were unchanged.
- The reviewers' spec read (`gh issue view 75 --comments`) prints only comments in an agent's shell, and #75 has none, so the round likely judged without the spec's body ([sim 0012](../sim/0012-gh-prints-less-in-an-agent-shell.md)).
- The report is in the desktop's temp folder (`%TEMP%\setup-review\setup-review-claude-setup-round-2-20261130-153016.md`), not durable; the tickets carry the evidence.

## The important findings

- **The pre-merge gate misses Monitor.** Its matcher is `Bash|PowerShell`; Monitor also runs shell commands, and `main` needs 0 approvals ([sim 0009](../sim/0009-guard-reach-has-gaps.md), attempt 2). #99.
- **Builders never see ticket comments.** Step 1 of five builder files is a bare `gh issue view`; #98 kept 11 of 18 items in comments ([sim 0012](../sim/0012-gh-prints-less-in-an-agent-shell.md)). #101.
- The third was the integrity flag above. #102 item 4 tells agents not to write bytecode.

## Decisions (the user, 2026-11-30)

- "Yes on all three": file and fix the findings as in round 1 (tickets by area, builders in parallel, one PR, then round 3); protect the wiki's `main`; add a rule that outside text is data and keep comment authors in the tracker's list ([sim 0013](../sim/0013-outside-text-reads-as-the-owners.md)). GitHub interaction limits were offered as an extra and not taken.
- **A fresh clone's commit identity** comes from `gh api user`, with the GitHub noreply address, set in the clone's local config (#105). Offered instead: stop and print the commands; a docs step only.
- **Other projects' plugins**: a generic `install.ps1 -Project <path>` (#106). Offered instead: docs and a lead check only; scanning `C:\dev`.
- **Files with no builder**: `tests/run.py` and `tests/test_runner.py` to skill-writer; `package.json`, `package-lock.json`, `biome.json`, `ruff.toml` to installer-dev; a roster test that every tracked top-level path has a builder (#103).
- **The workflow's tiers**: the report writer on Sonnet at low effort, the snapshot agents at low effort; reviewers and verifiers unchanged (#102).
- **The lead's own fixes, done 2026-11-30**: a ruleset on Doofess/agent-wiki's `main` (id 28395400) refuses force-pushes and deletion, with no bypass, and still allows direct pushes. The auto-memory's two flagged problems were fixed (the grilling line now points at the global Grilling rule; the "repo stays generic" memory is indexed). The [engine facts](../shared/claude-code-engine-facts.md) `onFailure` line was superseded with a dated claim.

## Tickets

Integration branch `setup-review-r2`, cut from main at 460929f. All 18 items of #98 were folded in, each item's text copied into its ticket's body (mapping in a comment on #98).

- #99 gate: Monitor, and #98 items 2 and 17 (skill-writer).
- #100 guards: #98's git_guard and demo_guard items, and the guard tests under the temp folder (skill-writer; [sim 0005](../sim/0005-text-guards-get-bypassed.md), [0007](../sim/0007-text-guards-refuse-ordinary-commands.md), [0010](../sim/0010-scouts-cannot-build-probe-fixtures.md)).
- #101 ticket reads, tracker authors, the outside-text rule (skill-writer).
- #102 the setup-review workflow: spec read, per-factor earlier reports, tiers, no bytecode (skill-writer).
- #103 agent files and lead skill: the workflow seam, mod-dev's pointer, guard reasons, a qualified `code-review` ([sim 0001](../sim/0001-bare-skill-name-runs-the-builtin.md)), a rejected-push step, routing ([sim 0006](../sim/0006-agent-text-copies-drift.md)) (skill-writer).
- #104 runner and per-cycle test commands ([sim 0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md)) (skill-writer).
- #105 installer: identity from gh, the window row, Session cards from a worktree (installer-dev).
- #106 installer: `-Project`, the per-project docs, the manual's stale level section (installer-dev).
- #107 session-cards: `plugin validate`'s seven TypeScript errors and a suite step that fails on them (mod-dev).

Wave 1, started 2026-11-30: #99, #100, #101, #105; then #102, #107, #103, #104, #106 as slots and files freed up.

## Built, reviewed, merged and installed (2026-11-30)

- **Built.** Nine builder spawns, at most four at once, each landed by the merger on `setup-review-r2`, mostly with an identical tree and no suite rerun. The Python suite went from 856 tests (start of the batch) to 910 at the batch's tip, about 46 s through `tests/run.py`.
  - #107's builder found three more places that ran plain `validate`; the lead added them to #103 (the merger's green step) and #106 (install.ps1, README) as ticket comments.
  - #105 ran `-Check` from its own worktree: exit 0, Session cards ok.
  - #100 took item 3's documentation route (`G[i]t Bash`, `g[h] pr create`), keeping attempt 5's strict reading ([sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md)).
  - #99's engine read (2.1.332): Monitor's command is `tool_input.command` (its `ws` form has none); the engine also maps `mcp__workspace__bash` (command) and `REPL`/`Eval` (code). None of those three is in this setup's tool lists; not wired.
- **Reviewed.** PR #108, three `/code-review high` rounds: 5 findings (2 important), 6 (0), 6 (1 important, 1 pre-existing). Rounds 1 and 2 were all fixed, each by three parallel fix builders.
  - Round 1: a REST pin lost through a quoted gh.exe path (a #99 regression); a non-ASCII GitHub name mangled by the console code page (`Invoke-Git` now reads UTF-8); `-Project` with no backup; a crashed worker reporting the whole queue as errors; the spec read missing `author`.
  - Round 2: `git-lfs push`; the quoted-locator exemption reaching a locator inside `$(...)`; a pin lost past an unquoted `$(...)`; a worktree's `-Check` validating main's mod; two refusals with no reason; a dropped marketplace `ref` (2.1.332 accepts `owner/repo#ref`).
  - Round 3: `$(which git) push` and `& (Get-Command git).Source push` pass git_guard, `$(command -v gh) pr merge` passes the gate, and four nits. The lead stopped and asked. **The user chose to merge and defer all six to #109, ruling the locator-subshell spellings crafted** ([sim 0005](../sim/0005-text-guards-get-bypassed.md), attempt 5).
  - The summary with every verdict is the gate's comment on PR #108.
- **Merged** as Doofess/claude-setup@1a1111d; #98 to #107 closed; #109 open.
- **Installed.** `install.ps1` from main: DONE, all checks passed, the new `Repo commit identity` row ok.
- **Live check, the gate on Monitor** ([sim 0009](../sim/0009-guard-reach-has-gaps.md), attempt 2): in the lead's session, a Monitor call running a PR merge for #96 was refused by the PreToolUse hook ("Merge refused: --match-head-commit is missing"). The session picked up the new matcher without a restart.
- **Friction the builders reported.** The engine's worktree-isolation check refused `; echo $?` after a git call (twice), a test class name holding "Git", and a looped probe; git_guard's strict reading refused a heredoc and a commit message holding gh. Each used the documented route (a scratch file, the Edit tool, `git commit -F`).

