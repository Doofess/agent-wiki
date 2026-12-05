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

## The footprint maps (two Explore agents, 2026-12-04, at Doofess/marshell@661c4356)
### Copilot CLI and Qwen Code
- **Size:** the Copilot adapter is `crates/core/src/agents/copilot/` (12 files, about 8.2k lines), and Qwen's is `agents/qwen/` (10 files, about 5.1k). Both reach into shared agent code, the server routes (`server/mod.rs`, `hook.rs`, `sessions.rs`, `agents.rs`, `profiles.rs`, `instructions.rs`, `doctor*.rs`), history (`history/mod.rs`, `import.rs`, `recorder.rs`), the bridge (`crates/hook`), the Doctor, the instruction library, uninstall (`crates/cli/src/uninstall.rs`), the frontend's marks, colours, motions, modes and approve card, and fixtures (`tests/fixtures/copilot`, 31 files; `qwen`, 28 files).
- **Protocol:** agent ids are plain strings, so no enum variants. Some fields exist for one CLI only: `AccountStatus.last_account` and `token_env` (Copilot), `AgentSetup.statusline_preset` (Qwen), `CopyRow.shared` (Copilot).
- **Written on users' machines** for Copilot:
  - `~/.copilot/hooks/marshell.json`, its `statusLine`, `skills/marshell/` and `instructions/marshell-*.instructions.md` (and `.github/instructions/` in projects);
  - Doctor fixes;
  - copies in WSL distros.

  For Qwen:
  - the `hooks` and `ui.statusLine` keys in `~/.qwen/settings.json`, `skills/marshell/` and `rules/marshell-*.md` (and `.qwen/rules`);
  - Doctor fixes;
  - distro copies.

  In Marshell's home: `agents/{copilot,qwen}/statusline-chain.json` is the only copy of the user's own status line.
- **Risky couplings:**
  1. The cleanup code (`remove_plan`) lives in the adapters. A leftover Copilot hook whose bridge is gone makes Copilot refuse every tool call (6n1 decision 13).
  2. An unknown `clis:` entry in a library doc is a parse error (`instructions/doc.rs` 223), and new docs default to all five CLIs (`doc.rs` 69).
  3. Saved ids: layout tabs and launcher memory (`layout.rs` 315), History rows (an agent TEXT column), archived transcripts that need `parse_for`.
  4. Freed ids: an own agent could take `copilot` or `qwen`, and can pick the `copilot` mark (`manifest.rs` 254).
  5. Generic code branches on the id: the 5-way `matches!` lists, `copy_event`, the approve-card answer, the resume and mode tables, the TS unions.
  6. `config/guard.rs` changes need the owner's OK.
