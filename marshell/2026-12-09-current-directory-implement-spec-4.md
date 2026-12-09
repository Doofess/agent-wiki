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
