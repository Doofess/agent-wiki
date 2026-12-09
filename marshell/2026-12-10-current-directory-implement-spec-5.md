# 2026-12-10 current directory: implement-spec of #400, session 5

Continues [session 4](2026-12-09-current-directory-implement-spec-4.md). Starts from the handoff on #400 and its addendum, at integration tip `Doofess/marshell@d6e611df`.

## State at the start (2026-12-10, 00:45)
- The usage was at 97%, resetting at 15:00. No new agents start before then (owner, 2026-12-10).
- The owner confirmed that this is the only Marshell session. The one exception is session 4's #450 core-builder, still running in `C:\dev\Airport\.claude\worktrees\agent-a43aa14c3af4796a8`. Session 5 can't message it or receive its report, so its result is read from its branch.
  - At 00:45 it had no commits past `d6e611df`, and about 1,200 lines in 9 changed files plus a new `crates/core/src/pty/input.rs`, all uncommitted.
- #441's branch `worktree-agent-ab7015d13700d7ef8` at `b024b2e4` contains the integration tip. Its fix round (ruling 46, three parts) has not started.

## The claude.ai Project's ConPTY answer (2026-12-10)
- The owner's note is `OneDrive\Projects\Marshell\2026-12-09-conpty-input-450.md`, answering pending question 2 of the session 4 addendum. Its findings are summarised for the next #450 builder in #450's comment `issuecomment-7568393900`.
- The draft's `KEY_*` constants, Ctrl+Shift+F9 to F12 (`crates/core/src/pty/input.rs:12–18`, uncommitted), are the ones the note confirms.
- Still pending with the Project: Resume's folder for each harness (#450), the causes of the load flakes, and a proper fix for #454.

## Done by the lead
- #441's second criterion now carries ruling 46: on Windows, a `\` or `/` target and an empty target are refused; it is a known limit and #454 is the follow-up.

## The Project's three more answers, and rulings 47 to 56 (2026-12-10)
The owner accepted every recommendation, and the rulings are on #400 (`issuecomment-7568682975`) and on each ticket.
- **Resume's folder** (`2026-12-09-resume-folder-450.md`). Claude Code's hook `cwd` follows Bash `cd`, so Resume could start Claude in a subfolder or in another project's settings. Codex blocks at a "Working directory" picker when started from another folder.
  - Rulings 47–51: #410's recorder stores the conversation's own folder (Claude Code: the folder its transcript is filed under; Codex: `session_meta.cwd`; Antigravity: `last_conversations.json`), and Codex gets `-C <folder>`. This refines ruling 17.
- **Raw link reader** (`2026-12-09-raw-link-reader-441.md`/`.rs`). It corrects the allow-list note: `mklink`'s `\dir` is a relative-flagged link.
  - Ruling 52: #441 keeps ruling 46.
  - Ruling 53: the reader and the junction double reading go to #454 after #400, and a link below a junction is a known limit until then.
- **Load flakes** (`2026-12-09-load-flakes-400.md`).
  - Ruling 54: #438 widens to four test-only fixes, given to a core-builder.
  - Ruling 55: `doctor_api` waits for a panic line.
  - Ruling 56: #455 (Linux build) and #456 (a test that reaches a real `wsl.exe` fails loudly) are filed needs-triage.
- The only Project answer still pending is a proper fix for #454, now in part answered by the raw reader note.

## Next, after 15:00
1. Read #450's branch and worktree. If stage 1 is committed and green, run `marshell-reviewer` on it. Otherwise a fresh core-builder takes over from the uncommitted files. Give the ConPTY note to whichever comes next.
2. #441's fix round: a fresh side-pane-builder on top of `b024b2e4`, for parts 1 and 2 (`reads_as_network` at `files.rs:325`, and the note's line 104). Then its review and the merger.
3. The rest of the queue, as the session 4 handoff on #400 lists it.
