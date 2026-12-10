---
id: 0053
name: a hook's advice to an agent reaches the owner labelled as an error
opened: 2026-12-10
---

On 2026-12-10, during #400 session 7, the owner saw "PostToolUse:Edit hook reported a problem" with a rustfmt diff from #478's core-builder, and said "its confusing when it looks like this". The hook, Marshell's `.claude/hooks/check-edit.mjs`, gives advice by exiting 2 on purpose, which is the channel to the agent, and Claude Code labels any exit-2 PostToolUse message as a problem in the owner's view. Related: [[0022-hook-and-docs-rule-disagree-on-line-endings]] (another hook-reporting record).

## Attempt 1 (2026-12-10, marshell)
- what: `check-edit.mjs` passes its advice as JSON `additionalContext` with exit 0, once Claude Code's docs and a real subagent run confirm it reaches the agent. Doofess/marshell#480, setup writer, after #400 or when no Rust agent runs.
- why: the owner's 2026-12-10 remark above.
- predicted: after #480 lands, no "hook reported a problem" line from check-edit reaches the owner's view, and builders still fix rustfmt diffs at the edit (their commits pass `cargo fmt --all --check`).
- accepted: by the owner, 2026-12-10 ("its confusing when it looks like this", in answer to the offer).
- provenance: marshell, lead session 7 of #400, Opus 5.5.
- observed: due at #480's merge and the first builder edit after it that rustfmt would change.
- status: current
