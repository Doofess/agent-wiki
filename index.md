# agent-wiki

The agents' wiki: dated history of decisions, findings and lessons, kept by each project's team-lead session (chief-of-staff). History, not the present: every claim carries a date or a commit.

## Shared

- [Agent workflow rollout](shared/agent-workflow-rollout.md): the order projects get the new setup, and why (2026-11-29).
- [Claude Code engine facts](shared/claude-code-engine-facts.md): engine behaviour proven by probes, with version and date (subagents, skills, project config, mod surfaces).
- [Desktop health baseline](shared/desktop-health-2026-10.md): the desktop PC's 2026-10-09 health pass, its open items and what was changed.

## claude-setup

- [2026-11-29 agent workflow overhaul](claude-setup/2026-11-29-agent-workflow-overhaul.md): the clean slate, then the grilling decisions behind spec #75 and its four tickets.
- [2026-11-30 setup-review round 1](claude-setup/2026-11-30-setup-review-round-1.md): 41 confirmed findings, the 5 important problems as #82 to #86, the plugin-install decision, merged as PR #87 and installed.
- [Demo window captures](claude-setup/demo-window-captures.md): how a real Claude Code window gets screenshotted, from hand captures (2026-10) to the live-check skill and stop-demo.ps1.
- [session-cards mod](claude-setup/session-cards-mod.md): how the mod is loaded and live-checked, and the changes the engine's surfaces forced (2026-10).

### claude-setup SIM records

- [0001 a bare skill name runs Claude Code's built-in](claude-setup/sim/0001-bare-skill-name-runs-the-builtin.md): skills, code-review, collisions.
- [0002 the model works around user-only phase skills](claude-setup/sim/0002-model-recreates-user-only-skills.md): chief-of-staff, to-spec, to-tickets, retro.
- [0003 the main session spawns too few subagents](claude-setup/sim/0003-lead-spawns-too-few-agents.md): lead rules, parallelism.
- [0004 an agent's worktree starts on main](claude-setup/sim/0004-agent-worktree-starts-on-main.md): worktree.baseRef, builders.
- [0005 text guards get bypassed round after round](claude-setup/sim/0005-text-guards-get-bypassed.md): demo_guard, the repo guard, branch protection.
- [0006 agent files copy facts, and the copies drift](claude-setup/sim/0006-agent-text-copies-drift.md): agent files, setup-check steps, suite timing, roster tests.
