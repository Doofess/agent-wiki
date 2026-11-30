# 2026-11-28 marshell Claude Code setup rebuild (PR #232)

The project-only Claude Code setup rebuilt after the clean slate (#229) and merged on 2026-11-28 as Doofess/marshell PR #232 (merge commit f7a350c6). Source: auto-memory notes `tool-setup-pending`, `workflows-per-session` and the setup part of `next-slice-maintenance`, moved here on 2026-11-30 by spec #250 (ticket #255). The 2026-11-30 starting state of that setup is on the [rollout page](2026-11-30-agent-workflow-rollout.md); the full record of decisions 1 to 20, the probes and each review's fixes is `docs/superpowers/plans/2026-11-28-claude-code-setup.md` in the repo.

## What was built (2026-11-28)

It took three Fable passes at xhigh, Antigravity's review and five rounds of `/code-review high`. Contents: vendored Superpowers 7.0.2, typescript-native-lsp 2.2.0 and frontend-design plus the repo's own rust-analyzer manifest, all loading from `.claude/skills/` with no install; `.mcp.json` (Chrome DevTools MCP as `webview`, microsoft-learn, context7); the trims (synced plugins, connectors, claude.ai skills, five bundled skills); the hooks (guards that block on failure, S9 for agy, the pre-merge gate, the resume note); the agents `worker` and `marshell-reviewer`; the `agy-ask` skill with `run.mjs`; the user's own CLAUDE.md with the Gotchas and shared rules moved to AGENTS.md. On 2026-11-28, when main got the settings, the lead's session reloaded them live: the three `.mcp.json` servers connected with no approval prompt and the Claude Docs connector dropped. Superpowers' removal is decided in spec #250.

Cleanup done 2026-11-28 with the user's OK: the worktree, the local branch, the session scratch, the handoff notes in marshell-notes and the trashed synced plugins; the remote branch `claude-tooling` was kept.

## The user's cost stance (2026-11-28)

While building the setup the user said: "i'm ok with more token usage than what it was on my prev setup before the reset. take that in mind." Later they asked for three Fable passes at xhigh "just to be omega sure", and fixes between every review round. Cost-motivated cuts by the lead (for example `--no-category-memory`) were reversed; the user's own trims stood (they trimmed for focus, not cost).

## Open after the merge (2026-11-28)

- `/plugin` in a fresh interactive session should list the three `@skills-dir` plugins with no errors (not looked at as of 2026-11-28).
- Issue #233 holds S9's limits (a text guard; a name built at run time gets past it), refused harmless lookups such as `Get-Process agy`, and the resume note's `--git-common-dir` timeout.
- The 6aa-1 branch was cut before #229 and #232; on a CLAUDE.md conflict take main's (6aa-1 merged on 2026-11-29 as PR #228).
- The laptop gets the setup by pulling main; its instructions are `C:\Users\Home Office\OneDrive\Projects\claude-setup\MARSHELL-LAPTOP-SETUP.md`, an untracked file in that clone of claude-setup.

## What was not obvious

- A headless `claude -p --plugin-dir` against the real `~/.claude` is to be avoided.
- `git archive` applies `core.autocrlf`; pass `-c core.autocrlf=false`.
- agy's own allow list runs listed commands even in plan mode.
- A worktree session cannot edit the main checkout. When the session entered the worktree by path, `ExitWorktree` keep brings it back, and then the main checkout's pull and edits work.

## Workflows (the Workflow tool)

- **2026-11-05:** claude-setup #62 put `enableWorkflows: false` at the user level. The user chose that Marshell gets workflows per session, by starting Claude with `claude --settings '{"enableWorkflows":true}'` when a slice should use them, and never as a line in Marshell's `.claude/settings.json`: tools are switched on where they are used, so other sessions pay nothing. Marshell had used workflows in only two sessions (2026-11-03 and 2026-11-05), both after the user asked. An earlier opt-in ("use workflows until the weekly reset") ended 2026-11-05 15:00 +02:00.
- **2026-11-07:** the user turned workflows on mid-session with `/config` ("Set workflows to on") and asked for workflows for 6o's Tasks 5 to 7 and for planning 6q. `/config` may write user-level settings and change this for other projects, so check with `/setup-check` and claude-setup if workflows show up where they should not. Inside a workflow the usual rules held: `-j 4` per cargo build, a worktree per task, literal scratch paths, each result checked by the lead. On 2026-11-30 the rollout kept the Workflow ban (setup-review is user-typed): see the rollout page.
