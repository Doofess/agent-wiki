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
