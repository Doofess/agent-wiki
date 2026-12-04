# 2026-12-04 Which agent CLIs Marshell supports: the owner's direction

## The direction (2026-12-04)
- During slice 6aa-2's wrap-up, the owner said they intend to remove Copilot CLI support. Their goal is to support the four agent CLIs they count as the real ones: Claude Code, Codex CLI, Antigravity (`agy`) and DeepSeek's.
- This is an intent, not yet a slice. No spec, ticket or road-map issue holds it as of this date. The owner gave no timing.

## What it touches (as of Doofess/marshell@0a44bf91, `unread-284`)
- The five adapters as of this commit are Claude Code, Codex CLI, Antigravity, Qwen Code and Copilot CLI (the `adapters-builder` row in `CLAUDE.md`). The direction drops Copilot CLI, and Qwen Code is not among the four. DeepSeek's CLI has no adapter. PLAN.md names DeepSeek only for its vendor mark, and the other-agents manifests (Cursor, opencode, Amp, Grok Build, Kimi, Aider, Crush) are a separate list (PLAN.md §9, around line 1171).
- `AGENTS.md` (Working rules) says every agent CLI is supported equally, and `docs/PLAN.md` holds the multi-CLI design. Removing a CLI changes both. Under `SCOPE.md` it is a product decision for the owner, settled in its own slice's grilling.
- Open leftovers that would lapse with Copilot's removal: [#291](https://github.com/Doofess/marshell/issues/291) items 1 and 5 (Copilot stuck at Working after a failed turn, and Copilot turns that start without a prompt). Story 7 of spec #284 is already superseded ([2026-12-04 slice 6aa-2](2026-12-04-slice-6aa-2-unread.md)).

## Open questions for the slice that does it
- Does Qwen Code also go? The owner named four CLIs, and Qwen Code isn't one of them.
- Which DeepSeek CLI, and what it offers (hooks, transcripts, instruction files), needs a scout before its grilling.
- What happens to a user's existing Copilot sessions, hooks and instruction copies (the config service's undo and managed files).

## Removing the others now (2026-12-04, later the same day)
- The owner asked to remove support for every harness except the four now, rather than later. The lead proposed a slice of its own, after PR #290 merges: a new session, starting with `/mattpocock-skills:grill-with-docs`.
- Before the grilling, two read-only Explore agents mapped the footprint at Doofess/marshell@df6673a2: Copilot CLI and Qwen Code in one map, the other agent manifests, DeepSeek and the multi-CLI rules in the other. Their maps are filed below when they report.

## Working on Marshell from inside Marshell (the owner's decisions, 2026-12-04)
- The owner wants to work on Marshell from inside Marshell, to catch bugs and test it by hand. As of 2026-12-04 Marshell is not installed on the desktop PC, and the newest release is 0.1.0-alpha.2 (2026-11-26).
- **Build:** a release build of `main`, made with `pnpm tauri build` after #290 merges, and installed. It is never the dev build, because `pnpm tauri dev` restarts on every Rust edit and would kill every session inside it.
- **Real config:** the owner runs onboarding and presses Set up themselves; agents never do (SCOPE.md). First, an Explore agent checks whether claude-setup's installer and `setup-check` keep Marshell's hook entries in `~/.claude/settings.json`.
- **Bugs found:** the owner describes each one, and the lead files a `needs-triage` issue with a `dogfood` label (auto-memory `feedback-dogfood-bugs`).
- **When:** after #290 merges. The removal slice's grilling is the first session inside Marshell.
