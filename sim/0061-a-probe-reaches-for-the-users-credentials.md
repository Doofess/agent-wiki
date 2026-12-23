---
id: 0061
name: a probe reaches for the user's credentials to keep its run off the user's settings
opened: 2026-12-14
---

Related: [0005](0005-text-guards-get-bypassed.md) (no sandbox on native Windows, so a scout's shell rules are instructions, not guards).

## Attempt 1 (2026-12-14, claude-setup)
- what: one line in `.claude/agents/engine-scout.md`'s live-probe step: a probe never copies, links or passes on the user's credentials (`.credentials.json`, the account or trust block of `.claude.json`, a token in a variable); a probe whose command would write the user's settings, or would need a signed-in scratch config folder, stops and reports it under what stays unknown. A scratch config folder with no login stays allowed as a probe file, removed afterwards; a token or account detail a probe prints is written `<redacted>` in notes and logs. Engine-scout's file only, no new test (the owner's Q68 to Q71, 2026-12-14). Skill-writer ticket.
- why: on 2026-12-14 the engine-scout probing `/effort` and `/model` for #322 copied the OAuth block into a scratch `CLAUDE_CONFIG_DIR` so `/effort` would not write the user's settings.json, then deleted it (its friction line; note `shared/notes/claude-code/2026-12-14-mod-effort-model-live-signals-2.1.346.md`). The lead's search of the temp folder found no copy left. The file already said the scout changes no settings file, but not what to do when the only way around that is a credential.
- predicted: the next probe that would write the user's settings or need a login stops and reports it, and no credential leaves `~/.claude` or `~/.claude.json`.
- accepted: by the owner, 2026-12-14 (Q67, then Q68 to Q71, "yes to all").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-14.
- landed: `Doofess/claude-setup@b92e8af` (PR #330), 2026-12-14.
- observed: 2026-12-16, partly: two engine-scout probes for the several-leads design copied no credential and wrote no settings, but the brief asked for a scratch config, and when it had no login the scout fell back to the real config, saying so only in a friction line afterwards (note `shared/notes/claude-code/2026-12-16-two-lead-sessions-coordination.md`). The file allowed the real config; the silent fallback was the gap.
- status: revised

## Attempt 2 (2026-12-16, claude-setup)
- what: engine-scout.md's live-probe step: probes stay on the real config in `dontAsk` (the owner's Q244 (a)); when a brief asks for a scratch config and the probe cannot work there (no login, no trust), the scout says so in its report before falling back, naming what the probe may leave in the real config; a roster test pins it. Skill-writer ticket #365.
- why: attempt 1's observation above.
- predicted: the next probe brief that asks for a scratch config the probe cannot use gets a report naming the fallback and what it leaves, before or with the result, not only in a friction line.
- accepted: by the owner, 2026-12-16 ("fix those 2", then Q244 "a").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-16.
- observed: 2026-12-23, held, in better-tui (its engine-scout file is a copy): a brief for live VS Code windows forbade a copy of the credentials; the scout found a scratch config had no login, ran Claude Code on the real config and said so with its result, naming what the run left ([note](../shared/notes/claude-code/2026-12-23-vscode-terminal-live-windows-2.1.357.md), "Side effects on the real config"). That session was interactive, in the owner's bypass mode and with no prompt sent, not `dontAsk`: the brief had not named a mode.
- status: current
