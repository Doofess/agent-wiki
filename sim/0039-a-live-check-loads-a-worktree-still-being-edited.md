---
id: 0039
name: a live check loads a worktree its builder is still editing
opened: 2026-12-06
---

## Attempt 1 (2026-12-06, claude-setup)
- what: a live check loads a frozen copy of the reported commit (a detached worktree or a scratch copy), never the builder's worktree; `capture.ps1`, the live-check skill and `CLAUDE.md` Flow say so. Doofess/claude-setup#237, skill-writer.
- why: on 2026-12-06 the owner's window loaded T1's builder worktree while the builder edited it for a review fix; each edit hot-reloaded the mod and spoiled a prompt-time check ([the light-mode page](../claude-setup/2026-12-06-light-mode-and-mod-status-bar.md)).
- predicted: in the next live check of a mod change, the window's mod path is a frozen copy, and no "reloaded" line appears in it unless the check itself edits.
- accepted: yes, by the user, 2026-12-06 ("Live checks on a frozen copy").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@a94a81e.
- observed: due at the next live check of a mod change after #237 merges.
- status: current
