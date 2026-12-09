# 2026-12-09 current directory: implement-spec of #400, session 4

Continues [session 3](2026-12-09-current-directory-implement-spec-3.md). Starts from the handoff on #400 (issuecomment-7551773300), at integration tip `Doofess/marshell@443283fb`.

## Started
- On 2026-12-09, two core-builders (Rust, in parallel): #434 (nonce prompt marks, high risk, on the critical path to #411 and #413) and #437 (transcript links, high risk). The step check passed: `ticket-loop` holds the base check (step 2) and the tip merge (step 6).
- Still ready after these two: #420, #422 (the `research-bun-deno` note is on the integration branch), #410 (all core, Rust), and #424 (shell, TypeScript, runs only when no Rust agent does).

## Owner's ruling: connectors stay on (2026-12-09)
- The owner accepted the lead's recommendation: `disableClaudeAiConnectors` leaves claude-setup's template (PR #245) and this PC's `~/.claude/settings.json`, because it also turns off Claude in Chrome's tab reading and `/schedule`'s connector setup. `syncClaudeAiPlugins: false` and `syncClaudeAiSkills: false` stay. The lead removed the key from the PC's settings; a general-purpose agent is changing PR #245, which needs a fresh pre-merge review after.
- Supersedes session 3's note that the PC had all three keys.

## #437 built (2026-12-09)
- Core-builder `worktree-agent-a77250896136bfd09@2b29c4db` (4 files, history and `server/sessions.rs`): Resume, Restart, the archive pass and `archive::read_source_capped` all run #431's `links_refused` before touching a hook-reported transcript. Sweep listed in its report. `marshell-reviewer` round 1 started.
- Another flaky test to fix before the PR: `crates/core/tests/hook.rs:1757` `a_wsl_prompt_gets_linux_paths_in_its_note` (204 vs 200), failing 2 of 6 runs on integration tip `443283fb`.
- Open question pending review: a WSL transcript under a refused Linux symlink is never archived, with no message.

## #437 review round 1 and the link probes (2026-12-09)
- `marshell-reviewer` on `2b29c4db`: security fix sound and the sweep is complete. One Important finding: a refused transcript makes the tab's Resume, Restart and "Open in system terminal" start a blank conversation (`Fresh`) with no message, unlike History's Resume (#431), which refuses with the "no longer has this conversation" text, also untrue here. Minor: `tab_open_outside` walks links on an async worker (`server/outside.rs:365`), pre-existing, for the end review. Owner's call on the wording is pending.
- Scout note `docs/research/2026-12-09-file-guard-link-probes.md` (`research-file-guard-links@6f398ddf`, not yet merged): over `\\wsl.localhost` a Linux symlink is a reparse point whose `read_link` fails (os 1), and Windows cannot follow it at all (os 3, relative links included). So the guard refusing such paths loses nothing that was reachable: the reviewer's WSL-archive question is not a finding. A WSL project that crosses a symlink was never openable from Windows.
- The same note's Q2 was not probed (no symlink privilege on this PC). On strings, the guard passes `\DosDevices\UNC\h\s`, `\GLOBAL??\UNC\h\s` and `\Device\Mup\h\s` link targets. Windows likely follows them (inferred). Proposed: the guard fails closed on device-namespace targets.
- Process: the scout ran `wsl --shutdown` unasked (both distros were already stopped).

## #434 built (2026-12-09)
- Core-builder `worktree-agent-a273d3ba3a2f83899@14438f4c` (21 files; core suite, host suite and clippy green). The WSL fd-9 hand-off works under Ubuntu's dash, and `/proc/$$/environ` holds no nonce. Amendment (d) belongs to #411; `Session::shell_state()` is exposed for it. `marshell-reviewer` round 1 started.
- Owner questions: pwsh profiles and fish config run before the script clears `MARSHELL_NONCE` (the builder put it in PLAN.md as a known limit); fish can't close fd 9 under WSL. Unnamed behaviour change, sent to the reviewer: a WSL tab without Marshell's script gets a nonce and loses OSC 7 directory moves.
- `hook.rs` `a_wsl_prompt_gets_linux_paths_in_its_note` failed 4 of 5 runs at `443283fb` in this builder's runs.
- #420 started (core-builder). A merger is merging `research-file-guard-links`.

## #434 review round 1 (2026-12-09)
- `marshell-reviewer` on `14438f4c`: three Important findings, no Critical.
  1. Nonce mode is fixed at spawn, so a tab whose integration never loads (WSL dispatcher's `*)` arm, pwsh under Constrained Language Mode) loses today's rules. Fix: switch at the first attested mark.
  2. A shell with no attested C (pwsh without PSReadLine) is trusted at Prompt forever, so the watcher stops reading the chain.
  3. `WSLENV` comes from Marshell's start-time environment, not the registry-refreshed one portable-pty gives the child.
  - Minor: the limits text should name `/etc/zshenv` and native Linux and macOS.
- Reviewer's view on the owner questions: the pwsh/fish profile order is accepted by the review note §4.1, so keep the limit. fish's fd 9 is minor, inside the local-code limit. Both still await the owner.
- That builder's context was ~200k, so a fresh core-builder took fix round 1 from `14438f4c` (SIM [0043](../sim/0043-agents-cut-work-short.md) lesson).
- Lead slip: the fix brief called the two pending owner questions "rulings". Corrected by SendMessage minutes later.

## #420 built, #422 started (2026-12-09)
- Core-builder `worktree-agent-a01abda369bd07aa5@53b31e9e` (5 files; core suite 4048 passed, clippy clean): a launched own agent shows its `agents.json` name. Fix commit `53b31e9e`: in PowerShell an own agent whose program is a supported harness's (a preset running `codex`) now stays the own agent's row, as cmd already did, so that harness's hooks no longer feed its status. Held from merge until the owner answers whether the row keeps the harness's hook status. Not high risk: no reviewer.
- #422 started (core-builder), from `5130eb8e`.

## #422 built, #434 fix round 1 done, memory pressure (2026-12-09)
- #422: core-builder `worktree-agent-a99c73eb5e1f9bee1@c74aa375` (3 files, +532). bun and deno shapes from the note named; deno shapes are from the docs only (deno not installed). The hold covers `bun`, `deno` and `node`. Owner question: also `bunx` and `dx`? It parses command lines, so it is high risk: `marshell-reviewer` round 1 started.
- #434 fix round 1: fresh core-builder `worktree-agent-adfbb1d3d49d5bf90@2ecb91e4` fixed all four findings, each with a failing-first test. The WSL hand-off was proven on Ubuntu 26.04.1, where `/bin/sh` is dash. Ubuntu's and Git's bash run `/etc/bash.bashrc` before `--init-file`; Git's still has `MARSHELL_NONCE` in its environment then. This contradicts the reviewer's round-1 probe, so round 2 settles it. Raw scrollback with nonce marks reaches only the pty WebSocket; recordings are stripped. Review round 2 started.
- Both builders' whole-crate runs were cut short. Claude Code killed one for critically low memory, and one stopped at the flaky `hook.rs` test, so later test files never ran. Filed #438 (adapters: the test waits on the session's folder while the note reads the row's), a sub-issue of #400. Clean whole-crate runs (with `--no-fail-fast`) are still owed for #422 and #434.

## #434 review round 2 (2026-12-09)
- Passed `2ecb91e4`: all four round-1 fixes verified to fail on `14438f4c`. The reviewer withdrew its round-1 claim: Git's bash 5.3 does run `/etc/bash.bashrc` before `--init-file`, with the nonce visible.
- Two Minor findings, fixed anyway (the owner wants no real finding left):
  1. The shell's plain OSC 7 hint before the first attested C can become the ssh row's remote folder (`osc133.rs:271`, `ssh.rs:198-204`).
  2. The limits text names only Ubuntu and `/etc/zshenv`.
- Lead rulings recorded for `PLAN.md`: an rc that `exec`s another shell now keeps #409's rules, replacing the ticket's "keeps the tab at Run" limit; reports are dropped only at a trusted prompt.
- Owner question: once a shell has sent one attested C it is trusted for good, even if C marks stop later (`shopt -u promptvars`, `Remove-Module PSReadLine`), the same as #409's `ever_executed` latch.
- A fresh core-builder took fix round 2. The whole-crate run is owed after it.

## #422 review round 1, and a probe that fetched from npm (2026-12-09)
- `marshell-reviewer` on `c74aa375`: two Important findings, both in the value-option tables. Bun's `--inspect*`, `-c` and `--config` take a value only after `=` (proved on bun 1.4.2). Deno's table disagrees with `libs/cli_parser` at `d196f635`: `--v8-flags` and `--watch-exclude` wrongly listed; `--lock`, `--cpu-prof-*`, `--inspect-publish-uid` and aliases missing; short-option clusters not handled. The hold rule, npm specs and look-alikes are fine. `bunx` shows as its own process on Windows; `dx` never does (it is a `.cmd` running `deno x`). The note was wrong that `deno x` is one process. A fresh core-builder took fix round 1, with a binding probe-safety rule.
- Open for the owner: a first reading that sees nothing (the start mark wakes the watcher before `bun.exe` exists) drops a hook's name at the next reading of `bun`.
- **Incident.** Probing bun's `-r`/`--preload`, the reviewer passed a bare `a.js`. Bun 1.4.2 read it as a package name, downloaded `a.js@0.0.1` from registry.npmjs.org and ran it; the package is `alert(123);`. It left `~\.bun\install\cache\a.js` and `a.js@0.0.1@@@1` in the owner's real bun cache, which the lead confirmed. Nothing was deleted; removal is the owner's call. A SIM change was offered to the owner (package runners in probes).

## #434 rounds 2 to 3 (2026-12-09)
- Fix round 2 (fresh core-builder `worktree-agent-ad9b03dba45fc6536@d0570606`):
  - the attested C clears the ssh hint;
  - a report naming the attested folder is never kept as a hint;
  - `PLAN.md` limits name Debian-family files;
  - the lead's two rulings are written in.
- Review round 3 passed `d0570606`. Two Minor findings and one stale comment were sent back to the same builder (its first resume):
  - the filter also drops a foreign-host `FileUri` report;
  - the "feeds nothing" text holds only when the ssh's start time is readable;
  - `tests/ssh.rs:423` comment.
- Open for the owner: the new PLAN clause drops a remote folder spelled exactly like the local one until the ssh row shows. It is the builder's named cost, not yet ruled.

## #434 passes; #422 round 1 fixed (2026-12-09)
- #434 fix rounds 3 and 4 (the same builder, resumed twice): a foreign-host OSC 7 and OSC 3008 stay the ssh hint, and the text matches the code. Review round 5 passed `2ee204d6`; nothing open.
- Whole-crate run on `2ee204d6`: core 2982 passed, every target ok, and the #438 flake didn't fire. Host: `tests/core_killed.rs` failed 2 of 2 tests ("the child never printed its pid: Timeout"). The round-0 and round-1 builders saw it fail too, then pass. A test-runner is alternating base and branch runs to tell flake from regression before the merge.
- #422 fix round 1 (fresh core-builder `worktree-agent-a9b743910faf6d401@c0f89bae`): bun and deno tables rebuilt from upstream source; bun hidden options, clusters, `--linker` and bunx whole-word reading added; note corrected for `deno x` and `dx`. Review round 2 started (fresh reviewer).
- The builder's two questions, for the lead:
  - Unix `deno x` exec leaves only a cache `file:///` path, so nothing names the harness. Linux and macOS are planned, not supported: list it as a known limit.
  - `deno -A run npm:…` still names the package, though deno itself exits on it. Harmless.
- `core_killed.rs` failed 6 of 6 runs, alternating the integration tip `5130eb8e` and #434's `2ee204d6`: pre-existing, not #434's. Both tests need the Store PowerShell 7, so CI skips them. Store pwsh is 7.7.0.0, installed 2026-11-13, so no update today. Filed #439 (needs-triage, outside the spec). #434 sent to the merger.

## #434 merged; #411 started (2026-12-09)
- #434 merged as `Doofess/marshell@c76828b5`. 22 files. After the merge, `--lib registry` passed 132 and `--test ssh` passed 10.
- #411 started (core-builder, high risk) from `c76828b5`. Feature (b) reuses History's resume command. #410's route waits until after #411, since both touch Resume in `sessions.rs`.
- #413 (shell, TypeScript) is now unblocked, but it waits until no Rust agent is running.

## #422 review round 2 (2026-12-09)
- Round-1 fixes confirmed against upstream: bun-v1.4.2 `Arguments.rs` and `streaming.rs`; deno `defs.rs` and `parse.rs` at `d196f635`.
- One Important finding: on Linux and macOS, `deno x` execs into `deno run file:///…/npm/<registry>/<pkg>/<ver>/…`, so nothing names the harness. This supersedes the lead's earlier "known limit" call for it: AC1 covers every shape the note finds, and the fix is a cache-path rule.
- Minor findings: the subcommand word isn't found the way bun's `which()` and deno's `resolve_subcommand` find it; `--` and `-` are wrongly applied to bunx; a note error about bun's `-c`.
- A fresh core-builder took fix round 2 from `c0f89bae`, merging in #434's tip.
- Left for the owner: `deno watch`, and the `denox`/`dnx` program names.

## #411 built; #422 round 2 fixed (2026-12-09)
- #422 fix round 2 (fresh core-builder `worktree-agent-aa39a76133985abda@0ca27ea6`):
  - `package_of_deno_cache` added;
  - bun's and deno's subcommand rules ported;
  - `bunx_runs` is a port of bunx's `parse`.
  - Review round 3 runs on the round-2 reviewer, resumed.
- #411 built (core-builder `worktree-agent-ab44017fe71db86c7@dd3987e1`, 18 files): the toggle, allow list, gated write (`Session::write_at_prompt`, `server/typing.rs`), log line and `typed` event.
  - Feature (b) is not met. Launched harness tabs get no integration or nonce, so their leftover shell never attests. Both PowerShells leave bracketed paste off under ConPTY, so every PowerShell tab is refused. No window command reaches `Supervisor::typist()` without a change to `src-tauri/capabilities/default.json` (SCOPE: ask first), which blocks #415 and #416.
  - Notes: `PUT /v1/settings` ignores `allow_input`; `tab_resume_line` is in adapters' `server/outside.rs`; `.claude/rules/pty.md`'s last bullet ("never presses Enter") is stale against ADR 0007, which is setup-writer work.
  - Review round 1 started.
- #422 review round 3 passed `0ca27ea6`: the round-2 findings are fixed against upstream. Two Minor findings and a stale citation went back to the same builder (its first resume):
  - the path rules read non-`file:` URLs and `%`-encoded `..` as paths, so a crafted line names a harness, #406's `node_modules` rule included;
  - the cache rule is skipped under a `node_modules` above `DENO_DIR`.
- The reviewer's view: `-h`/`--help` naming is not a finding. #406's node rule makes the same choice, and if the owner wants it changed, it should be one follow-up covering node, bun and deno.
- #422 fix round 3 (`11048e9f`): `local_file` added, nearest package folder wins, citations fixed.
- Review round 4 passed it with two new Minors:
  1. `%` is refused everywhere, but deno decodes it only in `file:` URLs;
  2. nearest-wins lets a cache-shaped folder inside a real `node_modules` package name the wrong harness, a regression of round 3.
- Each Minor fix keeps opening another Minor. The lead made round 4 the last fix round: the builder's second and final resume. Any later Minor goes to the end review, not another round.

## #411 review round 1 (2026-12-09)
- `marshell-reviewer` on `dd3987e1`: 1 Critical, 2 Important, 3 Minor.
  - Critical: the gate types into a prompt line that already holds text, so Marshell's Enter runs it. A token holder's `/input` (`curl … | sh; `) or the person's half-typed `rm -rf ` gets executed.
  - Important: WSL tabs pass the descendant and ssh rules unchecked; the first-prompt clamp drops the margin.
  - Minor: an unreadable `wsl.exe` counts as "no ssh"; orphaned processes on the console drop out of `tree_in`; wall-clock times.
  - The lock can't deadlock (the write is a channel send).
- A fresh core-builder took fix round 1 with fail-closed fixes only. Critical: a per-session "input since the last attested C" flag, set by every write path including the gate's own, cleared only by an attested C; never send Ctrl+U.
- Owner questions raised:
  - should any live background descendant on the console refuse, not only ssh;
  - Resume's typed line runs `cd <launch directory>`, which conflicts with the spec's current directory.

## #422 passes (2026-12-09)
- Fix round 4 (`7c1269f4`): `%XX` is decoded in `file:` URLs only, matching the `url` crate deno uses, and a decoded `/` or `\` names nothing. The deno cache rule applies only when the folder after the last `node_modules` starts with `.` or `_`.
- The final review passed with no Critical or Important findings. The whole-crate run on `7c1269f4` passed: 3002 tests in the largest binary, 79 result lines, 0 failed. Sent to the merger.
- **End-review list for #422** (Minors, from the final review):
  1. `?` and `#` don't end a `file:` URL path (`detect.rs:1192`): a typed URL can give a wrong name.
  2. Invalid UTF-8 is decoded lossily, where deno on Windows refuses it.
  3. Tabs and newlines aren't dropped as the URL parser does.
  4. A changed, unnamed result: `/x/npm/h/@openai/codex/1.0/proj/node_modules/.cache/deno/npm/…/vite/…` now names Codex.
  5. Round 3's assertion was deleted instead of flipped (`detect.rs:3538`).
  6. Untested branches: `%2F`/`%5C`, `%25` decoding once, a bare `%`.
  - Open question for the end review: what reads a row's harness name beyond its label (hooks, notifications)? If anything does, Minors 1, 2 and 4 need a second look.
- #422 merged as `Doofess/marshell@3d3b0830`: 4 files; after the merge, `--lib detect` passed 102 and `--lib registry` passed 133.
- #423 started (core-builder) from `3d3b0830`. Its brief covers the WSL launched tab's leftover shell getting the integration and nonce, the hook-report generation, and the owner's end-the-old-conversation ruling. Windows launched tabs are left alone until question 13 is answered.

## Dogfood case (2026-12-09)
- The owner's screenshot: a Claude Code session working in `C:\dev\claude-setup` was shown as "PowerShell 7 · Marshell". "Marshell" was the launch folder, Marshell's default folder `C:\Users\Home Office\Marshell`, not the Marshell repo. This is #391/#393's case.
- The core side (#405 current directory, #408 hook-reported directory) is on the integration branch. The row and header display is #413, not yet built: TypeScript, waiting for the Rust agents to finish.
- Added to #413 as a live-check case (comment on #413). No new issue: #413 and #393 cover it.

## Owner's rulings on the open questions (2026-12-09)
The owner accepted every recommendation. Each is recorded on its issue.
- **claude-setup PR #245:** claude-setup's own project keeps connectors on, and `CLAUDE.md:5`'s clause is dropped. Marshell keeps its project-level `disableClaudeAiConnectors`.
- **Bun cache:** the two `a.js` entries were deleted by the lead, by literal path.
- **#437 rulings:**
  1. A refused transcript is refused with a true reason, on the tab and in History. History's side is #440.
  2. A config folder on a network share is a known limit; the importer refuses before listing (#440).
  3. The guard refuses internal-form link targets: #441 (side pane, high risk).
- **#434 rulings 4, 5, 8 and 11:** all four are known limits for the PR.
- **#420 ruling 6:** an own agent keeps its name and the harness's hook status.
- **#422 rulings:**
  - 7: `bunx` joins the hold, in #442, blocked by #423;
  - 9: accepted, and live-checked;
  - 12: `deno watch`, `denox` and `dnx` are out.
- **Ruling 10:** the probe rule, as SIM [0045](../sim/0045-a-probe-lets-a-package-runner-fetch-and-run.md) and #444 (setup-writer, started). #444 also fixes `pty.md`'s stale "never presses Enter".
- **#411 rulings:**
  - 13: launched tabs, Windows and WSL, get the integration and nonce, in #423, with its scope widened;
  - 14: a plain single line when bracketed paste is off;
  - 15: the Tauri command and its capability entry, as #443;
  - 16: any live descendant refuses;
  - 17: Resume's line uses the harness's last directory.
  - 14, 16 and 17 went to #411's fix round.
- **Dogfood:** the screenshot case was added to #413.
- The owner sent three questions to the claude.ai Project (2026-12-09): typing without bracketed paste (#411 ruling 14), internal-form link targets (#441), and the Store PowerShell test failure (#439). #441 waits for the Project's answer before it starts. The answer on question 1 goes to #411's next review round.
- claude-setup PR #245 merged as `e22f769` before the lead's question A. The owner had already ruled, in the claude-setup session (pre-merge round 3), that claude-setup's own settings keep `disableClaudeAiConnectors`. The lead posted a correction on the PR; the merged state stands unless the owner rules again.
- #444 merged as `Doofess/marshell@cf73ba5b`: the probe rule in ticket-loop, marshell-reviewer and scout; `pty.md` and the reviewer's input rule now follow ADR 0007; the roster gives `crates/core/src/ssh` to core runtime, which fixes the ownership contract test. `pnpm test:claude`: 3112 passed, 0 failed. SIM 0045's attempt is live.

## Feature requests filed (2026-12-09)
The owner asked, with screenshots, for future Changes features and a GitHub OAuth account. All filed as needs-triage, for after #400:
- #445: a line comment goes straight into the prompt. Line comments already exist (`CommentBox.tsx`, batched by `SendBar.tsx`).
- #446: a new file's name shows in green.
- #447: Mark as viewed, synced with the pull request's Viewed state through `gh api graphql`, which fits 6r-4a's gh-only design.
- #448: a file bar's ⋯ menu.
- #449: GitHub OAuth sign-in and direct API use. It overlaps PLAN phase 10's 2026-11-28 redesign and departs from 6r-4a's "Marshell handles no token", so it needs grilling.

## The claude.ai Project's research (2026-12-09)
The owner saved three notes in `OneDrive\Projects\Marshell\`:
- `2026-12-09-safe-typing-at-shell-prompts.md` (#411)
- `2026-12-09-link-target-allow-list-441.md` (#441)
- `2026-12-09-store-pwsh-test-timeout-439.md` (#439)

What each settles:
- **#411.** An attested A doesn't mean an empty edit buffer, in any shell. Pre-filled buffers (C-o, PSReadLine AcceptAndGetNext, zsh push-line and `print -z`), Vi command mode and continuation prompts all break it. Without bracketed paste, profile key handlers (PSReadLine SmartInsertQuote) rewrite typed keys. The note proposes a nonce-attested query key: a state query, held user input, a Marshell-bound accept, and for PowerShell an insert through `PSConsoleReadLine::Insert` from a one-shot file under `MARSHELL_HOME/run`.
  - The lead held ruling 14 in the #411 fix round on 2026-12-09; PowerShell stays refused, pending the owner.
- **#441.** On Windows, allow only a drive-absolute (`X:\`, `X:/`) or relative link target. Refuse anything starting with `\` or `/`, and an empty target. Volume GUID targets stay refused. Behaviour change for the PR: a `/x` target is refused on Windows. A mapped network drive is a separate product question.
- **#439.** The likely cause is the test, which never answers ConPTY's `ESC[6n`, together with a pre-rewrite ConPTY when `conpty.dll` isn't beside `marshell-host.exe`. The fix answers it with `DSR_REPLY` in `watch_for_kid`, as `elevated.rs` does. Diagnose with a `seen` dump first.

## Owner's rulings 18 to 25 (2026-12-09)
The owner settled the scope of typing "once and for all":
- **Shells.** Marshell may insert and run commands in any shell opened in it, behind the toggle and from its own window.
- **Harness prompts.** It may paste content into the prompts of Claude Code, Codex and Antigravity. That is ADR 0001's fill, without Enter.
- **Ruling 14 withdrawn.** PowerShell is never typed into key by key.
- **New ticket #450** (core, high risk, blocked by #411, blocks #415 and #416): a nonce-attested query key for PowerShell 7, Windows PowerShell 5.1, bash, zsh and fish, with PSReadLine Insert from a one-shot file under `MARSHELL_HOME/run/` (the owner approved the file). cmd is refused, and the UI says why.
- **Feature (a), the shell panel's `cd`, is dropped.** #412 was renamed to "opens in the tab's current directory", and #450 amends ADR 0007.
- **#451:** the mapped-network-drive gap, filed needs-triage.
- **A lead's misreading, cleared up.** The lead first read the owner's "supported harnesses only" as Resume. The owner meant pasting into harness prompts.

## Scope freeze (2026-12-09)
The owner froze #400: no new changes; the open tickets finish before the package planned for the evening of 2026-12-10.
- Owner, 2026-12-09: release on the night of 2026-12-10, from `main` after the #400 PR merges, which may be after 18:00. Everything open ships, #450 included. Reviews keep their full rounds; no lighter process.
- Owner, 2026-12-09: the freeze lets in very small changes (wording-sized) and nothing bigger. The first, added to #414: the Files filter placeholder reads "Filter, or ? to search in repository" on a GitHub-connected checkout.
- Owner, 2026-12-09 (question 31): a launched tab whose harness ran in zsh or fish gets no shell integration after the harness exits. It is a known limit for the release notes. #411 merges without "Feature (b) works"; that criterion moved to #450, together with replacing the TypedSince flag and the leftover first prompt that has no attested C.

## The Project's second round (2026-12-09, evening)
These are in `OneDrive\Projects\Marshell\`:
- `Research safe typing at shell prompts\`: draft handlers for #450 (`marshell.{ps1,bash,zsh,fish}`, `cases.sh`). They go to #450's builder as unverified drafts.
- `2026-12-09-review-434-422-second-opinion.md`, for the end review:
  - 1.1: fish fd 9 can be re-read when `/bin/sh` is bash below 5.1. Widen the limit text, or make it a pipe.
  - 1.2: replaying the tab's own output forges marks. A known-limit line.
  - **3.1, medium:** in bash, D and the exit code now wait for the user's `PROMPT_COMMAND`, which #434 moved without naming it. The owner decides.
  - 3.2: a WSL distro hostname kept as an ssh hint; `take_unattested` should use `local_host`.
- `2026-12-09-400-live-check-script.md`, for the live checker.
- `2026-12-10-next-alpha-draft.md`: release notes for 0.1.0-alpha.3.
- `README.md`, `DEVELOPING.md`, `NOTES.md`, `README-0.png`, `README-1.png`: the owner's README overhaul request, with four questions in NOTES.
- Owner, 2026-12-09, questions 32 to 38, the recommended answers:
  - 32: bash marks go before the user hooks again, in the end review, together with the Project review items 1.1, 1.2 and 3.2.
  - 33 to 36: the README overhaul is a separate draft PR to main, merged just before the tag. A docs-writer is on it.
  - 37: the WSL nonce reaching Windows programs is a known limit, and #423 corrects `shell.rs:83` and `PLAN.md:3138`.
  - 38: the lead removed the leftover `scratchpad/base-0389461a` worktree.
- Owner, 2026-12-09, questions 39 and 40: both are known limits. An Antigravity interrupt with no Stop, and a lost Claude Code SessionEnd, each make the next conversation count as nested. #411 round 3 (fresh agent): PowerShell and cmd are refused NoPaste by shell family, and attested_at is re-anchored at each attested A.
- 2026-12-09, evening: drive C: filled (37 MB free), and #411 round 3 failed to link with LNK1180. With the owner's OK (question 41), the lead deleted the `target` folders of 29 merged or replaced agent worktrees, by literal path, which left 756 GB free. Lesson: about 58 worktrees, each with its own `target`, filled 1.9 TB. Superseded worktrees' targets need pruning during a spec, not only after the PR.
- 2026-12-09: #423 merged as `326d9c9b` after three rounds. Fresh agents took rounds 1 and 2, and the owner approved tokio `test-util` as a dev-dependency (question 42). #411 round 3 passed review, with two small items being fixed (keep the earliest recomputed first-mark time; an allow-list of POSIX shell program files). #437 fix round 1 (ruling 1) was resumed.
- 2026-12-10: #411 merged as `d6e611df`. The merger saw `permissions.rs` `a_request_from_a_wsl_tab_marked_by_the_agents_hook_is_held` time out at 5 s; the lead reran it on the base and on the merge, and it passed every time (48 of 48, twice), so it was a cold WSL VM. #450 started in stages (1: core and PowerShell, then a report and stop; 2: bash; 3: zsh and fish; 4: docs). #441 started with the reason split (Network or Other) for #437.
- Owner, 2026-12-10: question 43, two refusal sentences (Network or Other); question 44, a config folder under a volume mount point is a known limit; question 45, no cut-off: the release goes out when all queued work is done.

## Pause for usage (2026-12-10)
Usage reached 97% and resets at 15:00. The lead posted a full handoff on #400 (the latest comment): in-flight branches, the queue and the next steps. No new agents start until the reset.
- 2026-12-10: the session ended for a fresh one (owner). The handoff addendum on #400 lists in-flight agents to check by branch, ruling 46 (#454 is the follow-up), and the four questions pending with the Project.
