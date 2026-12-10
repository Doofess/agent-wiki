# 2026-12-10 current directory: #400 session 7, first dynamic workflow

Continues [session 6](2026-12-10-current-directory-implement-spec-6.md) from its handoff on #400 (comment of 2026-12-10, 15:21 local). Integration tip at the start: `Doofess/marshell@dab44b00`.

## State at the start (2026-12-10, 15:23)
- Session 6 was still open, with its agents running. The owner said they must finish. Session 7 can't receive their reports, so it reads their branches, through a scratchpad monitor script.
  - #458's core-builder committed `1f3d2685` (fish marks end with ST), and its tree was then clean.
  - #459's core-builder had 4 uncommitted files and went quiet at 15:19.
  - The Grok scout committed `cc375c71`, then `2d32887e` (claims marked and narrowed).
- #450 stage 1 was at `220ff476` with a clean tree. #441 was at `b024b2e4`.

## The Grok card note (`docs/research/2026-12-10-grok-card-hooks.md`, #464)
- A `Notification` hook with `permission_prompt` marks the card showing. It is late, has no id, and can be overtaken. No hook marks the card answered or gone.
- The title's `⚠ Action Required` follows the permission queue only. As of `dab44b00`, Marshell reads no terminal titles.
- The question card (1–9), the cancel-turn panel (1–4) and the feedback modal (1–3) take digits and have no signal.
- The digit risk exists only on native Windows. In WSL and Linux the text arrives as a paste, which the cards ignore.
- The note named the owner's Windows account (line 12). It was caught before the merge.

## Owner's rulings (2026-12-10, session 7; all recommended answers)
1. Session 6 lets its agents finish and closes. Session 7 checks and merges their work, so one session alone merges into `current-directory-400`.
2. #459 merges before #450 stage 1, which merges once reviewed. Stage 2 starts from the new tip.
3. The Grok note reaches the integration branch squashed, with `%USERPROFILE%` in place of the account path.
4. #464: on native Windows, `marshell send` to Grok Build answers Copy. WSL and Linux are unchanged. The OSC 7501 probe is #471, after #400.
- The owner opted into dynamic workflows for this day's session.

## Workflow 1 (`marshell-400-rust-1`, run `wf_2a2e4a1f-fd0`)
- What it does:
  - #441's fix round: a fresh side-pane-builder merges `b024b2e4` into a fresh worktree, then `marshell-reviewer` reads it, with up to two fix rounds.
  - `marshell-reviewer` on #450 stage 1, with no merge.
  - #458's checks, by a test-runner.
  - Merges, one merger at a time: #458, #441, `research-wsl-foreground-proc`, and `research-grok-card` squashed.
- Counted Rust agents are held to one slot (`args.slots`) while #459 runs. The script enforces the cap with a semaphore and puts the mergers in a chain.

## Lessons
- A workflow can't resume an agent with SendMessage, so each fix round is a fresh builder that merges the previous round's branch. Flow allows that when a resume isn't possible.
- A research note written on this PC can carry the account name in a path. Check each note before it merges, not only the Project's notes.

## Later (2026-12-10, after 16:00)
- Workflow 1 finished:
  - Merged: #458 `2b153251`, #432's probe `f13bf760`, the Grok note squashed `0a735bb3`.
  - #441's fix round (`worktree-wf_2a2e4a1f-fd0-3`, `d89c0036`) stopped on a builder question.
  - #450 stage 1 review: 3 Important, 6 Minor (#450, issuecomment-7588748114). One Minor: the PowerShell tests write the developer's real PSReadLine history.
- #459 review: design sound, plus two tests to add. Its fix round runs by a fresh core-builder. Owner: same-line native codes stay reported; `$PSNativeCommandUseErrorActionPreference` is #473.
- #472 (dogfood): background-woken turns make the Done sound. Owner: such a turn marks the tab unread, silently. Scout note `research-woken-turn` `e059aa53`: no hook field names the trigger, and the probe needs a sign-in.
- #438 widened to six flakes.
- OneDrive check: 5 read-only checkers over 25 notes and 32 screenshots found about 40 gaps. Owner accepted every recommendation:
  - Cursor CLI gets Copy too.
  - #449: opt out of expiring tokens before 2027-01-05; sign-out revokes.
  - #457: a Copy-only Ctrl+C exception, Paste per #421, screen-reader keys reserved.
  - The diff design goes to #463's grilling.
  - The four wants from "What Is Marshell" go to IDEAS.
  - #450's five questions answered; 10b revised to the ticket's own rule (bind only free or Marshell's chords).
  - Live-check blockers: test-only coverage for WSL writes, zsh and fish installed with the owner, Windows 10 untested.
  - Project notes committed, names removed.
  - SIM 0046.
- Workflow 2 (`marshell-400-rust-2`, `wf_f73d6ba1-da5`): #450 stage 1 fix rounds with review (no merge); #441's ruling, review, merge.
- Lesson: a builder that writes tests against real pwsh can leak into the developer's real history. The review caught it. A probe's side effects belong in every builder brief that touches shells.
