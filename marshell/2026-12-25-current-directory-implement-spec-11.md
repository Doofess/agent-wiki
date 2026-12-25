# 2026-12-25 current directory: #400 session 11

Continues [session 10](2026-12-24-current-directory-implement-spec-10.md) from its handoff document. A plain main session in the integration worktree, so it writes the wiki in the clone.

## State at the start (2026-12-25, 09:46)
- Integration tip `Doofess/marshell@2f387dc8`, draft PR #419. Session 10's #559 builder had written nothing: its branch `worktree-agent-a8652d6a816d30403` stood at `253a650b` with a clean tree, and the process that held it had ended.
- **PR #419's CI was red, and the handoff didn't say so.** `git_bash_and_cmd_reach_a_new_prompt_for_each_enter_and_ctrl_c` (`crates/core/tests/shell_integration.rs`, from #554's `2a8c9d60`) failed on every CI head from #554's merge `6e5e6019` to `2f387dc8`, six of six, and passed on the dev PC. The runner had Git for Windows 2.56.1.windows.2, the PC 2.55.0.windows.3. In the runner's output Ctrl+C on a half-typed line drew `$ abc` again with no new prompt. The cause was not known at the time of writing. `ci.yml` runs `cargo test --workspace` without `--no-fail-fast`, so what comes after `shell_integration` had not run on those heads.
- Lesson: a test-runner's green run on the dev PC stood in for CI across six pushed heads; the lead looks at the PR's own checks after each push.

## Filed (2026-12-25), from the owner's "yes to all open"
- In #400: #563, #564 and #565 (Q25's three tickets; the design was added to advisory GHSA-7w75-q269-g4hj), #566 (Q27), #567 (Q28), #568 (Q31).
- Outside #400, `needs-triage`: #569 (Q30's root fix, its own spec after the alpha), #570 (Q24's follow-up).
- The lead's order for the Rust tickets, by the files they share: #547, #567, #553, #551, #564 (`server/outside.rs`), #552 after #553; the CI test's fix, #538, #542 (the shell scripts and the foreground read); #563, #565, #566 (`typing.rs`).

## The owner's asks (2026-12-25)
- He wants it validated that the font picker really changes the font. Added to the third live check's list as item 10, which compares what is drawn and not what is saved.
- The Doctor's removal is specced as `Doofess/marshell#571` (2026-12-25), from the rulings Q1 to Q9 and Q20. Two answers more that day: it is tested at the core's local API and at what the window renders, with no new seam; and the per-project reference-note counter (`reference-notes.json`), which only the Doctor read, is no longer written and is deleted at the first start beside the `doctor` folder. A correction to Q4: `doctor_on_start` is a flag in the code and was never in a settings file.
- The twelve Doctor issues were closed as not planned, #455 lost its Doctor half, and the hook-state gaps were filed as a follow-up (`needs-triage`).
- The owner approved #571's breakdown the same day: ten tickets, #573 to #582, the window's half first, then the core's, with the data's deletion (#580) and the end-to-end check (#582) last. Named exceptions to one area per ticket: #575 deletes the Doctor's live page with its mount, #576 edits the setup files and two review scripts, #577 and #578 change single lines in the hook and save code.
- **#581 merged** at `48c45ebd` (2026-12-25), docs only, on the lead's read.
- **CI's failure explained (2026-12-25), measured by an agent:** Git for Windows 2.56.1's MSYS2 runtime (3.6.12) carries Cygwin's `7e802b8715`, "Fix regression in console input". A Ctrl+C within about 10 ms of a typed key is half lost there: `^C` shows, no new prompt comes, and Enter then ran `bc` of a typed `abc` in 14 of 20 runs. #554's test sends both in one write. 6 of 6 failed on 2.56.1, 0 of 6 on 2.55.0. It happens without Marshell's script too. Marshell's typed Resume was not found to join the leftover: 67 of 70 replays ran exactly its line, 3 refused (a Python ConPTY probe, not the real `Session`). No upstream report was found in a quick search. The fix is the test's: it types as a person does.
- To aim a test at another Git, `ProgramW6432` must be set beside `ProgramFiles`: Windows rebuilds `ProgramFiles` from it in a child process.
- **#573 merged at `239b277d` and #574 at `5d17e501` (2026-12-25)**, both on the lead's read. #573 left two review scripts naming its old classes; that and a stale tray sentence went to #576 as comments.
- **#559 fix round 1 built at `5c1d9d1c` (2026-12-25)**, in marshell-reviewer's round 2. CI's Git Bash fix is #583, waiting for a Rust slot.
- **More builders at once (2026-12-25), on the owner's "speed this up with more parallel work".** The lead read it as lifting `CLAUDE.md`'s two-builder, one-language limit for this session, and kept what the limit was for: the cargo lock stays at one slot, core builders run without the LSP tool, and a watch reports low memory. Measured before the start: 31.7 GB of RAM, 9 GB free, with a game holding 7.3 GB. The repo's rule was not edited.
- #559's review round 2 found one Important (a failed request took a good plan off the bar); rulings 8 to 12 are on the ticket. #575, #547 and #563 started beside its fix round 2; #575's edge on #568 was lifted, to be merged after it.
- **Added to #400's alpha by the owner (2026-12-25):** #421 (Ctrl+V pastes in a terminal, so Wispr Flow's dictation arrives; decided on 2026-12-10 and never scheduled) and #584 (recent files that are gone leave the Files panel's list). For the alpha after it: #585 (choose the sound of each event from about ten Windows sounds).
- #568 started on #559's unmerged head, and #577, #583 and #421 beside the others: seven builders at the most. At 6.5 GB free and 80% CPU the lead stopped adding (2026-12-25).
