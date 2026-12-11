# 2026-12-11 current directory: #400 session 8

Continues [session 7](2026-12-10-current-directory-implement-spec-7.md). Session 7 posted no handoff on #400, so session 8 rebuilt the state from git and the tickets (#400, issuecomment-7617849123).

## State at the start (2026-12-11)
- The integration tip was `Doofess/marshell@a479c532`, but origin still held `dab44b00`: session 7's late merges were never pushed. Session 8 pushed them.
- After session 7's page ends, session 7 merged #460 `38eff039`, #438 `4326d1d9`, #441 `5fee67e7`, #450 stage 1 `d46ef74a` and #467 `a479c532`.
- Branches waiting:
  - #478: `worktree-agent-a3d690749a474f7ad` at `ecd9a127`, with ruling point 6 (gate by session) built.
  - #437: `worktree-agent-a77250896136bfd09` at `7255afda`, before ruling 43.
  - #420: `worktree-agent-a01abda369bd07aa5` at `53b31e9e`, with its fix round still owed.
- The Scoop-shim PowerShell question raised on #450 is filed as #479.
- Every older worktree carries an untracked `pf-ctrlshifttab-state.png` at its root (seen 2026-12-11). Its source is unknown.

## Owner's rulings (2026-12-11, all recommended answers except the name)
1. The shell panel is now called the **Sidebar Shell**. The owner turned down "Marshell's Terminal" (#333, 2026-12-05), because ADR 0006 makes "terminal" mean the whole app. The lead turned down "Sidebar Tab", because *Tab* means an item in the list.
2. The rename is built inside #400 as #486 (docs), #487 (core), #488 (side pane) and #489 (shell). Code identifiers and comments keep "shell panel", as ADR 0002 keeps "session".
3. The rest of #333 becomes its own spec after #400.
4. Rust and TypeScript rounds alternate.

## Later rulings (2026-12-11, all as recommended)
- #478: four open questions from the review (no auto-open and no alias note for a background or second session; ruling 6 overrides #423; cmd `start /b` is a known limit). Fix round 4 ran with a fresh core-builder.
- #437: an unreadable folder is retried once and then refused with a third sentence. A WSL distro's Linux link (dotfiles `~/.claude`) is resolved by asking the distro (`wsl.exe -d <distro> -- readlink -f`) only from Resume, Restart and Open in system terminal, and background work never starts a distro. This split out #490 (the file guard's outcomes, side pane). Scout note `research-wsl-unc-symlinks` `10adcf28`: an LX symlink is tagged `0xa000001d`, and Windows can neither read nor follow it.
- #491: the Sidebar Shell gets zero interaction with the side pane until it is moved to the list. Nine decisions; its own spec after #400.
- `powershell_refuses_a_line_prefilled_from_history` fails 3 of 3 runs at `6d61279f`. It goes to #450 stage 2's first round.

## Lessons
- A session that ends without a handoff leaves its merges unpushed and its frontier only in git. Post the state on the spec issue after each merge, not only at the end.
- The owner asked for the rename on 2026-12-05, but #333 sat at needs-triage, so the request was lost. An owner's naming request is a glossary decision: record it as a ruling when it is made, not only as an issue.
