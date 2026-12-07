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
- observed: 2026-11-30, held for rounds 1 to 3, the only rounds that ran (found by the 2026-12-08 sweep). Each round's fix batch ran builders side by side at the rule's ceiling: round 1, five builders at once, then 11 spawns at most four at once; round 2, nine spawns at most four at once; round 3, eight spawns at most four at once, then four fix builders in parallel (the round pages for rounds 1 to 3). Rounds 4 and 5 never ran, by the user's decision to cap claude-setup at three rounds.
- observed (2026-11-30, the plans-and-roster session, PRs #121 to #128): mostly one or two agents ran at once. Each PR was a chain (builder, merger, review, fix builder, merger, review), and the flow allows one integration branch and one merger at a time in the lead's checkout. Parallel runs came only from side work beside the chain (wiki, cross-session messages, an engine-scout during the retro). The flow's chain shape, not the rule, bounded it.
- status: current

## Attempt 2 (2026-11-30)
- what: a third line in the global Plans rule (`global/CLAUDE.md`, `## Plans`): name the agent for each step, and mark which steps run in parallel. Part of Doofess/claude-setup#120 for skill-writer, on integration branch `plans-roster-routing`, together with [sim 0015](0015-plan-chain-does-not-route-to-the-roster.md)'s routing rule.
- why: on 2026-11-30 the lead reviewed whether plans fit the roster. Matt's two plan lines (concise, open questions at the end) say nothing about who does each step or what runs side by side. So a plan can be approved with no parallel steps, and the user sees too few agents only after dispatch.
- predicted: every plan the lead shows names an agent for each step and marks its parallel lanes. Where it shows them, three to four agents run at once.
- accepted: yes, by the user, 2026-11-30 ("Add it").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@16a95f3, #120.
- outcome (2026-11-30): merged as Doofess/claude-setup@64d5464 (PR #121). #122 moves the line above the end-of-plan line and marks it in GLOSSARY.md as this setup's own, not Matt's.
- observed: 2026-11-30, partly held (found by the 2026-12-08 sweep, which searched lead transcripts for plan-like text and could miss a plan worded otherwise). The first plan found after the install (marshell rollout session `712965b3`, 22:18Z) named an agent for each step but marked no parallel lanes: the steps ran as a chain. Later plans marked them: marshell's of 2026-12-05 (`9e6e1e40`) and claude-setup's of 2026-12-06 (`2fc36262`). Not seen: three to four agents at once off those plans (the 2026-12-05 plan ran two).
- status: current

## Attempt 3 (2026-12-01, omnichannel-platform)
- what: the standing rule reaches the project: `CLAUDE.md` says the lead runs three to four agents at once, each writer (`clients`, `server`, `setup-writer`, `docs-writer`, `scout`) in its own worktree (#261, merged ca3bd06a); the worktrees come from a `WorktreeCreate` hook (#255, merged cb4a4396).
- why: matches the record: the old omnichannel `CLAUDE.md:41` ran dispatches in parallel only when their files didn't overlap and set no cap, and the lead built (`:19`, `:43`, `:47`). Grilling round 1 ruled "three to four at once, each writer in its own worktree".
- predicted: in omnichannel-platform's first slice's implement-spec run, three to four agents run at once whenever tickets have no edge between them; setup-review round 1 finds the cap stated once and not contradicted. (The #251 run itself was bounded by its deliberate ticket edges, e.g. the settings.json chain #254 to #258.)
- accepted: the user, 2026-12-01 (grilling round 1: "Parallel: three to four at once, each writer in its own worktree", the lead's recommended option).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #255 (merged cb4a4396) and #261 (merged ca3bd06a).
- observed: due at the first slice's implement-spec run (slice 1, #242).
- status: current

## Attempt 4 (2026-12-03, omnichannel-platform)
- what: tickets that only share a file, such as `.claude/settings.json` or the session-start hook, no longer get "blocked by" edges. They run in parallel. Before reporting, each builder merges the integration tip into its own branch and settles that file's conflict there, so the merger gets a clean merge. Edges stay only for real build order (database → api → windows → android). The change touches `CLAUDE.md`'s Ticket routing and the builders' files. It goes into the fix spec of omnichannel-platform's setup-review round 1 (setup-writer).
- why: the merger can't settle conflicts, so in the #251 run the lead chained the tickets that edit one shared file, the settings.json chain #254 to #258 among them, as attempt 3 notes. That kept one or two agents on them instead of three to four. It came up as the lead's friction offer after #251.
- predicted: in slice 1's implement-spec run (#242), tickets that share only a file run at once, and the merger sends no merge conflict back to a builder.
- accepted: yes, by the user, 2026-12-03 ("Parallel, builder settles (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, agent-rollout at eebfa21d.
- observed: due at slice 1's implement-spec run (#242).
- status: current

---
