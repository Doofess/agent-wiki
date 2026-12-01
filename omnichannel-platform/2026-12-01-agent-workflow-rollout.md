# 2026-12-01 omnichannel-platform agent workflow rollout

Step 3 of the [agent workflow rollout](../shared/agent-workflow-rollout.md). It started on 2026-12-01 in a fresh lead session in `C:\dev\omnichannel-platform` on the desktop PC, at Doofess/omnichannel-platform@85977d78. The user's goal that day: "do the same setup overhaul that we are doing to Marshell" ([marshell rollout](../marshell/2026-11-30-agent-workflow-rollout.md)).

## Starting state (2026-12-01, at Doofess/omnichannel-platform@85977d78)

- **The clone was current.** The desktop's checkout matched `origin/main` after a fetch: clean, no other local branches or worktrees, no open pull requests. The rollout's "push laptop work before its session" could not be checked from the desktop.
- **The repo is private.** 189 merged PRs and 17 open issues (`gh`, 2026-12-01). `deleteBranchOnMerge` is on and the default merge method is a merge commit.
- **Main is protected.** The ruleset "Protect main" (id 25596203) is active on the default branch: no deletion, no force-push, a pull request with 0 approvals, the required check `check`. Its one bypass actor is the repository admin role, with bypass mode `pull_request`. The lead's reading, not yet verified: the owner can merge a pull request past the required check, which is narrower than the rollout's "admins included".
- **Matt's plugin is not enabled.** `claude plugin list` in this checkout showed `mattpocock-skills@claude-plugins-official` 1.3.1 installed at project scope for other projects and disabled here.
- **The setup** comes from claude-setup's clean slate of 2026-11-28: `CLAUDE.md` importing `AGENTS.md` (25,283 bytes; shared with Codex), six files in `.claude/rules/`, five agents in `.claude/agents/` (`android`, `backend`, `desktop`, `omni-reviewer`, `worker`), hooks in `.claude/hooks/` (`agent-areas.mjs` holds each domain agent's folders), and vendored skills in `.claude/skills/` including superpowers.
- **No auto-memory** files existed for this project.
- **This PC:** the SessionStart note said `.claude/settings.local.json` lacks the `syncClaudeAiSkills` and `syncClaudeAiPlugins` keys and kotlin-lsp 271.2085.0 is not installed.
- **The global layer:** claude-setup's main at Doofess/claude-setup@3a7845e.
