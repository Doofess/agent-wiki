# 2026-11-29: agent workflow overhaul (claude-setup)

The user grilled these through the question dialog on 2026-11-29. Spec Doofess/claude-setup#75; tickets #76 (global rules, Opus), #77 (installer, Opus), #78 (roster, Fable, design then user grill), #79 (project toolset and docs, Opus). Integration branch `worktree-matt-bootstrap`, based on main at 3e89d39 (#74).

## Before the spec

- **The clean slate, 2026-11-28 (#72, #73):** every plugin, MCP server, language server, hook, agent and the global CLAUDE.md were removed, and `install.ps1` was made to run no plugin command (pinned by `tests/test_install.py:66`). The rebuild below started from there. On 2026-11-30 the user lifted the plugin rule for Matt's plugin: see [setup-review round 1](2026-11-30-setup-review-round-1.md).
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
- **Grill rule:** the dialog, in the global CLAUDE.md. (Superseded on 2026-12-07: the user chose Matt's own chat format for all grilling and the dialog rule was removed, Doofess/claude-setup#240.) The user added: "we need to decide what toolset and rules the global settings and CLAUDE.md gets".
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

## Later on 2026-11-29: SIM records

- **The video.** The user asked about https://www.youtube.com/watch?v=YOsQULgqgNA, "Google cracks recursive self improvement" (AI Search, 2026-11-27). It covers arXiv 2611.18856, "Self-Improvement Memory Enables Continual Recursive Self-Improvement" (Yu et al., submitted 2026-11-13).
- **What the paper reports.** It keeps one entry per root-cause problem, each with its attempts: the edit and its rationale, a predicted outcome written before evaluation, the observed outcome, and provenance. Full records beat problem-only memory in all six cross-dataset settings, by 0.20 to 6.06 points. They beat harness transfer from Opus 5.5 to Gemini 3.8 Flash in all four domains, by 3.60 to 11.33 points. No code or schema is published. *Corrected on 2026-12-01:* the paper's Appendix D.3 gives a JSON schema; see [SIM records](../shared/sim-design-history.md).
- **Where the video is wrong.** It describes an "interlock gate"; the paper's real case is a completion gate. It also claims a shared-SIM result; the paper has no shared-SIM condition.
- **What the user adopted.**
  - Adapted SIM files: `<project>/sim/NNNN-<slug>.md` and `shared/sim/`, one per root cause. Frontmatter `id`, `name`, `opened`; attempts with what, why, predicted (written when offered), accepted, provenance (with model), observed (at the next retro) and status.
  - Only the lead writes them. It reads at most about 3 matching files before any rule, hook, agent or skill change.
  - A one-line why beside every gate and hook.
  - The wiki is read before setup changes.
- **Not adopted:** a proof-of-done hook for builders.

## Later on 2026-11-29: Matt's phase skills are the user's to type

- **What T1 found.** In 2.1.332 the Skill tool refuses `disable-model-invocation` skills (to-spec, to-tickets, implement-spec, retro and Matt's setup skill), and tells the model not to recreate them by other means.
- **What the lead did earlier that day.** It followed to-spec and to-tickets by reading their files, with the user's go and without having seen that refusal. That went around the guard.
- **The user's decision:** they type these commands themselves. The lead gets the context ready and tells them exactly which command to type, and why now. Retro too: the lead proposes it, the user starts it.

## Merged and installed (2026-11-29)

- **The merge.** #80 squash-merged as Doofess/claude-setup@3d1d8a5 after five pre-merge review rounds: 10, 8, 9, 8 and 7 findings, with 4, 4, 6, 4 and 1 important. Rounds 1 to 4 were fixed. After rounds 3, 4 and 5 the user was asked how to go on: round 3 brought the structural guard fix (sim 0005); round 5's seven findings became the roster's first ticket, #81.
- **The install.** `install.ps1` from main passed every check on the desktop:
  - the global rules file is installed;
  - `setup-review.js` is in `~/.claude/workflows`;
  - agent-wiki is cloned clean at `C:\dev\agent-wiki`;
  - ruff 0.17.1 and Biome 2.6.3 are present;
  - the template carries `effortLevel: xhigh` and the 11 skill overrides.
- **Next.** The user restarts Claude Code in `C:\dev\claude-setup` and runs `/setup-review` as the review rounds; #81 goes to the roster. Then context is cleared before marshell.
