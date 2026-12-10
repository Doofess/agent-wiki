---
id: 0046
name: the lead hands the owner a command in the wrong shell's syntax
opened: 2026-12-10
---

On 2026-12-08 (screenshot `Screenshot 2026-12-08 221546.png` in the owner's `OneDrive\Projects\Marshell\screenshots`, found by the OneDrive check of 2026-12-10, [session 7](../marshell/2026-12-10-current-directory-implement-spec-7.md)), a Marshell lead told the owner to run a PowerShell command with Claude Code's `!` prefix. On this PC `!` runs the command in Git Bash, as the Bash tool does, so the command failed. The lead's own shell tools include PowerShell, and the system prompt's advice ("suggest they type `! <command>`") doesn't name the shell.

The owner accepted opening this record on 2026-12-10. No change has been offered yet.

## Attempt 1 (2026-12-10)
- what: one line under `## The lead` in claude-setup's `global/CLAUDE.md` (installed as `~/.claude/CLAUDE.md`): on Windows, `!` runs Git Bash, so the lead gives POSIX syntax or wraps PowerShell as `pwsh -NoProfile -Command '...'`. Tracked in Doofess/claude-setup#259, to be built in a claude-setup session, whose pre-merge gate applies.
- why: the 2026-12-08 screenshot above.
- wording (2026-12-10): the issue's line broke the 4096-byte budget of `tests/test_global_rules.py`; the owner chose a 97-byte line, "On Windows, `!` runs Git Bash: hand the user POSIX syntax or `pwsh -NoProfile -Command '...'`", and the deletion of the redundant `pre-merge-review` line under `## Matt Pocock's skills` ([decisions comment](https://github.com/Doofess/claude-setup/issues/259#issuecomment-7589298528)).
- predicted: the next command a lead hands the user for `!` is POSIX, or wrapped in `pwsh`, and runs as written.
- accepted: by the user, 2026-12-10.
- landed: 2026-12-10, `Doofess/claude-setup@8dd9ede` (PR #260, one review round, no findings); `install.ps1` ran from main the same day.
- provenance: marshell #400 session 7, lead (Opus 5.5).
- observed: due at the first `!` command a lead suggests after claude-setup#259 merges and `install.ps1` runs.
- status: current.
