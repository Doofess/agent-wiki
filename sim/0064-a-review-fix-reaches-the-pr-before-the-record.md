---
id: 0064
name: a review fix reaches the pull request before the lead records the reviewed head
opened: 2026-12-19
---

## Attempt 1 (2026-12-19, claude-setup)
- what: one line in `.claude/agents/merger.md`: on a branch with an open pull request, push only once the lead's brief says the review record for its head is taken (`gate.py record … --pending`). Skill-writer ticket, on the `setup-fixes` integration branch; its case pass (clash question) runs first.
- why: on 2026-12-18 PR #399's merger pushed the burst-capture branch carrying round 1's fixes before the lead recorded the reviewed head. The gate then refused the record (the head had moved), so a second review round ran ([page](../claude-setup/2026-12-18-better-tui-bundled-font.md), 2026-12-18 entries). The lead's brief had told it to push; nothing in the merger's file said to wait.
- predicted: on the next PR whose review round has fixes, the merger pushes them only after the lead's `--pending` record, and the gate takes the `--fixes-of` record in that one round.
- accepted: by the owner, 2026-12-19 ("yes to all", Q5a).
- provenance: claude-setup, lead session `claude-setup-lead-f522` (Opus 5.5), 2026-12-19.
- observed: due at the next PR whose review round has fixes, once the line lands.
- status: current
