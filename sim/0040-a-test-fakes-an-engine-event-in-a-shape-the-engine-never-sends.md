---
id: 0040
name: a test fakes an engine event in a shape the engine never sends
opened: 2026-12-06
---

## Attempt 1 (2026-12-06, claude-setup)
- what: `.claude/agents/mod-dev.md`, at its test step: a test that fakes an engine event builds it in the shape the engine sends, citing the d.ts line or binary evidence; with neither, the builder asks engine-scout. Doofess/claude-setup#239, skill-writer.
- why: on 2026-12-06 T1's resume test modelled a SendMessage resume as more `turn.step`s; engine 2.1.337 raises `agent.spawn` with `resume: { agentId }`. The test passed and the owner's window failed ([the light-mode page](../claude-setup/2026-12-06-light-mode-and-mod-status-bar.md)).
- predicted: the next mod-dev ticket's new event-faking tests each carry a d.ts or binary citation, and its live check finds no event-shape mismatch.
- accepted: yes, by the user, 2026-12-06 ("Engine-backed test events").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@a94a81e.
- observed: due at the next mod-dev ticket after #239 merges.
- status: current
