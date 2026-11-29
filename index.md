# agent-wiki

The agents' wiki: dated history of decisions, findings and lessons, kept by each project's team-lead session (chief-of-staff). History, not the present: every claim carries a date or a commit.

## Shared

- [Agent workflow rollout](shared/agent-workflow-rollout.md): the order projects get the new setup, and why (2026-11-29).
- [Claude Code engine facts](shared/claude-code-engine-facts.md): engine behaviour proven by probes, with version and date.

## claude-setup

- [2026-11-29 agent workflow overhaul](claude-setup/2026-11-29-agent-workflow-overhaul.md): the grilling decisions behind spec #75 and its four tickets.

### claude-setup SIM records

- [0001 a bare skill name runs Claude Code's built-in](claude-setup/sim/0001-bare-skill-name-runs-the-builtin.md): skills, code-review, collisions.
- [0002 the model works around user-only phase skills](claude-setup/sim/0002-model-recreates-user-only-skills.md): chief-of-staff, to-spec, to-tickets, retro.
- [0003 the main session spawns too few subagents](claude-setup/sim/0003-lead-spawns-too-few-agents.md): lead rules, parallelism.
- [0004 an agent's worktree starts on main](claude-setup/sim/0004-agent-worktree-starts-on-main.md): worktree.baseRef, builders.
- [0005 text guards get bypassed round after round](claude-setup/sim/0005-text-guards-get-bypassed.md): demo_guard, the repo guard, branch protection.
