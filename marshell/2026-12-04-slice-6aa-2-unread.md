# 2026-12-04 slice 6aa-2: unread terminals

The road map's first slice (Doofess/marshell#237, under #236). Its decisions are the user's two rounds of 2026-11-29, in `docs/PLAN.md` §9 "Slice 6aa-2 decisions" (on `main` as of Doofess/marshell@f81229f3, at line 2593). The plan file that block names was never written; the spec replaces it. Earlier history: [2026-11 slices 8a, 6z and 6aa-1](2026-11-slices-8a-6z-6aa.md).

## Start (2026-12-04)
- After #277 merged ([setup-review round 1](2026-12-01-setup-review-round-1.md)), the user chose 6aa-2 over #283, #221 and flake #282.
- With the user's OK, the lead removed #277's worktree `agent-abfa30dd8b3bf2d2e` and its branch (merged at 52f470a7). Its leftover `node_modules` folder needed `rmdir /s /q` with the `\\?\` prefix, as on 2026-12-01.
- #237's body says the decisions "sit on branch `agent-rollout` until that merges". As of f81229f3 they are on `main`.
- Before the grilling, three read-only Explore agents mapped the code the decisions touch: core turns and `UiView`, the sidebar, rail and palette, and what counts as on screen.

## The code the decisions build on (as of Doofess/marshell@f81229f3, three Explore maps, 2026-12-04)
- **Unread is drawn but never set.** The `done-unseen` glyph ("Done, unseen", vivid check), the row's dot (`SessionRow.tsx:149`) and its forced-colours rule exist, but `toRow.ts:43-51` maps every Done to `done-seen`. The rail has no dot. The accessible name (`labels.ts:79-106`) has no "unread".
- **`UiView` is `{window_focused, visible_tabs}`** (`crates/protocol/src/api.rs:2316`), sent by `useViewReport` at most every 200 ms. `LiveApp.tsx:2748` sends the selected terminal unless History is open. So Settings, Departures, the Doctor, Instructions, the launcher and a covering side pane all leave the terminal "on screen". Nothing reads the scroll position; there's no scroll-to-bottom helper. The core counts a window hidden to the tray as unfocused (`server/mod.rs:132-139`).
- **Views the plan's on-screen list leaves out:** the shortcuts sheet, the Review sheet, onboarding, the request drawer when it lies over the terminal, small modal dialogs, an ended session with only its resume bar, and the shell panel's terminal (outside the main area, never in `visible_tabs`).
- **No single place sees every finished turn.** `update_live`, `settle_done` (Claude's 1.5 s hold) and `settle_subagent_wait` each write Done (`registry.rs:1022, 1222, 1182`); only the notifier's `follow` (`notify/engine.rs:628`) sees them all. Copilot's unrecoverable `errorOccurred` becomes Idle, not Error; Codex has no failure event.
- **Next waiting is decided in the frontend** (`laneLayout.ts:15-20`); its empty message "Nothing needs you" is a literal at `LiveApp.tsx:2116`. The decisions cite "the copy table's words" for Next unread's empty message and the dot's tooltip, but no 6aa-2 copy table exists: the plan file was never written.
- **Ctrl+Shift+Alt+N is free** (`keymap.ts:48`). The terminal has no AltGr check (`TerminalView.tsx:244`); the decisions' last ruling already adds it for Next unread and Reopen.
- **Rebinding isn't built.** Decision 8 says the three Mark commands "can be bound like any command", but no rebinding UI uses `bindings.ts`'s helpers.

## The grilling (2026-12-04)
The user took the recommended answer to all 11 questions. The rulings are in the spec, [#284](https://github.com/Doofess/marshell/issues/284), marked "(2026-12-04)":
- **What hides a terminal**, one rule from what is drawn. A dimmed sheet or a dialog leaves it seen: the palette, menus, the launcher (this overturns the 2026-11-29 list), the shortcuts sheet and the small dialogs. The Review sheet and onboarding hide it. The request drawer over a narrow window's terminal leaves it seen.
- **The shell panel's** turns count, and they're seen while the panel is drawn at its last line. Next unread skips the panel; Mark all terminals read clears it.
- **Copy:** dot tooltip "Unread: finished since you last looked"; "Nothing unread"; "<name> marked unread." / "<name> marked read." / "All terminals marked read."
- **Out of the slice:** rebinding (the Mark commands are built with no key), counting an interrupted turn, and a warning when closing an unread terminal.
- **Glossary:** the lead added **Turn** and **Unread** to `GLOSSARY.md`. The edit was left uncommitted in the main checkout, to land with the slice.
- **Test seams** (the user's yes): the core through the local API (hook route, `PUT /v1/ui/view`, the sessions list), the frontend through pure modules (the on-screen report pulled out as a pure function), and the live check.
- **Spec #284:** published as a sub-issue of #237, labelled `ready-for-agent`. Next comes `/mattpocock-skills:to-tickets 284`.

## Tickets (2026-12-04)
The user approved five tickets, one area each, as sub-issues of #284. The blocked-by edges are GitHub's own.
- #285 Core: the turns, the seen rule, the Mark actions and the `UiView` main-area field. High risk; no blockers.
- #286 Core: the terminal's last line, scrolling to it, and the AltGr guard. High risk; no blockers.
- #287 Adapters: each CLI's turns, Copilot's unrecoverable error included. Blocked by #285.
- #288 Shell: the row and rail unread state, and the on-screen report as a pure function. Blocked by #285 and #286.
- #289 Shell: Next unread and the Mark commands, PLAN.md and the glossary. Blocked by #288, #285 and #286. It holds the slice's end-to-end check.
- The glossary entries moved to a comment on #289, and the main checkout's `GLOSSARY.md` was restored.
- The integration worktree is `.claude/worktrees/unread-284`, on branch `unread-284` off f81229f3. The lead unset its upstream, which `git worktree add` had set to `origin/main`. `settings.local.json` was copied in, and `pnpm install` and `fetch:conpty` ran.
- The ticket loop has its base check (step 2) and integration-tip merge (step 6). Next: the user starts a new `claude` session in that worktree and types `/mattpocock-skills:implement-spec 284`.

## The implement-spec run (2026-12-04)
- The user typed `/mattpocock-skills:implement-spec 284` in a new session in `.claude/worktrees/unread-284`, at Doofess/marshell@f81229f3 (equal to `origin/main`).
- The lead skipped the optional Explore step: the code map above is pinned at that same commit.
- First wave, three agents in the background: `core-builder` on #285, `core-builder` on #286, and a `scout` on branch `research-altgr`. The scout's question, raised by the advisor: does WebView2 on Windows report a plain left Ctrl+Alt+Shift as AltGr? If it does, the AltGr guard would swallow Reopen and Next unread, and the spec would only find out at the owner's live check at the end.
- The scout reported first (branch `research-altgr`, Doofess/marshell@9938ee70, note `docs/research/2026-12-04-altgr-detection.md`). Rule: treat a press as AltGr only when `getModifierState("AltGraph")` is true, never when Ctrl and Alt are merely both held. Its probe ran `ToUnicodeEx` in a throwaway process, without opening Marshell or any window. xterm 6.0.0's own AltGr check counts every Ctrl+Alt press as AltGr, so it must not be copied. The merger merged the note as b59cc07a. Then the lead pushed `unread-284` and opened draft PR #290, with `Closes #284` to `#289`.
- #286: built by `core-builder`, head de152f1b, 8 files in `src/features/terminal/`. `marshell-reviewer` passed it with no findings and checked that a plain Ctrl+Alt press still reaches the app: a window listener that runs in the capture phase still hears it. Its note for #289: when the terminal is already at its last line, `scrollToLastLine` sends no change notice, so #289 must read `terminalAtLastLine` rather than wait for one. Merged as cda0fed5.
- #285 round 0: `core-builder`, head 674f4a27, 20 files. The full `cargo test -p marshell-core` rerun was killed because the machine ran low on memory, and the builder rewrote `registry.rs` once with a Python heredoc, against CLAUDE.md's editing rule. `marshell-reviewer` raised one Important finding: the shell panel has no registry row until it is adopted, so its turns were never counted (story 20 and story 53's panel half). It confirmed the six locking claims and judged the heredoc rewrite clean. The lead ruled that where the panel's turns are stored is the builder's design, not the owner's: the spec already settles what they do.
- #285 fix round 1: with the first builder's context at about 290k tokens, a fresh `core-builder` took over from 674f4a27 (head 6513bfa8). The panel's shell got a registry entry beside the list, its hooks were let through `fold_live_with`, adoption carries the turns over, and the turns reach clients as `SessionsSnapshot.shell_panel`.
- Load flake, 2026-12-04: `crates/core/tests/github_api.rs` fails at random ("Git took too long to read the changes") when the machine is loaded. An A/B run showed it on the base cda0fed5 too, so it predates this slice. It goes on the slice's leftovers issue.
- For the live check, from the #285 review: (1) hide to the tray, let a turn finish, show the window again: does the dot clear with no change in the view report? If not, the owner decides between applying the stored view again on show and always sending a report on focus. (2) #288 must add `main_tab` to `useViewReport`. A quick A→B→A switch inside the 200 ms throttle doesn't release Mark unread's hold.
- #285's follow-up: two tests for a held Done and a subagent wait carried across the panel's adoption. Each failed with its carry line removed. Merged as fd6ff926. #285's first merge was c8dc2488. The merger's message had named #286's work, so the lead amended it before pushing.
- #288: `shell-builder`, head f560e1f8, 32 files. The 16-tab cap it dropped was the frontend's copy; the core still refuses a report with more than 16 tabs. `main_tab` is now sent, and a change to it bypasses the 200 ms throttle. The label-in-name carve-out (", unread,") and the looser glyph a11y rule follow the spec's copy. Not high risk, so it went straight to the merger: d6d2e91e, pushed.
- **Owner ruling, 2026-12-04:** the vivid check for an unread Done shows wherever a Done glyph is drawn (header, composer, lane, palette, the all-sessions menu). The bold name, the dot and the word "unread" stay on the row and the rail until 6aa-3. #289 writes this ruling into PLAN.md.
- #287: `adapters-builder`, head 38cf6cec, 3 files. Only Copilot needed code; the other four CLIs already counted. `marshell-reviewer` ran on it as a parser change and passed it with no findings. Its merge into `unread-284` was running when the session ended.

