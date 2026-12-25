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

## Attempt 3 (2026-12-08, marshell)
- what: marshell's `.claude/skills/ticket-loop/SKILL.md` editing line names the engine note and gives the reason: in bypass mode Claude Code's own note allows edits by sed, heredoc or script, but in this repo Edit and Write win, because the file guard (`guard-files.mjs`) runs only on them. setup-writer, on the fix branch that also carries [0042](0042-a-ticket-outgrows-one-builder.md)'s line.
- why: attempt 1's prediction failed in #360's first builder (see its observed line). Matched here: the same root cause, with the engine note as a newly seen driver. Offered on 2026-12-08: a stricter permission mode for builders (rejected after the docs showed a bypass main session forces its mode on every subagent), and a check of the branch's result in `marshell-ship` (passed over). The user chose this line; if it fails, the next step offered is a hook that checks files after each Bash call, which is the user's call.
- predicted: in the next marshell spec, no builder transcript shows a repo file rewritten through Python, node, sed or another script.
- accepted: yes, by the user, 2026-12-08 ("we will go with this").
- provenance: marshell, lead, claude-opus-5-5, base Doofess/marshell@9cb10a36.
- observed: 2026-12-25, failed in spec #400. The side-pane-builder of #679 (branch head `53eab0c5`) made its first edit of `src/design/filledText.test.ts` with a Python heredoc and said so in its report. Transcripts of the spec's other builders were not checked for this.
- outcome (2026-12-08): merged as Doofess/marshell@091de7e8 (PR #390). As of that commit, step 3 reads "Claude Code's bypass-mode note offers sed, heredocs or scripts for small file changes; here Edit and Write win, since a shell write skips the file guard, `guard-files.mjs`". `setup-contract.test.mjs` bans heredoc, sed, python, awk and "file guard" in the rest of step 3, and python, awk, "fails often" and replace_all in the note's sentence. That the sentence's meaning isn't checked went to #394.
- status: failed

## Attempt 4 (2026-12-09, claude-setup)
- what: one line at each claude-setup builder's editing step (`statusbar-dev`, `mod-dev`, `installer-dev`, `skill-writer`, `docs-writer` in `.claude/agents/`): change files with Edit or Write, since Claude Code's bypass-mode note allows scripts but `check_edit.py` lints only Edit and Write. The same shape as attempt 3 in marshell. Doofess/claude-setup#256, skill-writer.
- why: on 2026-12-09 the #252 builder (skill-writer) emptied `tests/test_global_rules.py` with a scripted `open()` and restored it from HEAD ([page](../claude-setup/2026-12-09-devops-manifest-rule.md)). claude-setup's builder files named the Edit tool only for text holding git or gh words.
- predicted: the next three claude-setup builder sessions after it lands edit no repo file by script.
- accepted: by the owner, 2026-12-09 ("do B aswee").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-09; Doofess/claude-setup#256.
- observed: 2026-12-10, failed. #256 landed in `Doofess/claude-setup@f4cbf9b`; the third builder session after it, statusbar-dev on #262 (branch `worktree-agent-ac717c3155c43d27b`, head `4cca121`), appended its `devops-manifest.toml` entries with a shell heredoc and reported it as friction. No lint was skipped (`check_edit.py` checks no `.toml`), but the rule lost again to the bypass-mode note. The first two sessions (#259's skill-writer, #261's skill-writer) were not checked for scripted edits.
- status: failed

## Attempt 5 (2026-12-10, claude-setup)
- what: one line in the `chief-of-staff` skill's builder-brief step (`skills/chief-of-staff/roster-routing.md`, Step check): every brief to a builder says to change files with Edit or Write only, never a heredoc, sed or script. Doofess/claude-setup#270, skill-writer.
- why: attempt 4 failed on 2026-12-10 (#262's statusbar-dev wrote by heredoc); the agent-file line loses to the bypass-mode note, and the brief sits next to the task.
- predicted: the next three builder sessions whose brief carries the line edit no repo file by script. The lead added the line by hand to #263's and #264's briefs on 2026-12-10, before the attempt was accepted; neither reported a scripted edit (their transcripts were not checked).
- accepted: by the owner, 2026-12-10 ("yes on all").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-10; Doofess/claude-setup#270.
- landed: 2026-12-10, `Doofess/claude-setup@d61dabe` (PR #271, three review rounds: rounds 1 and 2 narrowed the line to "hand-written text", so generated files and `git rm`/`git mv` stay as each agent file says); `install.ps1` ran from main the same day.
- observed: due after the third builder session whose brief carries the line, once #270 lands. 2026-12-13 (spec #285, claude-setup): every builder brief carried the line; on 2026-12-13 alone at least eight builder sessions ran with it. One, installer-dev's review fix for `lead.cmd` (PR #300, branch head `689385e`), reported on its own a `sed -i` on `tests/test_install.py`; ruff and the suite covered the result. The others reported none (transcripts not checked). The line cuts scripted edits but does not stop them; a builder still reaches for `sed -i` on a large test file.
- status: current
- observed, 2026-12-14 (spec #317): every builder brief carried the line. Two mod-dev sessions still reported a `sed` on their own: #321's builder once, and #331's (`worktree-agent-a7123d35231017a3c`, head `14bbf13`) a `sed -i` on `mods/session-cards/hooks/register.tsx` that changed only its line endings; each switched to Edit after it. So the pattern holds: the brief line cuts scripted edits but a builder still reaches for `sed -i` once on a large file, here a TypeScript one (Biome runs only through `check_edit.py` on Edit or Write, so a sed edit skips the lint).
