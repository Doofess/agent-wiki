# 2026-11-30: setup-review round 1 (claude-setup)

The first run of the saved `setup-review` workflow, the review rounds planned in the [rollout](../shared/agent-workflow-rollout.md) (step 1b), on Doofess/claude-setup@3d1d8a5 with spec #75.

## The run

- 19 agents (8 Opus factor reviewers, 8 Sonnet verifiers, 2 snapshot agents, 1 report writer), none failed, about 39 minutes, about 2.4M subagent tokens.
- 60 findings raised, 41 confirmed (8 important, 33 nit), 19 refuted.
- The integrity check flagged changes during the run, all in ignored `__pycache__` folders; agents running the tests in the checkout most likely caused them.
- The report was written to the desktop's temp folder (`%TEMP%\setup-review\setup-review-claude-setup-round-1-20261130-004811.md`). It is not durable; the tickets below carry the evidence.

## The important findings: 5 problems, 5 tickets

Two problems were each found by two factors.

- **#82, Matt's plugin is never installed on a new PC.** Project settings enable it, but the engine does not download it, and `tests/test_install.py:66` (as of 3d1d8a5) forbids `install.ps1` from running any plugin command. On the desktop it was installed by hand from the `matt-bootstrap` worktree.
- **#83, the suite outruns its timeout.** It was measured at 275-333 s against the agent files' "about 100 s" and 300000 ms timeout.
- **#84, the machine-checker skips setup-check step 8 (Global layer).** Its step numbers predate #80. See [sim 0006](../sim/0006-agent-text-copies-drift.md).
- **#85, demo_guard lets `% Terminate` and `% CloseMainWindow` through.** See [sim 0005](../sim/0005-text-guards-get-bypassed.md), attempt 3.
- **#86, the status bar check fails on a UTF-8 BOM under Windows PowerShell 5.1 at code page 65001.** The desktop runs that code page system-wide.

## Decisions (the user, 2026-11-30)

