---
id: 0009
name: a guard misses the agents or failure modes it was meant to cover
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: (a) demo_guard is wired into all 11 roster agents, not only the three that preload live-check. The lead and the built-in agents stay unguarded. (b) The roster's guard hooks fail closed: a guard that cannot run (python missing, a syntax error, a bad import) refuses the command. The pre-merge gate stays fail-open, as documented, because it is global and must not block a PC before install. One ticket for skill-writer on integration branch `setup-review-r1-nits`.
- why: setup-review round 1 nits (2026-11-30). live-check is model-invocable, so any agent holding the Skill tool can load it and start a demo with no demo_guard. Hooks that exit with anything other than 2 are non-blocking, so a broken guard lets every command through.
- predicted: setup-review round 2 reports no roster agent that can start a demo without demo_guard, and no roster guard that lets a command through when it cannot run. The lead's own sessions are unchanged.
- accepted: yes, by the user, 2026-11-30 ("Every roster agent"; "Agent guards closed, gate open").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798.
- observed:
- status: current
