# 2026-12-24 current directory: #400 session 10

Continues [session 9](2026-12-12-current-directory-implement-spec-9.md), from the handoff on #400 ("Handoff, session 9 → 10", 2026-12-13, with three addenda). No session ran between 2026-12-13 and 2026-12-24: on 2026-12-24 the integration branch `current-directory-400` still stood at `Doofess/marshell@d74b0391`, 457 commits ahead of `main` and none behind, draft PR #419 green.

On 2026-12-24 the owner asked to finish every open task of #400 and merge to `main`, so he can update Marshell and test the changes by hand. The session is a plain main session in the integration worktree (not started by a lead launcher), so it writes the wiki in the clone.

## State at the start (2026-12-24)
- Ten tickets left of #400: #443 and #526 (Rust, built, in review), #413 (TypeScript, built, owed rulings 51 and 52), and #525, #501, #425, #527, #415, #416 not built.
- #505 stays open for #514 (ruling 11). #426's items 1 and 2 are on hold for #463 (the owner's ruling of 2026-12-10), so #426 stays open and leaves PR #419's `Closes` lines.
- SIM 0059's setup change (`fix-setup-reaches-specs` at `9c3a7e92`, ruling 49 owed) is not part of #400 and ships as its own PR.

## Merged (2026-12-24)
- #443 `8cc168db`, #526 `56df46ae`, both pushed.
- #525 `49e3bbca`, #501 `47a469c5`, #413 `b4bd012a` (a fresh builder took the old branch over, built rulings 51 and 52, and moved repo scripts and Recent onto the core's `current_project`), #527 `e349b261` (built by the adapters builder: `src/features/history` is that area's, whatever the title says), #425 `d7218bf1`.

- #415 `4f972ad5` and #416 `cb2c7246`. With them every ticket open at the session's start is merged; #530, #531, #532 and #533, filed this session, were left.

- #531 `133ff81a`, #530 `8fcbde99` (marshell-reviewer round 1 pass at `93d583ab`, 3 Minors) and #533 `5a577490` (round 1 pass at `8ab9e257`, then `3c5bb949`, two comments only).

- #534 in three merges: `db834433` (round 1 pass at `d71f1e20`), `c82f1158` (fix rounds 1 and 2, rounds 2 and 3 pass at `c4998176` and `136316f9`) and `319a1fc3` (fix round 3, round 4 pass at `f94c933f` with no finding; the reviewer called the path done).

- #532 `aae1ffde`. With it every ticket that needed no answer from the owner was merged.
- CI's checks on `aae1ffde`, by the test-runner: fmt, clippy, `pnpm check:generated`, `pnpm test` (9248 passed), `pnpm test:claude` (3126 passed), `pnpm build`, `pnpm tauri build --no-bundle` and both S6 throughput tests passed. `cargo test --workspace` failed on one of #516's two Esc tests in `launched_harness`, in the full run and once alone; alone it then passed five of five and its binary three of three at 3 to 7% load; a `--no-fail-fast` run failed on the other Esc test and nothing else (80 of 81 result lines ok). Filed as #535, in #400.
- The lead brought #400's live check forward instead of waiting for the Doctor's removal, which was blocked on the owner's answers. A Sonnet agent compiled the tickets' "needs a live check" lines into one list: 22 items for an agent, 39 for the owner (28 need a signed-in harness, 8 an `ssh` host, 3 a UAC prompt). Q16, unanswered: whether the check may use `live-check.ps1 -AgyAuth` against `SCOPE.md`'s rule on credential files.

