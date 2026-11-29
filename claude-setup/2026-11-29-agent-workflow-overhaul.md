# 2026-11-29: agent workflow overhaul (claude-setup)

The user grilled these through the question dialog on 2026-11-29. Spec Doofess/claude-setup#75; tickets #76 (global rules, Opus), #77 (installer, Opus), #78 (roster, Fable, design then user grill), #79 (project toolset and docs, Opus). Integration branch `worktree-matt-bootstrap`, based on main at 3e89d39 (#74).

## Before the spec

- **#74, merged 2026-11-29 as 3e89d39:** this repo's own toolset.
  - Playwright MCP in `.mcp.json` (the user picked it over Claude in Chrome: "its own browser").
  - 14 skills trimmed, claude.ai connectors off, the pre-merge gate as the only hook.
  - Web reading needed no change.
- **Matt's plugin:** `mattpocock-skills` (version 1.3.1 at the marketplace pin) installed at project scope in commit 401341d.

## Decisions

All on the recommended option unless noted.

- **Skills source:** Matt's plugin per project, not a pinned copy, not user-wide.
- **Main agent:** Opus at xhigh from the user settings template.
- **Lead role:** it delegates all building; trivial jobs only it does itself.
- **Tracker:** GitHub Issues. **Loop:** Matt's agent loop (implement-spec). **Pilot:** claude-setup. **Agent files:** per project only.
- **Grill rule:** the dialog, in the global CLAUDE.md. The user added: "we need to decide what toolset and rules the global settings and CLAUDE.md gets".
- **Global rules:** team-lead rules, Matt's plan lines, GitHub via gh (the skill-router hint was not chosen).
- **Skill trims:** the 11 universal ones move to the user template.
- **Roster:** the first 6-agent proposal was rejected. The user: "bigger roster for bigger variety and make sure each project's roster is best suited for it". An 11-agent roster sized from 74 PRs was approved.
- **Old plans:** the superpowers plans are deleted.
- **Reviews:** both. Matt's code-review inside his skills, Claude Code's `/code-review high` at merge.
- **chief-of-staff:** adopted; its wiki is this repo (Doofess/agent-wiki). Wiki for projects, memory for the user. Always on.
- **Later requests the same day:**
  - "use like four sub agents, one of them should be fable": the roster ticket runs on Fable.
  - Every agent's toolset "as refined and as nit picky as possible": skills, MCP servers, language servers, hooks, plugins.
  - "at least 3-4 subagents while I work": a lead rule, parallel by default.

## Lessons

- **Name collision:** Matt's implement and implement-spec call a bare `code-review`, which would run Claude Code's review, not his. Hence the mapping rule.
- **Grilling order:** Matt's setup, to-spec, to-tickets and implement-spec are `disable-model-invocation`. With the user's go, the lead followed their procedures from the files instead of making the user type four commands.
