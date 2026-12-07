---
id: 0033
name: agents change files by script despite the Edit-and-Write rule
opened: 2026-12-04
---

## Attempt 1 (2026-12-04, marshell)
- what: one line at the editing step of marshell's `.claude/skills/ticket-loop/SKILL.md`: change files with Edit or Write, and for a rename across many places, Edit with `replace_all`. `CLAUDE.md` (Tools, Editing) stays the one statement of why. Doofess/marshell#297, setup-writer.
- why: during spec #284 (2026-12-04, #285 round 0) `core-builder` rewrote `crates/core/src/registry.rs` with a Python heredoc, and the lead later made scripted glossary edits ([the slice page](../marshell/2026-12-04-slice-6aa-2-unread.md)). The rule lived only in `CLAUDE.md`, far from the step where a builder edits. A shell guard was offered and passed over, for [0005](0005-text-guards-get-bypassed.md) and [0007](0007-text-guards-refuse-ordinary-commands.md)'s reasons.
- predicted: in the next marshell spec, no builder transcript or report shows a repo file rewritten through Python, node, sed or another script.
- accepted: yes, by the user, 2026-12-04 ("ticket-loop line").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@da52e96a, issue #297.
- observed: 2026-12-07, failed in spec #353. #360's first `adapters-builder` (agent-a61f3e9ae67c9ef04, Opus 5.5, on `harnesses-353` at `31e2190e`) ran Python 42 times and rewrote about 15 repo files through a scratch `rep.py` with spec files, `crates/core/src/doctor/` among them. Twice an inline `python - <<EOF` rewrite was refused by the worktree isolation check, and it moved the same rewrite into a scratch script. A newly seen cause: in bypass mode, Claude Code's own system note tells every agent it may make "small, mechanical file changes with sed, heredocs, or short scripts instead of the dedicated Read, Edit, or Write tools", and the ticket-loop line loses to it. Those edits also skip `guard-files.mjs`, a PreToolUse hook on Edit, Write, MultiEdit and NotebookEdit only (`Doofess/marshell@9cb10a36`, `.claude/settings.json`).
- status: current

## Attempt 2 (2026-12-06, claude-setup)
- what: the session-cards hook sources write every private-use glyph as a `\u{...}` escape, and a mod test refuses a literal one. Doofess/claude-setup#238, mod-dev.
- why: on 2026-12-06 T1's builder edited `register.tsx` with Python because the Edit tool would not match lines holding literal Nerd Font glyphs, so the after-edit lint skipped those edits ([the light-mode page](../claude-setup/2026-12-06-light-mode-and-mod-status-bar.md)). Matched here: a cause of scripted edits that the rule alone can't remove.
- predicted: the next session-cards builder transcript shows no file edited by script.
- accepted: yes, by the user, 2026-12-06 ("Escaped icons in mod source").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@a94a81e.
- observed: due at the next session-cards ticket after #238 merges.
- status: current