- **`install.ps1` installs that one plugin,** `mattpocock-skills@claude-plugins-official` at project scope. This supersedes the clean-slate rule (#72, 2026-11-28) that the installer runs no plugin command. The other choice offered was a documented manual step plus a failing `-Check` row.
- **File the five as issues and send them to builders in parallel.** Integration branch `setup-review-r1`, cut from main at 3d1d8a5. #82 and #86 went to installer-dev, #83, #84 and #85 to skill-writer, all five at once.
- **Clean up the lead's auto-memory.** One minor finding: `MEMORY.md` told agents to "kill only the demo claude.exe", against the stop-demo rule, and held project history. The demo entry was rewritten as a correction. Its history, the session-cards mod's, the clean slate's and the desktop health baseline's moved here: [demo window captures](demo-window-captures.md), [session-cards mod](session-cards-mod.md), [desktop health](../shared/desktop-health-2026-10.md), and the [overhaul page](2026-11-29-agent-workflow-overhaul.md).

## Not yet triaged

The remaining nits (33 in all, two of them duplicates of #84 and of #81 item 5): lead-only text loading into subagents, agent bodies that repeat their preloaded skills, `advisor-switch` naming the deleted `worker` agent, the live-checker's 24 unused Playwright tool schemas, Bash-only commands in agents that hold both shells, manual and wiki drift (protected-main flow, no `.mcp.json`), and more.

## Built, reviewed, merged and installed (2026-11-30)

- **Built.** Five builders ran in parallel, one per ticket, and the merger landed them one at a time on `setup-review-r1`. Each builder's tests failed first. Two extra fixes rode along:
  - #86 also sets `$OutputEncoding`, because 5.1 sent non-ASCII as `?`. The lead added it to the ticket.
  - #82's probes (2.1.332, scratch configs) showed that a fresh config has no marketplace, so the install needs `marketplace add` first. One install covers the clone and its worktrees, and the install rewrites the tracked `.claude/settings.json`, so the installer puts its bytes back.
- **Reviewed.** PR #87 went through three `/code-review high` rounds: 7, 7 and 6 findings, of which 2, 3 and 0 were important. Rounds 1 and 2 were fixed.
  - Round 2's fixes include checking `projectPath`, because `claude plugin list` lists other clones' installs too, and `pskill`, `pskill64` and `gkill` as demo_guard stop words.
  - The suite-timeout finding was left unchanged in rounds 2 and 3: today's overlapping runs took about half of 600000 ms.
  - So was round 3's `TerminateProcess`-through-P/Invoke finding, as a crafted bypass outside the guards' promise.
  - After round 3 the user chose to merge and defer its four nits (failure-path messages and one doc line) to #88.
- **Merged** as Doofess/claude-setup@2011798; #82 to #86 closed.
- **Installed.** `install.ps1` from main passed every row, the new `Matt Pocock plugin` row included, and left the checkout clean.
  - The machine-checker found every setup-check step ok, the shell matrix matching in all 4 shells, and the plugin entry's `projectPath` under the clone.
  - The #86 live check passed: `powershell -ExecutionPolicy Bypass -File install.ps1 -Check` from Git Bash at code page 65001 ended `DONE: all checks passed`.
- **Friction the builders reported.**
  - `git_guard.py builder` refused ordinary compound commands that mix in git (`cd <sub> && git ...`, a heredoc containing the text `git checkout`, `git clone` to an 8.3 short path). Five of seven builders hit this.
  - The Bash tool moved whole-suite runs to the background after about 180 s, despite the 600000 ms timeout.
  - `python -m unittest tests.test_clean_slate` fails to import from the repo root.
  - *Corrected on 2026-11-30:* the chained-git refusals came from Claude Code's own worktree-isolation shell check, not git_guard ([sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md), [engine facts](../shared/claude-code-engine-facts.md)).

## The nits batch: triaged, built, reviewed, merged (2026-11-30)

- **Triage.** The lead and the user went through the 33 nits and #81 (round-5 findings from #80). The user's decisions:
  - demo_guard on every roster agent;
  - roster guards fail closed, while the gate stays fail-open;
  - the gate also catches `gh api` merges;
  - the native installer for new PCs;
  - a faster suite with no reruns on an unchanged tree;
  - mod-dev drops its live-check preload;
  - advisor-switch narrowed to large work;
  - a grill-with-docs cue first;
  - a scope marker (not `omitClaudeMd`) for the lead-only text;
  - **Opus 5.5 at a 1M auto-compact window** ("300k was the old setup");
  - scouts may build scratch repos;
  - a scratch subfolder per agent;
  - the browser's output in temp;
  - builders stay strict on git and gh words.
  - Filed as #89 (split from #81) and #90 to #95, plus #97 (README: the lead's toolset and the roster's), which the user asked for after reading the README.
  - **The user's rule for the repo:** claude-setup never names the user's own projects. It describes the global and user setup, and the per-project method in general terms. A hashed deny-list test enforces it. The repo is public, and older commits keep the names; the user chose to leave history as it is.
- **Built.** 11 builder spawns, at most four agents at once, landed one at a time on `setup-review-r1-nits` by the merger, mostly as fast-forwards with no suite rerun.
  - The Python suite went from about 250-400 s in one process to about 45 s with `tests/run.py` (835 tests).
  - The live-checker now holds 6 browser tools, live-checked.
- **Reviewed.** Five `/code-review high` rounds on PR #96:
  - Round 1: 5 findings (1 important). Round 2: 5 (2). Round 3: 9 (1). Round 4: 9 (3). Round 5: 6 (0).
  - Rounds 1 to 4 each found new bypasses or false refusals in git_guard's reading of git and gh words, starting from #81 item 2's scout fix. After round 4 the user chose to restore main's strict reading for every profile ([sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md), attempt 5).
  - After round 3 the user chose to fix only the holes and defer the nits; 18 deferred items are in #98.
  - The summary with every verdict is the gate's comment on PR #96.
- **Merged** as Doofess/claude-setup@460929f; #81 and #88 to #97 closed.
- **The user cut claude-setup's review rounds from five to three** ([rollout](../shared/agent-workflow-rollout.md)). Setup-review round 2 comes next, then marshell.

## Declined offers

Offers the user declined, moved out of the SIM records on 2026-12-01 (attempts there hold accepted changes only; see [SIM records](../shared/sim-design-history.md)).

- **Builders and the merger get the scout's gh rule** (offered 2026-11-30), for [sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md):
  - what: offered: give builders and the merger #81 item 2's scout rule (git and gh count only where a command starts), in #95.
  - why: #81's builder had a `sed` command refused by `git_guard.py builder` because its text held the word `gh`; it used Edit instead.
  - predicted: (not built) fewer false refusals, at the cost of a wider surface for the next review to probe on the two profiles that guard pushes and gh writes.
  - accepted: no, by the user, 2026-11-30 ("Leave builders strict"). The cheap workaround stays: Edit, or a different spelling. #94 item 13 makes the builder files say so.
  - provenance: claude-setup, lead, claude-opus-5-5; integration branch `setup-review-r1-nits`.
  - observed:
  - status: removed
