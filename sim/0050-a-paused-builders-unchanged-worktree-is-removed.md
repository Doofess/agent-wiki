---
id: 0050
name: a builder that pauses before its first commit loses its worktree, so the resume fails
opened: 2026-12-10
---

On 2026-12-10 #259's first skill-writer stopped with a question before editing. Claude Code removed its unchanged worktree when it stopped, so when the lead resumed it with the owner's answer, its resume check found itself in the lead's checkout and stopped; a fresh builder did the work.

## Attempt 1 (2026-12-10, claude-setup)
- what: one line in claude-setup's `CLAUDE.md` `## Flow`: a builder that stopped before its first commit has no worktree left; answer it with a fresh builder of that area whose brief carries the answer. Doofess/claude-setup#276, skill-writer.
- why: the 2026-12-10 event above.
- predicted: the next builder that stops before its first commit is answered by a fresh spawn, with no failed resume check.
- accepted: by the owner, 2026-12-10 (retro, "the recommended on all these points").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-10 retro of the #259/#250 session; Doofess/claude-setup#276.
- landed: 2026-12-10, `Doofess/claude-setup@ca2c1a6` (PR #280, four review rounds; rounds 1 to 3 fixed two stale manifest entries, an unguarded branch delete and a resume that could reach the base reset); `install.ps1` ran from main the same day.
- observed: 2026-12-16, held. #348's first mod-dev builder stopped before any commit with a question (Q158); `git worktree list` before the resume showed its worktree gone and no branch left, so the lead posted the answer on #334 and #348 and briefed a fresh mod-dev builder against it, with no failed resume check (spec #334's run, [slice page](../claude-setup/2026-12-06-light-mode-and-mod-status-bar.md)).
- status: current
