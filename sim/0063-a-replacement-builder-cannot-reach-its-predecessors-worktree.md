---
id: 0063
name: a replacement builder cannot reach its predecessor's worktree
opened: 2026-12-17
---

On 2026-12-17 (PR #386's review fixes, after a session refresh), three builders had stopped with fixes uncommitted in their worktrees. The lead briefed a fresh builder for each to work in the old worktree, as `## Flow` names only the branch. Claude Code's worktree isolation refused every git call a subagent aimed outside its own worktree ("This agent is isolated in the worktree ..."), so #374's builder stopped with the fix finished but uncommitted. The lead saved each old worktree's diff as a patch, and a fresh builder applied it in its own worktree. #373's builder re-made the one-file edit by hand. All three reported the brief's step as friction. Related to [0017](0017-fix-rounds-respawn-builders-from-scratch.md) (attempt 3 left "how a fresh agent takes over the old branch" open) and [0050](0050-a-paused-builders-unchanged-worktree-is-removed.md).

## Attempt 1 (2026-12-17, claude-setup)
- what: claude-setup's `CLAUDE.md` `## Flow`: before a replacement builder takes over a stopped builder's ticket, the lead saves the old worktree's uncommitted diff (`git -C <old worktree> diff --binary`, untracked files included) to a patch in its scratchpad. The brief names the old branch, if it holds commits past the integration tip, and the patch, never the old worktree. The builders' Base step: after `git merge <branch>`, `git apply --3way <patch>` when the brief names one. The old worktree stays until the PR merges, as now. Ticket for skill-writer.
- why: the 2026-12-17 event above; the owner accepted the offer the same day ("recommended to all").
- predicted: the next replacement builder for a stopped builder with uncommitted work gets a patch in its brief, applies it in its own worktree, reports no isolation refusal or friction about it, and loses no edit.
- accepted: by the owner, 2026-12-17.
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-17, PR #386's review fixes.
- landed: 2026-12-17, `Doofess/claude-setup@89e8b4d` (PR #391, one review round: the removal rule now waits for the replacement's report instead of `git apply -R --check`, the patch goes to a full path, and a worktree mid-merge goes to the owner).
- observed: 2026-12-23, held (Doofess/better-tui#12, across two lead sessions): the brief named the first lead's patch, the replacement `mod-dev` applied it in its own worktree, reported no isolation refusal and lost no edit; the old worktree went once the patch was committed.
- status: current