## Filed and asked (2026-12-24)
- #534 (Rust, adapters), in #400, from #530's review: Command Prompt's copied line breaks on `"` in a reported directory (`crates/core/src/outside.rs:37`, already so on `main`; the reviewer's probe printed `INJECTED`), a bare `wsl.exe` profile trusts any share's distro, and a directory like `-` isn't refused in a WSL tab's line.
- #533's review found its Restart check inert for a real Restart from Resume: an administrator plan's mode is always Manual, so the request is the mode bar's shape. Ruling 45 on #410 lets the core tell the two apart by `shown` alone, so the lead kept the behaviour and had the comments corrected.
- Q13 for #400, unanswered at the time of writing: Resume from a menu on a stopped tab with no bar on screen fetches a plan and sends it as `shown` (`sessionActions.ts:499` at `4f972ad5`), so an administrator tab can start on a plan nobody saw. The lead recommended showing the bar first for administrator tabs only.
- 2026-12-24, the lead's mistake: `Doofess/marshell` is public and its `SECURITY.md` asks for private reports, and the lead filed #534 and a comment on #530 with the Command Prompt quoting hole's details before checking either. Told to the owner the same day. Lesson: before filing a review's security finding, check the repo's visibility and `SECURITY.md`.
- Held back from the tracker for that reason, from #534's review round 1 (pass at `d71f1e20`, 3 Minors): Command Prompt searches the current directory before PATH, so a `claude.cmd` planted in a tab's directory runs instead of the harness for Copy resume command and Open in system terminal (the reviewer's probe printed `PLANTED`; already so on `main`). Whether Marshell's own launch in a Command Prompt tab does the same was not checked. With the owner: how to report and fix it.
- 2026-12-24, the lead's wording cost #534 two of its three fix rounds: "a directory that isn't absolute is refused in every shell's line", added to the ticket after round 1, also took Copy from a tab's launch directory, which is the profile's hand-typed Folder and no report. Rounds 2 and 3 gave it back, shell by shell. Lesson: a refusal aimed at untrusted text names its source (reported, not launch) in the ticket.
- For the leftovers issue: Settings never checks a profile's Folder on save (`store::validate` at `319a1fc3`), so `~`, `..`, `C:proj` or a missing folder is stored as typed; the cases are in #534's last comment.
- Q14 (the planted-file finding fixed in this alpha, tracked in a private advisory) and Q15 (a bare `wsl.exe` profile keeps Copy for the default distro), both unanswered at the time of writing.
- Q11, unanswered: "bookmark this point" is refused in an own agent's tab whose program is Claude Code (`recorder.rs:745`).
- #533 (Rust, core), in #400: ruling 37's Rust half. #415's builder found `shown` still optional at `elevated_resume` and `elevated_restart`.
- The owner, 2026-12-24: the Doctor's removal ships with #400, in the same alpha. The lead grilled with `mattpocock-skills:grilling`: Q1 to Q9 (everything Doctor-only goes; no footer notice, since a row already shows "Status Limited · Set Up"; routes and the `doctor` event deleted outright; the `doctor` folder, whose `usage.json` lists project folders, deleted on first start; PLAN.md, glossary and one BRIEF.md amendment line; twelve Doctor issues closed; its own spec issue built on #400's branch; past fixes not undoable from Marshell; the hook-state gaps to a follow-up issue), each with the lead's recommendation, unanswered at the time of writing.
- Q10 for #400, unanswered at the time of writing: with Allow Marshell to Input on, a live tab whose launched harness exited in zsh, fish, a WSL tab or Command Prompt has a Resume bar that always refuses (`typing.rs:830-834`), and ruling 51 hides Mode, so only turning the toggle off gets a Restart. The lead recommended a Restart plan there, as ruling 42 gives an administrator tab.
- From #416's builder: ADR 0007's amendment had already dropped the Sidebar Shell's `cd` following, so the toggle has one feature (the typed Resume), not the two that #400's body names.
- #531 (Rust) and #532 (TypeScript), in #400, the lead's call from #527's report: History's search hits and bookmarks don't carry the own agent, against the owner's ruling of 2026-12-11 on #440.
- The owner, 2026-12-24: his hand check comes after the release, so whatever an agent can't prove (the `ssh` row, the tray, native menus, notifications, the window frame) goes on a hand-check list with the release.
- The owner, 2026-12-24: he wants the Doctor removed entirely. An Explore map (156 code files: 68 Rust, 80 TypeScript; the instruction library, live hook status, file saves, the toast and the `doctor` event frame call into Doctor code) was relayed, and he was cued to type `/mattpocock-skills:grill-with-docs`. Its build waits for #400's merge.
- Open questions put to the owner, behaviour kept as built: an own agent's conversation continued with the plain harness; an own agent off PATH; History's Agent filter grouping by harness; the collapsed rail's accent bar (#425 names only the rows).

## Lessons
- **"Push: no review round yet" reads two ways.** #443's merger took it as leave to push and #526's as "don't push". `merger.md` pushes "only when the brief says so", so a brief says "Push: yes" beside the phrase.

## Reviews and checks (2026-12-24)
- **#526's 18 failures at `47d30901` were load.** With nothing else on the cargo lock, `shell_integration` and `launched_harness` passed on the base `d74b0391`; on `47d30901` one test (`bash_refuses_after_a_key_left_half_typed_until_ctrl_c`) failed once and passed on a rerun. Filed on #518.
- **#443 passed review round 3** at `49f4140c`: no Critical or Important finding, four Minors (panic paths nothing reaches in practice) recorded on #443 for the PR's Known limits.
- **#526 review round 2** at `47d30901`: one Important (a Codex own agent in a WSL profile gets no `--no-daemon` and can't start as administrator, `sessions.rs:363-373`), four Minors, and two questions for the owner (a conversation continued with the plain harness stays listed as the own agent; an own agent off PATH blocks Resume, Fork, Copy and Open). Findings on #526; a fresh adapters-builder took the fix.
- **#526 passed review round 3** at `2882ae48` (branch `worktree-agent-a23c711f054a5da5b`, a fresh builder that merged the old branch in). Its full core run failed only in `shell_integration` (8, load), which passed alone.
- **#530 filed in #400** (the lead's call, from #526's review): a WSL conversation's Copy resume command and Open in system terminal use the default profile, and a WSL tab's copied line starts with a Windows `cd`. Both were on `main` before #400 and miss story 40. Rust, adapters; queued after the TypeScript rounds.
- The lead's call on #527: it also shows the core's fallback sentence, which `src/lib/api/history.ts` drops (comment on #527).