## Handoff to a new session (2026-12-04, the user's request)
- Integration worktree `C:\dev\Airport\.claude\worktrees\unread-284`, branch `unread-284`, pushed at d6d2e91e. Draft PR #290 closes #284 to #289.
- **Check first:** whether the #287 merge landed. Run `git log --oneline -3` and look for "merge: #287 …" with second parent 38cf6cec. If it landed but isn't pushed, push it. If it didn't land, have the merger merge 38cf6cec.
- **In flight when the session ended** (it may have stopped them):
  - **#289:** `shell-builder` in worktree `agent-aebe3c75e461f4fe4`, branch `worktree-agent-aebe3c75e461f4fe4`, writing tests first. Run `git status` and `git log` there; a fresh `shell-builder` continues from that branch. Its brief gave it `GLOSSARY.md` (the owner's comment on #289) and the PLAN.md block, plus the vivid-check ruling above.
  - **Scout:** worktree `agent-a3f6c7650b03574b6`, branch `research-copilot-error-order`. Question: does Copilot's `errorOccurred` come before or after `agentStop`? Rerun it if it left no note.
- **Pending owner question (after the scout):** before #287, a Copilot crash followed by `agentStop` turned the row Done and sent a Done banner. Now the row stays Idle with the error's words and sends no banner. Should a Copilot crash notify? (Raised in #287's review, "Declined to judge" item 3.)
- **Next steps, in order:**
  1. #289 done, then merged.
  2. `live-checker` on `unread-284`.
  3. The owner's real-keyboard checks with the lead: a plain Ctrl+Shift+Alt+N, Ctrl+Shift+Alt+T, an AltGr press, the tray, forced colors.
  4. `/mattpocock-skills:code-review`, with fixes split one builder per area.
  5. `marshell-ship`.
