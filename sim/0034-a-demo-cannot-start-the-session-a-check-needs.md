---
id: 0034
name: a demo can't start the session a live check needs
opened: 2026-12-05
---

## Attempt 1 (2026-12-05, claude-setup)
- what: `.claude/skills/live-check/capture.ps1` gains an agent option (`--agent <name>`) and an optional second prompt, sent once the first turn ends, with the capture after the second turn. Doofess/claude-setup#223, skill-writer, integration branch `followups-2026-12-05`.
- why: on 2026-12-05 #182's story 52 asked for `/context` in a fresh `designer` session. capture.ps1 couldn't pass `--agent`, and the designer's `initialPrompt` runs `/designer-loop` first, so the owner measured it by hand ([the designer run](../claude-setup/2026-12-04-designer-implement-spec.md), "After the merge").
- predicted: #223's live check, a demo `designer` session that captures `/context` after the agent's first turn, runs from capture.ps1 alone, and the next live check that needs an agent session needs no step by the owner.
- accepted: yes, by the user, 2026-12-05 ("Yes, add both").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@60a4c14.
- observed: 2026-12-05, #223's live check held. One `capture.ps1 -Agent designer -Then /context` call on c7cb559 started `@designer`, waited for `/designer-loop`'s turn to end, sent `/context`, captured its output (28.3k/300k) and stopped the demo, in about 26 s with no step by the owner and no trust prompt. Focus wasn't observable from the agent. Then on 2026-12-06 the next one failed the prediction: PR #233's check of a SendMessage-resumed agent row needed the Agent and SendMessage tools, a demo with a prompt runs in dontAsk with a no-tool system prompt, so the live-checker made no capture and the owner opened the window ([the light-mode page](../claude-setup/2026-12-06-light-mode-and-mod-status-bar.md)).
- status: current

## Attempt 2 (2026-12-06, claude-setup)
- what: `capture.ps1` gains a way to run a demo that can use tools (Agent, SendMessage, a shell), confined to a fresh scratch project folder; the live-check skill documents it. Doofess/claude-setup#236, skill-writer.
- why: attempt 1's prediction failed on 2026-12-06: PR #233's SendMessage-resume check needed tools, a demo with a prompt runs in `dontAsk` with a no-tool system prompt, and the owner opened the window ([the light-mode page](../claude-setup/2026-12-06-light-mode-and-mod-status-bar.md)). Matched here: same root cause, a demo can't be the session the check needs.
- predicted: #236's live check runs a background agent, a SendMessage resume and a capture from one capture.ps1 call with no step by the owner; the next live check that needs a tool runs the same way.
- accepted: yes, by the user, 2026-12-06 ("Demos that can use tools").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@a94a81e.
- observed: due at #236's live check.
- status: current
