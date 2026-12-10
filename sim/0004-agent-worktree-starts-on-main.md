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

## Attempt 3 (2026-12-10, claude-setup)
- what: each builder's base step resets a fresh worktree to its integration branch unconditionally and checks HEAD equals the tip; the ancestry check stays for resumes. Five files in `.claude/agents/`. Doofess/claude-setup#273, skill-writer.
- why: matched here: the worktree starts at the lead's HEAD, which may be another integration branch. On 2026-12-10 the lead's checkout was on `devops-manifest-250` (descended from main) when #270's builder started; the ancestry check against `brief-edit-line-270` would have passed and kept the manifest commits. Only a reset the lead wrote into the brief stopped it.
- predicted: the next builder spawned while the lead's checkout is on another branch reports a base equal to its own integration tip, with no reset in its brief.
- accepted: by the owner, 2026-12-10 (retro, "the recommended on all these points").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-10 retro of the #259/#250 session; Doofess/claude-setup#273.
- landed: 2026-12-10, `Doofess/claude-setup@ca2c1a6` (PR #280, four review rounds; rounds 1 to 3 fixed two stale manifest entries, an unguarded branch delete and a resume that could reach the base reset); `install.ps1` ran from main the same day.
- observed: due at the next builder spawned while the lead's checkout is on another branch, once #273 lands.
- status: current
