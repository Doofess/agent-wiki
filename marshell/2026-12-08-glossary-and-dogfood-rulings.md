# 2026-12-08 Retro fixes, the glossary's terms, and dogfood rulings

Continues [2026-12-07 harnesses: the implement-spec run of #353](2026-12-07-harnesses-implement-spec.md). Main ended at Doofess/marshell@07e4f521. Source: the lead session of 2026-12-07/08, cut by a power cut right after PR #398 merged; the next session finished its worktree cleanup.

## Merged
- **PR #390 (the #360 retro's setup fixes)** merged as `091de7e8` on 2026-12-08. The SIM side is in records 0033, 0042 and 0043; the uncovered cases from its review are on #394.
- **PR #398 (GLOSSARY.md terms, ADR 0006)** merged as `07e4f521` after four pre-merge rounds (round 1: seven fixes, round 2: six plus the lead's `AGENTS.md` Gotcha line, round 3: three by a fresh docs-writer, round 4: none, its six points moved to #397). Auto-merge is not allowed on the repo, so the lead merged on CI pass at the reviewed head.

## Owner's rulings (2026-12-08)
- **Words.** A terminal is the window that shows text and takes keystrokes (Windows Terminal, ConEmu, Cmder); a shell is the command-line program (sh, bash, zsh, fish, dash, ksh, cmd, Windows PowerShell, pwsh). Marshell is a terminal, and each item in its list is a tab; one with no harness is a shell tab. ADR 0006 records it.
- **Interim rule, set by the lead in round 1 of #398:** until #397 ships, on-screen copy and `docs/PLAN.md` keep "terminal" and "History"; the new words apply to docs and agent prose.
- **No Windows Terminal inside.** The owner asked that Marshell talk to the PTY directly. The lead checked: as of `07e4f521` it opens each shell through ConPTY via `portable_pty`, never through Windows Terminal.
- **#392 session history:** recording goes, with the Asciicast export, the palette's "Copy recording path" and the recordings part of Storage; PLAN.md's recording decisions are amended in the same slice.
- **#395 shell marks:** plain tabs lose per-program marks and group colours; "git" means Git Bash; a tab keeps the mark and colour of the shell used to start it, even when its profile runs another program directly. Session history stays with the three supported harnesses: one transcript reader per recognised harness is too big.
- **#396 DeepSeek:** the preset goes (launcher entry, key handling, mark, colour); only recognising DeepSeek's model names stays.
- **#397 terminal to tab:** command and shortcut ids stay; only what is shown changes. It also takes the "Session history" rename.

## Issues filed
#391 and #393 (dogfood bugs), #392, #394 to #397.

## Left open at the cut
- Research branches from 2026-12-06/07 still unmerged, each pushed with one note: recognised-info a, b and copilot-qwen (#352), wait-signals claude, codex and antigravity, harness-footer (#379), left-click-open, right-click-paste, mod-without-install; and `diag-374`, an unpushed ignored red repro for #374.
