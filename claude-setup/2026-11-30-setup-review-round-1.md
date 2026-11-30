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
- **#84, the machine-checker skips setup-check step 8 (Global layer).** Its step numbers predate #80. See [sim 0006](sim/0006-agent-text-copies-drift.md).
- **#85, demo_guard lets `% Terminate` and `% CloseMainWindow` through.** See [sim 0005](sim/0005-text-guards-get-bypassed.md), attempt 3.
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