- **Keep:** the bridge's `COPILOT_CLI` guard (`crates/hook/src/lib.rs` 76-80), and the dev guards protecting `~/.copilot` and `~/.qwen`.
### The other agents, DeepSeek and the rules
- **Seven manifest agents** (Cursor, opencode, Amp, Grok, Kimi, Aider, Crush) are in `crates/core/src/agents/manifests.json`, with `manifest.rs`, `catalog.rs`, `profiles/detect.rs`, the marks in `AgentMark/agents.ts`, `agent-colors.css`, `motion.css` and tests. Grok's guard in the bridge is at `crates/hook/src/lib.rs` 72-75. The core's foreign-agent hook filter (`server/hook.rs` 182-188) is generic, so keep it.
- **DeepSeek has no CLI of its own in Marshell.** It is a Claude Code preset (`agents/presets.rs`, `DEEPSEEK_API_KEY`); the row's agent stays `claude`. `docs/IDEAS.md` 57 says "DeepSeek has no first-party CLI". The candidates from `docs/research/2026-10-25-agent-and-tool-cli-manifests.md` are DeepSeek's Harness `dsh` (developer preview, no terminal UI, session-log upload on by default) and community CLIs (Deep Code, DeepSeek-TUI, Reasonix).
- **Own agents** (`~/.marshell/agents.json`) have no environment field, so they can't be provider presets. The glossary's Own agent entry ("such as a preset for another model provider") doesn't match the code.
- **Rules to change:**
  - `AGENTS.md` 5, 57 and 58;
  - `SCOPE.md` 3;
  - `CLAUDE.md` 33;
  - `GLOSSARY.md` (the Agent CLI entry);
  - `PLAN.md` 5, 1171 and 1180;
  - `README.md` 19;
  - `docs/BRIEF.md` 106 and 115 (an owner file; non-negotiable 2 promises that any other CLI or plain shell works with reduced status).

  No ADR records the CLI list; a new one fits. PLAN.md 42 (Gemini's drop note) is a precedent.
### Open questions for the grilling (from both maps)
1. Which DeepSeek: the Claude Code preset, `dsh`, or a community CLI?
2. Do dropped CLIs stay launchable as plain agents, or reachable as own agents (freed ids)?
3. Existing installs: a previewed cleanup on upgrade, remove-only code kept in uninstall and the Doctor, or leave the files?
4. Archived Copilot and Qwen conversations: keep the parsers, hide them, or delete them?
5. Old tabs of a dropped agent: show a "no longer supported" line instead of "Unknown agent: X."?
6. Marks, colours and motions: delete them, with a "do not add back" note?
7. Keep the Grok and `COPILOT_CLI` guards in the bridge?
8. PLAN.md decisions 6l1, 6l2 and 6n1 to 6n3: supersede them with a new decision, or delete them? And amend BRIEF.md's non-negotiable 2?
9. The library-doc `clis:` parse error: map dropped ids to a warning?

## The setup check before working inside Marshell (2026-12-04)
- An Explore agent read `C:\dev\claude-setup` at its local HEAD. A normal `install.ps1` run keeps extra `hooks` (the merge walks only the template's keys, `install.ps1` 196-235). `setup-check` (`skills/setup-check/SKILL.md` 47-49) treats any `hooks` key as an unfinished reset. Every install replaces `statusLine` wholesale (`install.ps1` 193, 230-231). The clean slate (`install.ps1` 1300-1306, keyed on `$cleanSlateId`) erases everything if its id is bumped.
- Marshell's Doctor reports a replaced Claude Code status line as Installed (`hooks.rs` 305-316).
- Filed: [claude-setup#202](https://github.com/Doofess/claude-setup/issues/202) (generic wording), and [marshell#292](https://github.com/Doofess/marshell/issues/292). The lead's advice: fix at least #202's status-line half before moving in.

## Moving in: the owner's decisions (2026-12-05)
- The installer `target\release\bundle\nsis\Marshell_0.1.0_x64-setup.exe`, built from Doofess/marshell@da52e96a, was still current at Doofess/marshell@e19d3a24: every change since touched only `.claude/`, `docs/`, `AGENTS.md` and `CLAUDE.md`. Marshell was not installed, and the real `~/.marshell` held only dev-run leftovers from 2026-10-17 to 10-21, with no `settings.json`, so onboarding shows on first launch.
- **#221 timing:** install and onboard now; [#221](https://github.com/Doofess/marshell/issues/221) (dev and installed builds share `dev.marshell.app`) is the next fix branch, before the harness-removal slice's implement-spec needs a live check. The installed build keeps its identifier, so it needs no reinstall.
- **Set up:** the owner presses Set up for Claude Code, Codex CLI and Antigravity only. Copilot CLI and Qwen Code are skipped, so the removal slice has no real hooks of theirs to clean up on this PC.
- **Old data:** the October leftovers in `~/.marshell` stay; anything odd they cause is a `dogfood` issue.
- **The first install lacked the hook bridge (2026-12-05).** The 2026-12-04 installer was made with a bare `pnpm tauri build`, as the 6aa-2 handoff said. Without `--config src-tauri/tauri.release.conf.json` (`release.yml` 84), the bundle skips `marshell-hook.exe`, `marshell.exe` and `marshell-host.exe`, so `%LOCALAPPDATA%\Marshell` held only `marshell-app.exe` and ConPTY. Onboarding's Claude Code step refused correctly: "Marshell's hook program is missing ... Reinstall Marshell". Nothing was written. The lead rebuilt with `pnpm tauri build --bundles nsis --config src-tauri/tauri.release.conf.json` from Doofess/marshell@e19d3a24 (exit 0, 14.68 MiB, `src-tauri/staged/` held the three programs). Lesson: a local installer for real use is built the release workflow's way.
- On 2026-12-05 the owner reinstalled from the rebuilt installer and finished onboarding ("now it works").
