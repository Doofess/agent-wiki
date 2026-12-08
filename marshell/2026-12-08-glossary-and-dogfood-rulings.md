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

## After the power cut (same day, next session)
- **#391 diagnosed.** A core builder's red repro, `crates/core/tests/crash_resume.rs` on `diag-391` (`64484f7d`, pushed), showed on `07e4f521` that Resume reads only the tab's launch agent and start folder, never the tab's latest conversation in session history. Launch kind: a plain pwsh tab that ran Claude Code (owner confirmed). The crash itself played no part. On the way, #399 was filed (store writes not flushed before the rename).
- **Grilling of #391 + #393 (owner's decisions, 2026-12-08)**, recorded on #391, #393, #239 and #397:
  - Resume reruns the harness with session history's command, in the tab's own shell, as the launch command (nothing typed);
  - Launch directory and Current directory are the words, and "directory" replaces "folder" app-wide (#397);
  - the side pane follows every `cd`, with the harness's reported directory winning while it runs;
  - the row's harness and name follow what runs, both ways, so #374 and #375's naming join;
  - paths are shown exactly, never translated; WSL distro files open through an exact `\wsl.localhost` match;
  - SSH tabs get a second row line, `SSH : user@host → path`;
  - "Allow Marshell to Input" (off) unlocks only the shell panel `cd` and Resume into a live shell, from the window only. The CLI pressing Enter was pushed back;
  - rerunning a shell's command was dropped (#401 closed, not planned);
  - Projects gets a simplified overhaul on #239 (grouping only; Repository when connected to GitHub, else Project).
- **Spec #400** with tickets #402 to #416 (sub-issues, native blocked-by edges). Research on pushed branches `research-shell-current-folder` (`73474773`), `research-marshell-input-toggle` (`302c86d8`) and `research-ssh-tabs` (`446400a2`).
- **PR #417** (an input-route hardening, owner-approved; the repo is public, so the issue stays neutral) merged as `85c3a77d`. `marshell-reviewer` passed it; round 1 of the pre-merge review fixed nothing, and its leftovers are #418.
- The integration worktree `.claude/worktrees/current-directory-400` (branch `current-directory-400`, from `85c3a77d`, no upstream) is ready for a new session to run implement-spec.
