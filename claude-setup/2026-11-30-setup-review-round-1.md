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