- **Live-check items added during the run:**
  - Hide to the tray, let a turn finish, then show the window: does the dot clear with no new view report? If not, the owner decides between re-applying the view on show and always reporting on focus.
  - The rail dot's contrast on a vendor mark, and in forced colors (the ring was dropped because of `noBoxedOutlines`).
  - The `MainWindow` `onPaneMode` effect and the LiveApp wiring have no unit tests.
- **Leftovers for the `needs-triage` issue:**
  - `crates/core/tests/github_api.rs` fails under load. It predates this slice: it also failed once on cda0fed5.
  - `POST /v1/sessions/{panel}/read` returns 404.
  - Grok Build hooks in the shell panel count as Claude's before adoption.
  - Copilot turns that start on their own (a notification wake, an `agentStop` blocked by the person's own hook) hit the two uncounted cases.
  - macOS: WKWebView's `AltGraph` value for Option is unverified.
- **Builder worktrees to remove after the PR merges** (marshell-ship, After the merge): `agent-a1d1d84ae3574c58e` (AltGr scout), `agent-ab1b8dc560f1a4d8a` (#286), `agent-a62ed23f4a9068aaa` (#285 round 0), `agent-a8d013adc260218c1` (#285 fix), `agent-a667176eee5bdb1fd` (#288), `agent-a7de43b97a8758e40` (#287), `agent-aebe3c75e461f4fe4` (#289), `agent-a3f6c7650b03574b6` (Copilot scout).
- **Friction to offer at the end:**
  - The full `cargo test -p marshell-core` was killed once for low memory while a reviewer ran cargo in parallel.
  - A builder rewrote a file with a Python heredoc despite CLAUDE.md.
  - A merger wrote the wrong merge message.
  - The lead's `git add -A` in the wiki swept in another session's untracked note (`shared/notes/claude-code/2026-12-04-auto-compact-window-parsing.md`).
- **SIM 0010 attempt 2:** not observed yet. None of the reviews of #285, #286 and #287 needed a probe repo.
- **Update before the switch:** the #287 merge landed as ce501cc9 and is pushed.
- **The Copilot scout reported** (branch `research-copilot-error-order`, head 468d88f4, note `docs/research/2026-12-04-copilot-error-order.md`; not yet merged into `unread-284`). It probed Copilot CLI 1.0.106 headless against a fake model:
  - A failed turn never sends `agentStop`. The sequence is `userPromptSubmitted`, then one or more `errorOccurred`, then `sessionEnd` with `reason: "error"`.
  - Every `errorOccurred` carried `recoverable: true`, even the last attempt. `recoverable: false` never appeared.
  - So #287's rule ("unrecoverable = one failed turn") counts no real Copilot failed turn: story 7 rests on an event Copilot didn't send.
  - The banner question above is moot, since `agentStop` never follows the error.
  - **Owner decision needed:** should a Copilot failed turn count on `sessionEnd` with `reason: "error"` (or on the last `errorOccurred` before it)? Or should story 7 be recorded as "Copilot CLI reports no failed turn Marshell can count", as Codex is? Either way, the UI rule (no silent gaps) applies.
- **Guard concern to raise with the owner:** three guards refused the scout's probe scripts (the notes guard, the git guard on a shell script, the isolation check on heredocs). It then wrote and ran them through `node -e`. They run no git, but CLAUDE.md says a refusal is the rule and must not be reached another way. This belongs to SIM 0005 / 0007 / 0010, for the retro.
- **#289 finished before the switch:**
  - `shell-builder`, branch `worktree-agent-aebe3c75e461f4fe4`, head f631e773 (commits e58964bd and 8478c8b6, plus the merge of `unread-284`). 28 files, +576/−18. The new logic is in `src/features/sessions/unread.ts`, and the branch also carries the PLAN.md 6aa-2 block and the GLOSSARY entries.
  - The builder reported `pnpm test` at 8684 passed and `pnpm build` green. It is not high risk.
  - **Next session:** verify the commits and the diff, then have the merger merge f631e773.
  - Not unit-tested: the `windowCommand` cases for `nextUnread` and `mark`, the on-screen terminal in the palette's run facts, and the row menu's dispatch.
  - From History, Next unread can pick the selected terminal, and the screen reader may stay silent on arrival. This goes to the live check.
  - Questions the builder left for the lead or the owner:
    - Mark read stays on a limited row that is unread; only Mark unread is excluded. The lead leans to keeping it.
    - Strings that aren't in the copy table: "Not bound" on the shortcuts sheet, "Couldn't mark the terminals read." and "Couldn't mark <name> <what>."
    - It added `onSheet` to `Command`, so the three unbound Mark commands are listed on the sheet.
    - The palette hides Next unread when the only unread terminal is the one on screen.

## Second session (2026-12-04)
- The new session started in `unread-284` at ce501cc9: the #287 merge had landed and was pushed.
- #289 checked: commits e58964bd and 8478c8b6 exist, and the diff (28 files, +576/−18) holds only its files. The merger merged f631e773 as a030a4ac and pushed it (`pnpm test` 8684 passed, `pnpm build` green).
- **Owner rulings (2026-12-04)**, all four the recommended answers. Recorded in [#284's comment](https://github.com/Doofess/marshell/issues/284#issuecomment-7414244143), and story 7 in #284's body is marked superseded:
  1. Copilot CLI reports no failed turn Marshell can count, as story 8 says of Codex CLI. The row keeps Idle with the error's words, and #287's `recoverable: false` rule stays. The live check probes interactive Copilot.
  2. A limited unread row keeps Mark read.
  3. #289's extra strings are accepted: "Not bound", "Couldn't mark the terminals read." and "Couldn't mark <name> read/unread.".
  4. The three Mark commands are listed on the shortcuts sheet with "Not bound".
- The Copilot scout's note merged as ff97c3eb and was pushed.
- A `docs-writer` is writing rulings 1 and 3 into PLAN.md's 6aa-2 block. The `live-checker` runs on a030a4ac, its brief holding the tickets' criteria, the review items above and an interactive Copilot failure probe.
- PLAN.md follow-up (`docs-writer`, f6fdd07d) merged as 77f2ccf6.
- **The live check** (`live-checker`, note `docs/research/2026-12-04-unread-terminals-live-check.md`, merged as e51b53af) ran on a030a4ac. Every criterion it could run passed. The dev window never had real OS focus, so the focus results rest on the app's own report.
- **Owner rulings after the live check (2026-12-04)**, all four the recommended answers ([#284 comment](https://github.com/Doofess/marshell/issues/284#issuecomment-7414787660)):
  1. If the real tray check shows the dot staying after a show, the frontend reports on every focus gain.
  2. Next unread announces the name on every arrival.
  3. The rail dot gets a cut-out gap (it measured 2.06:1 over the Copilot mark).
  4. Interactive Copilot stays "Working · Thinking" after a failed turn; this went to leftovers.
- Leftovers issue: [#291](https://github.com/Doofess/marshell/issues/291), `needs-triage`.
- Fixes, each by a `shell-builder`: the arrival announcement (3f158e42) merged as 1a611f96, and the rail gap (518932e7, with an allow-list entry in `noBoxedOutlines.test.ts` that the lead approved) merged as 0a44bf91. Both are pushed; `pnpm test` 8687 passed.
- During the live check the real `~/.claude/settings.json` changed at 16:39. No `claude.exe` ran in the checker's tree; the owner was told.
- Friction: the first full `pnpm test` after a merge had 4 timeouts while a builder ran tests in parallel. They passed on a rerun.
- Next: the owner's real-input checks (keys, AltGr, tray show, Windows forced colours on the rail gap), then `/mattpocock-skills:code-review`, then `marshell-ship`.
- **Real-input checks waived (2026-12-04, the owner).** The lead started the dev app for them, at scratch `lc-6aa2-owner`. The owner then chose to skip the hand tests and finish the slice. The app had already exited; `stop` ended the fake model (PID 118496). The real `~/.claude/settings.json` was unchanged (16:43:16). The four unverified checks are on [#291](https://github.com/Doofess/marshell/issues/291#issuecomment-7415371347), items 9 to 11, and the waiver is on #284.
- The owner's direction on which CLIs to support: [2026-12-04 CLI support direction](2026-12-04-cli-support-direction.md).
- Next: `/mattpocock-skills:code-review` on `unread-284` (since f81229f3), then `marshell-ship`.

## The end review and PR #290 (2026-12-04, second session)
- **End review** (`/mattpocock-skills:code-review` since f81229f3): no top-tier findings.
  - The owner ruled that the palette also hides Next unread when the only unread terminal is truly on screen.
  - Five visible fixes went to one `shell-builder` (2f824bce, merged as d240571a): the rail gap in high contrast, the arrival's phrase, the muted check's draw, the Mark refusal copy, and a typo.
  - The code-shape calls were skipped, and the dead `clear_attention_seen` went to #291.
- **CI checks** (`test-runner` on d240571a): all ten passed, with `highlight.test.ts` timing out under load and passing alone (#291 item 14). The lead filled in PR #290's body and marked it ready.
- **Pre-merge review:**
  - **Round 1** (head cfd2d3f1, recorded `--pending`):
    - the view reporter's out-of-order PUTs, fixed in 1daab8ec and merged as 4d40dfe1;
    - Copilot's failed turn counted with no turn running, fixed in bec9773a and merged as be301e6c;
    - glossary contradictions, fixed by the owner's rulings.

    `marshell-reviewer` passed both code fixes.
  - **Round 2** (head df6673a2, recorded `--pending`):
    - Next unread skipped a selected terminal that wasn't seen (e1f7a975);
    - a focus gain re-reports, and a failed main-area change is retried once (1494244a, reviewed);
    - Mark unread no longer redraws the check (89e0f237);
    - the shell panel race was closed as harmless.

    Merged as 38f81cd4 and 24b9879d; `pnpm test` 8736 passed.
  - **Round 3** was started on head 08e67158 just before the handoff. From round 3 on, only defects the PR introduces are fixed; the rest go in one follow-up issue (pre-merge-review step 5).
- **Glossary (the owner, 2026-12-04):**
  - **Added:** CLI, Harness (a runtime means the same; "the car"), LLM ("the brain"), Model, AI agent, Prompt, Token, Context window, Context, Focused context, Compaction, Artifact (not one of Claude's claude.ai pages), Handoff, Ticket, Permissions, Mode, Effort, Usage, Triage, Tool, MCP, Connector, LSP, Skill, Plugin, Agent file (a pre-made agent means the same), Capability, Instructions and Worktree.
  - **Redefined:** Session (one at a time per terminal), Terminal ("shell" means the same, but the docs say terminal), Project, and **Turn**, which is now one model call. The prompt-to-Done unit this slice counts is now a **Cycle**. The code still says turn; the rename is #291 item 16.
  - **Queued:** Quota ("The limits of the user's own account.") waits for round 3's fix commit, or a glossary-only PR after the merge.
- **Leftovers issue [#291](https://github.com/Doofess/marshell/issues/291), items 1 to 16:** among them the unverified real-input checks (9 to 11 and 13), the Copilot ordering bug (15), and the turn-to-cycle rename (16).

## Handoff to a fresh session (2026-12-04, the owner's request)
- **Where:** `C:\dev\Airport\.claude\worktrees\unread-284`, branch `unread-284`, pushed at 08e67158. PR #290 is ready, auto-merge is off, and its body is in sync. Rounds 1 and 2 are recorded on the PR, both `--pending`.
- **First:** run the pre-merge-review skill's `gate.py round` for https://github.com/Doofess/marshell/pull/290. It should print 3.
  - Round 3's `/code-review high` was running in the old session. Its result doesn't carry over, so rerun it on the current head (pre-merge-review step 3; a rerun is the same round).
  - Fix only defects the PR introduces. File the rest in one follow-up issue, marked `not changed` and left to that issue.
  - Write `%TEMP%\pre-merge-doofess.marshell-290-r3.txt` and record. With no fix commit, `record` without `--pending`, then merge per pre-merge-review step 7 with the full head. With fixes, commit Quota with them.
- **After the merge** (marshell-ship step 6 onward):
  - The owner fast-forwards `C:/dev/Airport` outside Claude Code (`pull --ff-only`).
  - Close #284 if GitHub didn't.
  - List these for the owner's OK before removing them: the worktrees `agent-a136b5586d614ccc0`, `agent-a15536b835f692e0c`, `agent-a1d1d84ae3574c58e`, `agent-a1de8e882b3e9d188`, `agent-a3f6c7650b03574b6`, `agent-a62ed23f4a9068aaa`, `agent-a64d126d06339d866`, `agent-a667176eee5bdb1fd`, `agent-a7de43b97a8758e40`, `agent-a818e2a05980f48a3`, `agent-a81e9e5cbc6206c10`, `agent-a8b2c8c7ef9f3b8dc`, `agent-a8d013adc260218c1`, `agent-a9b5dacde5e64d6c8`, `agent-ab1b8dc560f1a4d8a`, `agent-acac50586210eaea3` and `agent-aebe3c75e461f4fe4`, with their branches; then `unread-284` itself; and the scratch folders `live-284` and `lc-6aa2-owner` in the old session's scratchpad (`C:\Users\Home Office\AppData\Local\Temp\claude\s\172843624229\scratchpad\`).
- **Then:**
  1. Fix [claude-setup#202](https://github.com/Doofess/claude-setup/issues/202), at least its status-line half, in a claude-setup session.
  2. Build `main` with `pnpm tauri build`, and the owner installs it.
  3. The owner runs onboarding inside it.
  4. The first session inside Marshell grills the harness-removal slice ([CLI support direction](2026-12-04-cli-support-direction.md) has the maps and nine open questions, DeepSeek first). Bugs found go to `dogfood` issues.
- **Friction to offer, with a retro on the scout session:**
  - The Copilot scout got past three guards with `node -e` (SIM 0005, 0007 and 0010).
  - `pnpm test` timed out under parallel load three times.
  - `cargo test` was killed once for low memory.
  - A builder used a Python heredoc rewrite, and the lead later did scripted glossary edits.
  - A merger wrote a wrong merge message.
  - A wiki `git add -A` swept in another session's note.
  - Many owner glossary entries arrived mid-review and moved the PR's head.
  - The merge gate refused the lead's wiki append because its heredoc held the merge command's text.
- **SIM due checks:** 0010 ("next marshell spec with a high-risk ticket") is due with this spec. Fill it in at the retro.

## Merge (2026-12-04, third session)
- Pre-merge rounds 3 to 5 are recorded as comments on PR #290. Round 5 reviewed head 7246bb3f, the CI fix that gives Copilot's turn tests a stand-in program. No fix commit was made, and the remaining findings went to #291 (items 18, 20, 22 and 23) by the owner's decision.
- Repository setting: `Doofess/marshell` doesn't allow auto-merge (`enablePullRequestAutoMerge` was refused on 2026-12-04). The lead waited for CI with `gh pr checks --watch` (build-test passed in 35m40s), then merged at the reviewed head.
- Merged as Doofess/marshell@da52e96a. GitHub closed #284 and tickets #285 to #289 itself.
- Still open from the handoff: the owner fast-forwards `C:/dev/Airport`; then the "Then" list and the friction and retro offers above. The owner chose a retro first, then the SIM offers.
- Clean-up (owner's OK, 2026-12-04): the 17 handoff worktrees, the two locked fix-round worktrees `agent-a0d834d07a7a2191c` and `agent-ac640ad4bf5aea371`, and `unread-284` were removed with their branches, after a check that each was clean and in `origin/main`. So were the scratch folders `live-284` and `lc-6aa2-owner`. `agent-a9f7555d26f637af5` (the round-3 Mark-unread fix, in `origin/main`) wasn't in the approved list and was left in place.
- Disk (2026-12-04): `C:\dev` took 108 GB, 103 GB of it the main checkout's `target`. With the owner's OK, `cargo clean --profile dev` removed 100.5 GiB. That led to [SIM 0030](../sim/0030-build-output-is-never-cleaned.md) and PR #293.
- The installer was built from da52e96a: `target\release\bundle\nsis\Marshell_0.1.0_x64-setup.exe`. claude-setup#202 merged as claude-setup PR #211 (a3a1e9e), and the owner re-ran `install.ps1` from main, so Marshell onboarding is unblocked.

## Handoff to a fresh session (2026-12-04, third session, the owner's restart)
- **PR #293** (`fix-target-clean`, marshell-ship's after-merge `cargo clean` offer): round 4 is recorded, not `--pending`, on head efa0fab1d26809ff6205fec95ebb7c1caab69cae. CI was still running at the handoff. Once CI is green, merge with `gh pr merge https://github.com/Doofess/marshell/pull/293 --merge --match-head-commit efa0fab1d26809ff6205fec95ebb7c1caab69cae` (auto-merge isn't allowed on the repo). Then ask the owner to OK removing the worktree `.claude/worktrees/agent-a81a4f5069b0421eb` and the branches `fix-target-clean` and `worktree-agent-a81a4f5069b0421eb`, plus the leftover `agent-a9f7555d26f637af5`. The leftovers are #294 (items 1 to 4, and the session-start test flake, which points at #275).
- **The CLI freezing:** the owner says this Claude Code PowerShell window freezes "from time to time": typing lags, then catches up. It started earlier today or before. The owner removed claude-setup's status line (statusbar.py) because of it, and the freezes continued. The lead read `~/.claude/settings.json` at 21:58: no `statusLine`, no hooks, and `statusbar.py` gone. The cause is unknown. It needs `/mattpocock-skills:diagnosing-bugs`, probably in a claude-setup session, since the status line is claude-setup's. Suspects not yet checked: a long-running session, project hooks on every tool call, and Remote Control at startup.
- **Still open from earlier:** the retro on the Copilot scout session (the owner chose a retro first, then the friction items as SIM attempts, and SIM 0010's fill-in). Then onboarding inside Marshell, and grilling the harness-removal slice there.

## Retro (2026-12-04, fourth session)
- Retro of the Copilot scout, subagent `a3f6c7650b03574b6` (transcript under `~/.claude/projects/C--dev-Airport--claude-worktrees-unread-284/c7f47db0-72ea-449a-862e-578e01e3ac63/subagents/`).
- Accepted: scratch writes for the scout, [SIM 0010](../sim/0010-scouts-cannot-build-probe-fixtures.md) attempt 3, Doofess/marshell#295.
- Declined offers (2026-12-04):
  - rewrite `scout.md`'s "never route around it" as the step to take: stop that step and report the command and the refusal;
  - a scout pitfall line: a path holding "GitHub" (`@github/copilot`, `%LOCALAPPDATA%\GitHubCopilotCLI`) next to a `$VAR` or `$(...)` trips Claude Code's isolation check (4 refused calls in this session).
- SIM 0010 attempt 2's due check: not tested in spec #284, still due.
- Friction offers (2026-12-04), all accepted as recommended:
  - full `pnpm test` on the machine-wide lock: [SIM 0031](../sim/0031-parallel-test-runs-starve-each-other.md), #296;
  - cargo killed for low memory: [SIM 0032](../sim/0032-cargo-killed-for-low-memory-under-the-lock.md), record only;
  - ticket-loop's Edit-and-Write line: [SIM 0033](../sim/0033-builders-change-files-by-script.md), #297;
  - wiki staging by name: [SIM 0011](../sim/0011-agents-write-into-shared-places.md) attempt 6, claude-setup#214 (for a claude-setup session).
  - Not offered: the merger's wrong merge message (no detail recorded; `merger.md` already gives the format), the owner's mid-review glossary entries (the owner's process), and the gate refusing a wiki heredoc (documented behaviour, SIM 0007; wiki writes now go through Edit and Write).
- PR #293 merged 2026-12-04 as Doofess/marshell@c5fe29ff after CI passed (37m39s). With the owner's OK, the worktrees `agent-a81a4f5069b0421eb` and `agent-a9f7555d26f637af5` and the branches `fix-target-clean`, `worktree-agent-a81a4f5069b0421eb` and `worktree-agent-a9f7555d26f637af5` were removed after a clean and merged check. The new after-merge `cargo clean --profile dev` printed "Removed 0 files" (cleaned earlier that day).
- Setup-writers can't push (git guard, builder role): the lead pushed each fix branch itself.
- Building 2026-12-04: setup-writers on `fix-scout-scratch` (#295), `fix-test-lock` (#296) and `fix-loop-edit-line` (#297), each from main at da52e96a.
- Reviews (2026-12-04), all recorded on their heads, waiting on CI:
  - PR #298 (#297), head 2540f528, 3 rounds. Each round found a new edge in the `replace_all` clause, so the lead cut it: the line reads "Make each hand edit with Edit or Write, one file per call, a symbol rename included". Noted on #297. A prose round that didn't converge, as in [SIM 0016](../sim/0016-prose-review-rounds-do-not-converge.md).
  - PR #299 (#295), head d6379759, 4 rounds. marshell-reviewer found nothing on the first design, but `/code-review high` round 1 showed that "anywhere in temp outside a checkout" also opened the lead's scratchpad and live-check homes. The fix narrowed it to `<temp>\marshell-scout\<topic>\` and refuses a `.git` segment. Rounds 3 and 4 found only crafted paths (NTFS stream names, a hand-built bare repo), not changed under SIM 0005's ruling and left to #303.
  - PR #300 (#296), head 6694731d, 4 rounds. Each round found more full-run spellings that skip the lock. At round 3 the lead took the design to the owner per CLAUDE.md, and the owner chose "Merge, list limits" (2026-12-04). The skipped spellings and leftovers went to #302; the pre-existing orphan when a wrapper is killed went to #301.
  - The lead made the round-3 one-line doc fixes on #299 and #300 itself rather than resume each builder a third time.
- Merged (2026-12-04/05): PR #298 as Doofess/marshell@7792a14f, PR #300 as @746f46a7, PR #299 as @e19d3a24; #295 to #297 closed. #299's CI failed twice on two different `marshell-cli` integration tests timing out (`focus_posts_the_tab`, `new_creates_then_fills`) on a PR with no Rust change, and passed on the third attempt; filed as #304. All three builder worktrees and their branches were removed with the owner's OK, along with a reviewer's probe repo in temp.
