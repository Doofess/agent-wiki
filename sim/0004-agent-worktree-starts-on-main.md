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
- observed: 2026-12-01, held in marshell's #266 run. Every builder spawned with `isolation: worktree` started at the lead's integration tip: #268's and #273's merges of the tip were "Already up to date", and #269's brought only an earlier merge. No reset was needed.
- status: current

## Attempt 2 (2026-12-01, omnichannel-platform)
- what: a `WorktreeCreate` hook (`.claude/hooks/worktree-create.mjs`) makes every worktree, a writer's or EnterWorktree's, from the caller's HEAD under the main checkout's `.claude/worktrees/`, copies the `.worktreeinclude` files, and runs `pnpm install` and Electron's `install.js`. #255 (setup-writer).
- why: matches the record's root cause (a worktree that starts on the wrong commit). Grilling round 1 chose `isolation: worktree` with `worktree.baseRef: "head"`, the setting attempt 1 relies on; this repo had neither, and it needs a prepared worktree too (pnpm 12 here never runs Electron's postinstall).
- predicted: every writer's worktree in the first implement-spec run starts at the integration tip with its dependencies installed, and no brief needs a "reset onto <sha>" step.
- accepted: the user, 2026-12-01 (grilling round 1: "`isolation: worktree`, `worktree.baseRef: "head"`, `pnpm install` per worktree", the lead's recommended option).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #255 (55ef274d; merged cb4a4396).
- observed: 2026-12-01: held. #255's live proof, a headless `docs-writer` spawn, started at 55ef274d (the integration tip), not at main, and its `pnpm test` passed 1,755 tests; every writer of the #251 run started at the integration tip. Side effect: Claude Code never removes hook-made worktrees (see candidates).
- status: current

---
