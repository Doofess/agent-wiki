# 2026-12-09 current directory: implement-spec of #400, session 4

Continues [session 3](2026-12-09-current-directory-implement-spec-3.md). Starts from the handoff on #400 (issuecomment-7551773300), at integration tip `Doofess/marshell@443283fb`.

## Started
- On 2026-12-09, two core-builders (Rust, in parallel): #434 (nonce prompt marks, high risk, on the critical path to #411 and #413) and #437 (transcript links, high risk). The step check passed: `ticket-loop` holds the base check (step 2) and the tip merge (step 6).
- Still ready after these two: #420, #422 (the `research-bun-deno` note is on the integration branch), #410 (all core, Rust), and #424 (shell, TypeScript, runs only when no Rust agent does).

## Owner's ruling: connectors stay on (2026-12-09)
- The owner accepted the lead's recommendation: `disableClaudeAiConnectors` leaves claude-setup's template (PR #245) and this PC's `~/.claude/settings.json`, because it also turns off Claude in Chrome's tab reading and `/schedule`'s connector setup. `syncClaudeAiPlugins: false` and `syncClaudeAiSkills: false` stay. The lead removed the key from the PC's settings; a general-purpose agent is changing PR #245, which needs a fresh pre-merge review after.
- Supersedes session 3's note that the PC had all three keys.
