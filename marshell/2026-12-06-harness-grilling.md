# 2026-12-06 Grilling: supported and recognised harnesses

A grill-with-docs session on Doofess/marshell@725a5792. It started on 6aa-2b ([#238](https://github.com/Doofess/marshell/issues/238)) and, by the owner's first answer, became the grilling of a new slice that comes before it: [#350](https://github.com/Doofess/marshell/issues/350). Follows [2026-12-04 CLI support direction](2026-12-04-cli-support-direction.md).

## The owner's decisions (2026-12-06)
- **Order:** the removal is its own slice, #350, and blocks 6aa-2b. 6aa-2b then covers Claude Code, Codex CLI and Antigravity only.
- **The word "harness"** replaces "agent CLI" in the docs and on screen; the code keeps "agent" (ADR 0003, drafted, like ADR 0002 for sessions).
- **Supported harnesses:** Claude Code, Codex CLI, Antigravity; DeepSeek's `dsh` (github.com/deepseek-ai/deepseek-harness) joins later as [#351](https://github.com/Doofess/marshell/issues/351), after 6aa-2b and before the switch. "Which DeepSeek" was the owner's: not the Claude Code preset (ADR 0004, drafted). *Superseded on 2026-12-07: the owner dropped `dsh` (#351 closed); see [2026-12-07 harnesses implement-spec](2026-12-07-harnesses-implement-spec.md).*
- **Recognised harnesses:** Copilot CLI, Qwen Code and the seven manifest harnesses (Cursor, opencode, Amp, Grok, Kimi, Aider, Crush). The owner's words for them: "simple as possible. brand color and mark/logo, name and basic info like model and context window and usage." Each gets mark, colour, name; a launcher start with no first prompt, modes or Resume, and in a WSL distro where it runs there; recognition when typed in a terminal; no status, "just a notification that it stopped running, no matter the reason", under the usual notification rules; Restart runs the same command.
- **Basic info** (model, context, usage) only from the harness's own files, only where they update in real time, and only the fields the file states (no model tables); otherwise mark and name only. Its own slice after the switch: [#352](https://github.com/Doofess/marshell/issues/352).
- **Removed for recognised harnesses:** hooks, status line, config writes, Doctor, instruction copies, the Marshell skill, accounts, History (readers deleted, rows hidden), mode flags, the "Status limited" guess.
- **No cleanup code:** the owner said nobody else has installed Marshell. The lead checked on 2026-12-06: no `~/.copilot/hooks/marshell.json`, no `~/.qwen`, no `~/.marshell/agents/{copilot,qwen}`.
- **Instruction library:** a dropped id in `clis:` is ignored and left out on the next save (today it makes the doc a parse error and freezes its other copies, `instructions/doc.rs` 223 at 725a5792).
- **Kept:** the bridge's Copilot CLI and Grok guards; the dropped ids stay known, so no own agent takes them.
- **Docs:** PLAN.md gets a new dated block with "superseded by" pointers on the old adapter blocks; AGENTS.md's rule becomes equal support among supported harnesses; a dated BRIEF.md amendment (for #350, and separately for 6aa-2b).
- **Glossary** (uncommitted in the main checkout, for #350's docs ticket): Harness (replacing Agent CLI), Supported harness, Recognised harness; "agent CLI" replaced throughout. ADRs 0003 and 0004 sit uncommitted beside it.

## Facts gathered (2026-12-06)
- **Leftovers after a removal** (Explore at 725a5792): with the bridge installed, a leftover Copilot or Qwen hook is harmless (the core answers 204 to an unknown agent, the bridge exits 0). After `marshell uninstall` deletes `bin`, Copilot refuses every tool call (6n1 decision 13), and `agents/{copilot,qwen}/statusline-chain.json` is the only copy of the user's status line. Moot for #350 by the owner's answer above.
- **History rows** with no reader can't be opened or deleted (`server/history.rs` `check()` 404), hence "hidden".
- **Recognised info sources** (three scouts, notes on `research-recognised-info-copilot-qwen`, `-a`, `-b`): real time for Copilot CLI 1.0.106 (model, tokens; context only as the last call's input; premium requests at exit), Qwen Code 0.26.5 (model, tokens, context), Grok 1.0.70, opencode (source), Crush, Kimi, Aider (Markdown). Amp and Cursor unknown, need a live probe. The Copilot and Qwen probes used scratch homes.
- **For 6aa-2b** (commented on #238): wait signals per harness on `research-wait-signals-{claude,codex,antigravity}`; Hybrid was never built; Codex has no wait signal but the permission hook.

## Also this session
- The claude-setup session sent five `marshell` CLI findings from its live check; the owner had them filed as dogfood issues #346 to #349 (item 4, `send` never pressing Enter, is by design).
- Road map #236 updated: #350, then #238, then #351, before the switch; #352 after it.

## Next
- After the spec: `/mattpocock-skills:to-tickets 353`.

## Spec (2026-12-06)
- The owner approved the test seams (the local API first, the frontend row and launcher models, the bridge tests unchanged). Spec [#353](https://github.com/Doofess/marshell/issues/353), sub-issue of #350, labelled ready-for-agent.
- Dogfood bug filed the same session: [#354](https://github.com/Doofess/marshell/issues/354), Ctrl+V paste takes 5 s or more while the right-click Paste is instant.
- Tickets (`/mattpocock-skills:to-tickets 353`, the owner approving the breakdown as proposed on 2026-12-06): #355 to #366, sub-issues of #353, ready-for-agent, native edges. #355 adapters recognised table (Rust) -> #356 core start/restart/no status/History (Rust) and #358 config Doctor/library/uninstall (Rust); #356 -> #357 shell stopped notice (Rust); #359 delete Copilot (runs alone) after #356, #357, #358; #360 delete Qwen (runs alone) after #359; #361 adapters TS, #362 config TS, #364 shell TS (end-to-end, live check, also after #357) after #360; #363 side pane string, #365 docs, #366 setup start at once.
- The glossary and ADR 0003/0004 drafts were posted on #365; the guard refused restoring them in the main checkout, so they stay uncommitted there until #365 merges.

## implement-spec run, first session (2026-12-06)
- Integration branch `harnesses-353`, draft PR [#367](https://github.com/Doofess/marshell/pull/367). Merged by the session's end: #365, #366, #355, #358 (Doofess/marshell@2f61b1d4).
- marshell-reviewer on #355 found an Important bug: an administrator start of a recognised harness got a 400 for forced Manual mode. It was routed to #356 by a comment, and fixed there. On #358 it found nothing. On #356 it found a Critical bug: History retention lost its protection for pinned Copilot and Qwen conversations (`history/mod.rs` `sidecar_allowed_in`). A fresh core-builder ran fix-round 1 because the first builder's context had grown large (about 320k tokens, after hitting the 250-turn limit once).
- The owner's ruling: the setup's remaining "agent CLI" wording and the live-check skill's Copilot and Qwen fake recipes go to a follow-up ticket, [#368](https://github.com/Doofess/marshell/issues/368), blocked by #360.
- Findings routed by comment: Copilot's shim and found-path launch to #359; `offeredModes` to #361; `/v1/doctor/keep`'s TypeScript caller to #362; `manifests.json` and `resumeCommand.ts` to #364.
- Dogfood issues filed: #369 to #372.
- The handoff to a new session: the OS temp `handoff-marshell-353.md`.
