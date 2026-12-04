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
- observed: due at the next marshell spec.
- status: current
