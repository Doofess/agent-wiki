# 2026-11-30 marshell agent workflow rollout

Step 2 of the [agent workflow rollout](../shared/agent-workflow-rollout.md). It started on 2026-11-30 in a fresh lead session in `C:\dev\Airport`, at Doofess/marshell@f3d163f2.

## Starting state (2026-11-30, at Doofess/marshell@f3d163f2)

- **The repo is public.** It already tracks a Claude Code setup from PR #232 (2026-11-28):
  - `CLAUDE.md`, which imports `AGENTS.md` and `SCOPE.md`;
  - `.claude/agents/`: `worker`, `marshell-reviewer`;
  - `.claude/hooks/`: the file and shell guards and a session-start note, with tests run by `pnpm test:claude`;
  - `.claude/rules/`, `.claude/skills/` (superpowers and frontend-design vendored, plus `agy-ask`, `marshell-live-check` and `marshell-ship`), and `.claude/settings.json`;
  - `.mcp.json` (webview, microsoft-learn, context7) and `.worktreeinclude`;
  - `docs/adr/0001-threat-model.md`.
- **Matt Pocock's plugin is not enabled.** The `enabledPlugins` in `.claude/settings.json` list only the `@skills-dir` plugins and three `@synced` ones turned off.
- **Main is already protected.** The ruleset `protect-main` covers the rollout's hard barrier (see the rollout page, "Guards and GitHub protection").
- **150 merged PRs** (`gh pr list --state merged`) to size the roster from.

## Decisions

- **2026-11-30, the user:** the "not on GitHub" rule covers the public claude-setup repo, not marshell. Marshell keeps its own setup committed, specs and tickets go to GitHub Issues on Doofess/marshell, and the wiki's marshell pages are pushed as usual. See the rollout page, "claude-setup stays generic".
- **2026-11-30, the user:** marshell's closing `/setup-review` gets 3 rounds ("3 should be enough"). It stops after round 3 and files the remaining findings as issues for later sessions. A fourth round runs only if round 3's findings are too important to leave.
