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
