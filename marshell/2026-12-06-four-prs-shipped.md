# 2026-12-06 Four fix PRs shipped, agent colours

Continues [2026-12-05 moving in, and three fix branches](2026-12-05-moving-in-and-fixes.md) from its last section. Main ended at Doofess/marshell@d3eb702b.

## Merged (2026-12-05 to 2026-12-06)
- **PR #328 (#306, Claude Code's critter mark)** and **PR #329 (#325, Peek from the row menu and Space)** merged at their round-3 and round-4 heads. The nits are left to #332 and #331.
- **PR #335 (agent colours).** The owner asked for a `color:` on each roster agent. Claude Code allows eight (red, blue, green, yellow, purple, orange, pink, cyan; sub-agents docs, frontmatter reference). As of Doofess/marshell@d3eb702b:
  - builders: shell blue, side-pane cyan, adapters purple, config orange, core red, release pink;
  - marshell-reviewer yellow and merger green, each its colour alone;
  - setup-writer pink, docs-writer purple;
  - scout cyan, live-checker blue, test-runner orange.

  The owner's rule (2026-12-05): no two agents in one ticket's chain (builder or writer, then reviewer, then merger) share a colour, and the two writers differ. `setup-contract.test.mjs` checks it. The lead's first mapping broke the rule, and the setup-writer caught it before building.
- **PR #327 (#309, the Doctor shows the last report and joins a running check)** merged after six pre-merge rounds. Owner's decisions:
  - round 4: fix only the regression (a failed follow-on run hid the newer report), file the stamp holes;
  - round 5: fix only the stuck-on-"Checking…" race (page opened before the first summary, joined run failed);
  - round 6 only recorded.

  Leftovers: #337, items 1 to 13 across its comments.
- **PR #330 (#312–#317, the UI batch)** merged after six rounds. Owner's rulings:
  - an existing `C:\Marshell` is used as it is, no issue (named in the PR's known limits);
  - the collapsed rail's selected terminal keeps the accent bar, and icon-only items (PDF thumbnails) get a neutral bar;
  - a launcher dropdown opens beside its chip, never over it (a second click had picked Bypass);
  - every list using the shared selected mark dims its other rows to `--text-2`, and `dimmedRows.css.test.ts` finds each user of the mark. The lead let the Changes diff keep its code colours.

  Round 6 only recorded. Leftovers: #336, items 1 to 11; item 9 (the folder picker opens in the unwritable folder) is important.

## Open (2026-12-06)
- **PR #338** restored `docs/research/2026-12-05-dev-marker-live-check.md` (#323's note), unchanged from 5b7d978f; merged on 2026-12-06. Its CI rerun passed after a new flake, #339 (`a_tick_compresses_a_finished_recording_and_skips_an_open_one`). The review noted that run 3 of that live check pointed a dev build at the real `~/.marshell` to test the fence; raised with the owner on 2026-12-06.
- Flaky tests: `new_creates_then_fills` failed CI on #328 and #330 (tracked in #304); `history::recorder::tests::flush_copies_at_once_without_waiting_the_settle` failed once on main at cc9c6ac3.

## Owner's ruling: one account per PC (2026-12-06)
- Several Windows accounts on one PC are out of scope. The agent CLIs' own model stands: a CLI reads the instruction files in its folder and asks its own trust question, and a user who shares a PC keeps projects where the other person can't reach them. So the pre-created `C:\Marshell` finding and #336 item 3 are won't fix, and the default folder gets no trust prompt (comment on #336).
- The default folder keeps its name, `C:\Marshell`. The owner considered `.marshell` and dropped it: a projects folder must stay visible, and `~/.marshell` is already Marshell's data home on every OS.

## Setup rules merged (2026-12-06)
- **PR #340**, merged as Doofess/marshell@c86ccfc3: the `marshell-live-check` skill says a check that tests a guard never points the app at a real home. How a real home is recognised is proved in the crate's tests, and a check that needs a real home stops and goes to the owner (SIM 0037). Four review rounds. Round 1 corrected the lead's claim that a copy of the home works as `MARSHELL_HOME`: it becomes a scratch root. Round 2 removed a "back up and ask" route that SCOPE.md forbids. Leftover: #341, a check starts the app only through `live-check.ps1`.
- **PR #342**, merged as Doofess/marshell@725a5792, the owner's rulings:
  - at most two LSP-holding agents at once (the builders, both writers, marshell-reviewer), never Rust beside TypeScript, counted by the files a job changes, and a job that changes both runs alone;
  - from 2026-12-06 a ticket changes one language. A protocol change that breaks TypeScript callers fixes them and runs alone, and only `#[ts(optional)]` fields with serde's skip count as additive;
  - after a spec or a run of many worktree agents, the lead starts a new `claude` session, in case the language servers belong to the session.

  Claude Code's docs don't say whether servers are per agent or per session (checked 2026-12-06), and #334's were children of the lead's session. Four review rounds; the owner merged at round 4 and filed the rest. Leftovers: #343, items 1 to 10. Generic note: Doofess/claude-setup#232. SIM 0038.

## Lessons (2026-12-06)
- **Review rounds on the Doctor's stamps didn't converge.** Each round found a new way a file can change unseen: a junction to a share, a read-only flip, a kept mtime, a delete. This repeats the deny-list lesson from #323 (2026-12-05). The owner's "fix the regression, file the rest" after round 4 is what closed it.
- **`git worktree remove` on Windows unregisters a worktree but can leave its folder behind** (node_modules stubs, a `target`). On 2026-12-06, `.claude/worktrees` held 87 unregistered folders. One held a 33 GB `target`, removed by literal path with the owner's OK. The rest are small and hold pnpm junctions, so they were left: never `rm -rf` through a junction.
- **A resumed agent's worktree base:** a fresh builder starts at the lead's HEAD (main), so `--ff-only` onto an older fix branch fails. Builders then branched with `git switch -c <name> origin/<branch>`, which the git guard allows.
