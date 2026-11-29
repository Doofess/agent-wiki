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
- status: current
