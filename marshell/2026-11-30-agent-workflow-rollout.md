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
- **2026-11-30, the user:** 6aa-2 waits. "I want to rewrite the future plans for Marshell to be more suited the new setup": the roadmap (6aa-2 to 6aa-4, 8b to 8h, #221 and the rest of `docs/PLAN.md` §9) gets reworked for Matt's flow as part of this step's grilling. The same day, the 6aa-1 leftovers were cleared from the main checkout: the worktree was already unregistered, the branch was gone locally and on origin, and the stray `node_modules` folder was removed.
- **2026-11-30, the user:** marshell's closing `/setup-review` gets 3 rounds ("3 should be enough"). It stops after round 3 and files the remaining findings as issues for later sessions. A fourth round runs only if round 3's findings are too important to leave.

## The setup against the global layer (as of Doofess/marshell@f3d163f2; read 2026-11-30 by an Explore agent)

This is the grilling agenda. Each item is a place where marshell's PR #232 setup and the global layer or the rollout rules disagree. Line numbers are in marshell's files at that commit.

- **Parallel cap.** `CLAUDE.md:97` and `:117` say two or three subagents at once, never more than three, and one writer. The global rules say three to four in the background. `/setup-review` runs about 16 agents.
- **Planning method.** `CLAUDE.md:26-52` runs a superpowers slice: brainstorming, the decisions in PLAN §9, writing-plans into `docs/superpowers/plans/`, two Plan reviewers, then subagent-driven-development with a ledger. The rollout's method is grill-with-docs, to-spec, to-tickets and implement-spec. The vendored superpowers SessionStart hook loads `using-superpowers` in every session.
- **Workflows.** `CLAUDE.md:124` bans the Workflow tool unless the user asks in the session. The closing `/setup-review` is user-typed, so it fits that exception.
- **MCP servers.** `.mcp.json` gives `webview`, `microsoft-learn` and `context7` to the lead and every subagent, and `settings.json:23` approves all three. The rollout puts each server in the frontmatter of the one agent that needs it. `AGENTS.md:80` says Copilot CLI and Qwen Code also read `.mcp.json`.
- **Memory.** `CLAUDE.md:165-167` keeps session state in auto-memory and the gitignored ledger. The global rules keep only preferences in auto-memory and put project history in the wiki, and marshell's files never mention the wiki.
- **Who builds.** Marshell lets the lead build in several places:
  - a quick change, `:83`;
  - the one-commit path, `:20`;
  - executing-plans with no worker, `:42`;
  - live checks in the lead, `:161`.

  The global rules delegate all building.
- **Gates.**
  - The pre-merge gate's matcher is `Bash|PowerShell`, without claude-setup's `Monitor` (`settings.json:52`).
  - It has `onFailure: block`, where claude-setup's gate stays fail-open.
  - `CLAUDE.md:134` says "/code-review included", which becomes ambiguous once Matt's plugin brings its own `code-review` (see engine facts, Skills).
- **Isolation ban.** `CLAUDE.md:117-120` gives two reasons. The first, a worktree cut from origin/main, is fixed by `worktree.baseRef: "head"`, which marshell lacks. The second, cargo running out of memory past four jobs, still holds.

Next to claude-setup's roster (11 agents, as of Doofess/claude-setup@16a95f3), marshell has two agents.
- **`worker`:** Sonnet at medium. It has no tools list, so it inherits every tool and all three MCP servers. Its rules are text only: it can push, and `checkout` and `restore` are unguarded.
- **`marshell-reviewer`:** Opus at xhigh, Read/Grep/Glob/Bash. It has no git guard and no LSP.
- **Missing everywhere:**
  - per-agent guard hooks;
  - check hooks after an edit;
  - preloaded skills;
  - `omitClaudeMd` and `maxTurns`;
  - a merger;
  - scouts;
  - a test runner.

Every subagent loads about 27.7 KB of instruction files (`CLAUDE.md`, `AGENTS.md`, `SCOPE.md`).
