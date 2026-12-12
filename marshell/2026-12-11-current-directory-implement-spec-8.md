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

## Progress, 2026-12-12 (session 8, continued)

- Merged into `current-directory-400`:
  - #502 (`64c78193`)
  - #437 (`258a5249`), and its follow-up deadline round (`c481a105`)
  - #504 (`3daa0ef2`)
  - #507 (`7895c70e`)
  - #464 (`9e9119e7`)
  - #442 (`3bd1cb44`)
- Filed:
  - #503 and #504: hook-cwd readers that follow `.git` and references through links.
  - #505, widened: the file guard reads `..` and trailing dots and spaces as Windows does.
  - #506: references refusal copy.
  - #507: `run_wsl` leaves `wsl.exe` running.
  - #508: every route that types into a tab refuses recognised harnesses.
  - #509: Grok's and Cursor's `agent.exe` are named by install path.
- Lesson: #505's guard opened a new hole in each of three rounds: `..` after a link, a trailing space in a middle name, then the last name's trim seen by callers. Each came from re-implementing Windows' path rules by hand. The owner ruled (2026-12-12) to refuse names that end in a dot or a space, and `\\.\` paths, outright.
- Lesson: a lead brief that left out the owner's ticket comments (#464) cost a builder round. Briefs point at `gh issue view <n> --comments`.
- Owner rulings 2026-12-12, all as recommended:
  - #505: refuse ambiguous names; same-share WSL `..` allowed. Issuecomment-7638847108.
  - #450: bash minimum 5.1, both `bind -X` formats; refuse Resume after typed input. Issuecomment-7638847676.
  - #503: unusual local links are a known limit; WSL exception for `gitdir:`. Issuecomment-7638848055.
  - #464: an agent-run `send` doesn't copy. Issuecomment-7638848679.
  - #437: target `..` after a name is a known limit.

## Progress, 2026-12-12 (later)

- Merged:
  - #508 (`ead4707d`)
  - #509 (`d69e1200`): any `agent` that isn't placed refuses typing
  - #450 stage 2 (`421b2e8e`)
  - #464's CLI piece (`984639d3`)
  - #512 (`1a7ed22e`)
  - #513 (`dfee854b`)
- Filed:
  - #510 and #511 (from #508's review)
  - #512
  - #513
  - #514, the file-guard spec (after #400)
  - #515, WSL Resume (after #400)
  - #516
- #505 stopped after round 3, as the owner had ruled: three Criticals, all from one cause. The guard checks text, and its callers open another spelling. Lesson: a guard that answers yes or no about a string can't protect callers that open their own spellings. Return the checked thing itself.
- Owner's rulings, 2026-12-12, all as recommended:
  - 10: a checked-path type, its own spec (#514).
  - 11: #400 ships without #505, and the release notes list the guard's known holes.
  - 12: SIM 0058.
  - 13: WSL Resume stays refused (#515).
  - 14: keys a harness read itself don't count (#516).

## Handoff to session 9 (2026-12-12)

See #400 issuecomment (handoff 8→9). #503 `a1104bae` and #410 `d99cfc62` were built; their reviews were stopped. Questions 15–17 are still open. The owner asked to switch sessions about 30 min before the lead did, because the lead kept waiting for agents to finish. Lesson: when the owner asks for a new session, hand off at once. Running agents are restarted from their branches.
