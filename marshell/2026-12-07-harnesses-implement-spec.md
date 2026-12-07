# 2026-12-07 Harnesses: the implement-spec run of #353

The second and third lead sessions of `/mattpocock-skills:implement-spec 353` in Doofess/marshell, on the integration branch `harnesses-353`. Follows [2026-12-06 grilling: supported and recognised harnesses](2026-12-06-harness-grilling.md). Sources: spec [#353](https://github.com/Doofess/marshell/issues/353), its tickets and their comments, and draft PR #367.

## Tickets merged into `harnesses-353` on 2026-12-07
- **#376 (Core):** a launched harness's exit, reported by a Marshell-private end mark (`ESC]633;P;MarshellEnd=<secret>`) that the launch line writes once the harness returns. Merged at `2cd4bb14`. marshell-reviewer took three rounds:
  - Round 1 found raw ESC/BEL in cmd's argv, a process listing could fake the mark, and cmd's "Terminate batch job?" Y lost the mark.
  - The fix runs the harness in a cmd of its own and draws the mark as a second cmd's prompt.
  - Round 2 found the line depended on `%ComSpec%`, which broke a COMSPEC with a space. The fix starts `%SystemRoot%\System32\cmd.exe`.
- **#357 (Shell):** the stopped notice uses #376's `Registry::harness_running`, and a second stop in a 3-second batch is kept. Merged at `52a30b1b`.
- **#381 (Docs):** `dsh` dropped and the official-install rule recorded (ADR 0005). Merged at `f31fcc38`.
- **#359 (Adapters):** the Copilot CLI adapter deleted (147 files, −11,436 lines). Copilot CLI is found past VS Code's shim and started by the path found. Merged at `31e2190e`.
- **#360 (Adapters):** the Qwen Code adapter deleted (158 files). A standalone Qwen Code in `%LOCALAPPDATA%\qwen-code\bin` is still found. Merged at `781174cd`.
- PR #380 (palette ⌘ icon) merged to `main` at `f3d2026f`, after two pre-merge rounds; round 1 corrected the cited Lucide commit.

## The owner's rulings, 2026-12-07
- **`dsh` dropped** (#351 closed `wontfix`). The rule (ADR 0005, `GLOSSARY.md`): Marshell recognises a harness only if its vendor offers an official install of a CLI that starts a terminal UI. A third-party TUI, or one you set up yourself, doesn't count. This supersedes the 2026-12-06 decision that `dsh` joins as a fourth supported harness.
- **The Claude Code DeepSeek preset stays**, with its mark and colour. How to integrate it properly is open with the owner.
- **All nine recognised harnesses pass the rule.** Aider counts (a terminal chat). Scout note: `docs/research/2026-12-07-recognised-official-install.md`. The note reports Cursor merged into Grok Build since 2026-11-30, a claim to check in #383.
- **Command Prompt is dropped as a shell**, as its own slice after #353: [#384](https://github.com/Doofess/marshell/issues/384). Its six rulings are in the issue. Until then, two cmd limits are known limits in #353: a harness path with a space, and `%ERRORLEVEL%` reading 0 after a launched harness.
- **SCOPE.md exception** (`0be71b39`): a test may name a launcher script after a harness's command word (`aider.cmd`) in a temp folder on its own PATH.
- **The left-click fix** (Marshell stops a plain left press) joins #370's right-click fix.
- **Recognised harnesses keep the generic "Ask … to review" menu.**
- Other known limits are listed in #353's comment of 2026-12-07.

## Lessons
- **A crate-only test run missed a cross-crate break.** #376's builders and its reviewer ran `cargo test -p marshell-core`. The change broke `crates/cli/tests/cli.rs` `new_starts_a_recognised_harness…`, which #359's builder found and fixed. From then on, briefs asked for `cargo test --workspace`.
- **Big deletions outrun a builder's turn budget.** #360's first builder stopped at 250 turns. Resuming it once, only to commit a WIP and write a handoff, then briefing a fresh builder from that handoff, worked. The handoff also exposed two decisions the lead overruled: History naming Qwen as "Claude Code", and dropping a standalone Qwen install.
- **A cmd launch line gets an extra process in the chain.** The reviewer checked the takeover rule, the ports watcher and the hook bridge's ancestor limits; none broke.
- **Two lead sessions overlapped** at the handoff. The new lead asked the old one over SendMessage which agents still ran, and the old one forwarded their reports word for word, then went idle. That worked.

## Issues filed 2026-12-07
- #381 (dsh docs), #382 (the Store PowerShell host tests fail on the owner's PC, `main` too), #383 (Cursor and Grok detection), #384 (drop cmd), #385 (History export labels every version "Claude Code").

## State at the end of this page (2026-12-07)
- `harnesses-353` at `781174cd`. Building: #361 (adapters-builder) and #364 (shell-builder), both TypeScript.
- Still to come: #368 (Setup), #362 (Config, Rust and TypeScript, alone), #383 (Rust), then the live check, `/mattpocock-skills:code-review` and PR #367.
- *Superseded the same day by "Shipped" below.*

## Shipped, 2026-12-07
- **Merged:** PR #367 reached `main` as merge `9cb10a36` (`Doofess/marshell`). It closed #353 and its 16 tickets, and the lead closed slice #350.
- **Live check passed:** `docs/research/2026-12-07-harnesses-live-check.md`. One fail, the launcher's cmd first-prompt note for a recognised harness, was fixed in `1daa50b8`.
- **End review fixes** (two axes, `/mattpocock-skills:code-review`):
  - `marshell --help` and the Marshell skill say "harness";
  - the `aider.cmd` test stops its stand-in by PID through a drop guard that matches the full path;
  - the config guard no longer admits `.qwen` or `.copilot`, and no longer opens `QWEN_HOME` or `COPILOT_HOME`. The dev fence still refuses the real folders;
  - the live-check script's guard reasons were corrected.
- **Code smells:** filed as #386.
- **Pre-merge review:** three rounds. GitHub refuses a PR diff of more than 300 files, so the review ran on the local branch at the PR's head. Fixes:
  - no "needs you" attention for a recognised harness (the owner's ruling), including attention set before one comes to the front;
  - a launch refused for a rejected program now names the file it found ("…isn't Copilot CLI").
- **Findings left as decided:** every round re-raised the same five. Three are the spec's no-leftover-cleanup decision, and two are known limits (#374/#375 and cmd).
- **The owner's rulings of 2026-12-07:**
  - `SCOPE.md` line 37 says "harnesses";
  - the test exception widened to empty placeholder files that are never run;
  - "Restart" on an ended recognised row (#387);
  - the live check writes no-self-update settings (#388);
  - merge before the hand checks, which wait in #389 with the deferred WSL launch.

## Lessons from the end
- **A reviewer's "not fixed" note is worth sending back in the same round.** The bell fix's builder named a leftover-attention gap. Closing it before the review saved a round.
- **The pre-merge review re-raises decided findings every round.** The verdict file cites the spec line or the owner's ruling each time; that is what lets round 3 record.
