---
id: 0003
name: the main session spawns too few subagents
opened: 2026-11-29
---

## Attempt 1 (2026-11-29)
- what: global rule in `global/CLAUDE.md`: whenever the work splits into independent parts, the lead keeps three to four agents running at once, in the background. The rule says outright that it overrides Claude Code's built-in "when in doubt, don't spawn".
- why: the user said "i'm not seeing the main session spawning sub agents that much". Claude Code's own guidance leans against spawning agents.
- predicted: in sessions under the installed rules, research, building and verifying run side by side, with three to four agents live whenever the work splits.
- accepted: yes, by the user, 2026-11-29 ("at least 3-4 subagents while i work").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@6173f7e (T1, #76).
- observed: due at review rounds 1 to 5 after the restart.
- observed (2026-11-30, the plans-and-roster session, PRs #121 to #128): mostly one or two agents ran at once. Each PR was a chain (builder, merger, review, fix builder, merger, review), and the flow allows one integration branch and one merger at a time in the lead's checkout. Parallel runs came only from side work beside the chain (wiki, cross-session messages, an engine-scout during the retro). The flow's chain shape, not the rule, bounded it.
- status: current

## Attempt 2 (2026-11-30)
- what: a third line in the global Plans rule (`global/CLAUDE.md`, `## Plans`): name the agent for each step, and mark which steps run in parallel. Part of Doofess/claude-setup#120 for skill-writer, on integration branch `plans-roster-routing`, together with [sim 0015](0015-plan-chain-does-not-route-to-the-roster.md)'s routing rule.
- why: on 2026-11-30 the lead reviewed whether plans fit the roster. Matt's two plan lines (concise, open questions at the end) say nothing about who does each step or what runs side by side. So a plan can be approved with no parallel steps, and the user sees too few agents only after dispatch.
- predicted: every plan the lead shows names an agent for each step and marks its parallel lanes. Where it shows them, three to four agents run at once.
- accepted: yes, by the user, 2026-11-30 ("Add it").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@16a95f3, #120.
- outcome (2026-11-30): merged as Doofess/claude-setup@64d5464 (PR #121). #122 moves the line above the end-of-plan line and marks it in GLOSSARY.md as this setup's own, not Matt's.
- observed: due at the first plan shown after #120 is installed.
- status: current
