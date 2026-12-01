---
id: 0004
name: an agent's worktree starts on main, not the lead's integration branch
opened: 2026-11-29
---

## Attempt 1 (2026-11-29)
- what: `"worktree": {"baseRef": "head"}` in claude-setup's `.claude/settings.json`. The builders' "check the base, reset if wrong" step stays as a backstop.
- why: T3's probe showed an agent worktree created with `isolation: worktree` started at main's commit, not at the lead's newer HEAD (2.1.332). On 2026-11-29 every T1 to T4 brief had to start with "reset onto 401341d".
- predicted: builder worktrees start at the integration tip, and the reset step no longer fires.
- accepted: yes, by the user, 2026-11-29 (roster grill, Q8).
- provenance: claude-setup, T3 (Fable) design, worktree probe c5. Lands in T3 Stage 2 (#78).
- observed: due at the first implement-spec run.
- status: current
