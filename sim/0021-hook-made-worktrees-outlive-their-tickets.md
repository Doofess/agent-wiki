---
id: 0021
name: hook-made worktrees outlive their tickets, and removing them leaves folders behind
opened: 2026-12-03
---

## Attempt 1 (2026-12-03, omnichannel-platform)
- what: a new script, `scripts/worktrees/remove.mjs <path>`, built by setup-writer in the fix spec of omnichannel-platform's setup-review round 1. It:
  - runs `git worktree remove`;
  - checks that every junction left in the folder points inside that folder;
  - deletes that one folder;
  - deletes the branch when it is merged into the integration branch.

  It refuses any path that isn't directly under the main checkout's `.claude/worktrees/` and listed by `git worktree list`. `CLAUDE.md`'s Worktrees section points at it.
- why: Claude Code never removes the worktrees that a `WorktreeCreate` hook makes ([sim 0004](0004-agent-worktree-starts-on-main.md), attempt 2's side effect). `git worktree remove` then leaves the folder behind:
  - 2026-12-01, `matt-plugin`: the folder kept 2,156 ignored `node_modules` junctions, and the lead deleted it by hand.
  - 2026-12-03, the #251 clean-up (34 worktrees of about 300 MB each): `git worktree remove` deregistered all 30 it was given, but failed with "Filename too long" on 27 of them and left their folders, tracked files and `node_modules` included. `core.longpaths` is unset in this clone, and pnpm's paths pass 260 characters.

  Marshell's worktrees show the same leftovers. This is not the same root cause as 0004 (the commit a worktree starts on) or [0011](0011-agents-write-into-shared-places.md) (writes into shared places). Here the cause is the worktree's lifecycle.
- predicted: at the next spec's clean-up, removal leaves no folder behind under `.claude/worktrees/`, and the lead writes no Remove-Item by hand. The script needs long-path support (for example `git -c core.longpaths=true worktree remove`) to get there.
- accepted: yes, by the user, 2026-12-03 ("Add the script (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, agent-rollout at eebfa21d.
- observed: 2026-12-05, held (found by the 2026-12-08 sweep; the user ruled on 2026-12-08 that spec #291's clean-up, the first after `remove.mjs` merged, counts as the event). `remove.mjs` removed all 29 worktrees with nothing left behind, and the lead removed only the `%TEMP%` scratch folders by hand (`C--dev-omnichannel-platform\698de5b4-279b-451c-8b2a-70bd2824d8d5.jsonl`). An empty `agent-rollout\supabase\snippets` reappeared under `.claude\worktrees\` about nine hours later, from something outside the removal (a guess: the Supabase stack; not checked).
- status: current

---
