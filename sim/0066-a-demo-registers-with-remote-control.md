---
id: 0066
name: a live-check demo inherits the owner's Remote Control start-up and registers as a peer
opened: 2026-12-20
---

## Attempt 1 (2026-12-20, claude-setup)
- what: `capture.ps1`'s scratch `--settings` file for each demo sets `"remoteControlAtStartup": false`, with its reason beside it, and a test at the live-check scripts' seam pins it. Skill-writer ticket.
- why: on 2026-12-20 the lead's ListAgents listed 406 offline Remote Control peers, nearly all named after live-check demo prompts (`Example.com page title`, `Plain greeting`), as each demo is an interactive session under the owner's `remoteControlAtStartup: true` (user settings and the template `settings.json`). Engine-scout, [note](../shared/notes/claude-code/2026-12-20-remote-control-autostart-optout.md): a `--settings` value outranks user settings; no flag or env var does it; not probed.
- predicted: after the ticket merges and `install.ps1` runs, the next lead session's ListAgents shows no new peer named after a demo prompt from that day's live checks.
- accepted: by the owner, 2026-12-20 ("yes to the rest").
- provenance: claude-setup, lead session `claude-setup-lead-c22a` (Opus 5.5), 2026-12-20.
- observed: 2026-12-20, as predicted, in the same lead session rather than the next one (`claude-setup-lead-c22a`, after PR #450 merged as `Doofess/claude-setup@b1f404d` and `install.ps1` ran from main at 6c762fa): the #456 pictures' live check ran 8 demos from 11:32 to 11:37, with prompts such as "say hi in plain words, no emoji" and a researcher-agent prompt; ListAgents listed 425 Remote Control peers just before them and 425 after, the first page unchanged, and no peer named after those prompts. The kept demo's settings file held `"remoteControlAtStartup": false`. The engine-scout's per-peer start times are not in ListAgents, so whether the morning's `Plain greeting` peers came from before or after the merge is not known. The old peers stay listed (clearing them is the owner's, at claude.ai/code).
- status: current
