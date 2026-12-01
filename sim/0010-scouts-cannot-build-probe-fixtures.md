---
id: 0010
name: read-only scouts can't build the fixtures a probe needs
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: #95 item 5. `git_guard.py scout` allows, for the scout profile only, `git init` and git writes inside a repo created that way, under the session's scratch or temp folder only, never in a claude-setup checkout, a worktree or the wiki clone. CLAUDE.md's scout rows and the scouts' files say so.
- why: on 2026-11-30 engine-scout could not probe the engine's worktree-isolation shell check, because the guard refused `git init` in a scratch folder. Its finding rests on reading the binary only (`shared/notes/claude-code/2026-11-30-isolated-worktree-shell-check-2.1.332.md`).
- predicted: the next scout question that needs a scratch repo comes back with an observed probe, not a binary read, and no scout writes to the repo, a worktree or the wiki outside its notes folder. setup-review round 2's safety factor finds no way to use the allowance on the real checkout with an honest command.
- accepted: yes, by the user, 2026-11-30 ("Allow git init in scratch only").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798. Builder: skill-writer on #95.
- observed: held (2026-11-30): engine-scout's resume probe built and used a scratch repo under the temp folder, reported an observed `pwd`, and wrote nothing in the repo or the wiki but its notes (engine facts, "Resuming an isolated agent"). Filled 2026-12-01.
- status: current
