# Remote Control auto-registration and opt-out (Claude Code 2.1.353, 2026-12-20)

## 1. What registers a session (read + docs; no live probe)
- `remoteControlAtStartup: true` in user settings. **Read** the owner's `~/.claude/settings.json` line 260: `"remoteControlAtStartup": true`. The repo template `C:\dev\claude-setup\settings.json` line 21 sets the same key, so install.ps1 puts it on every PC.
- Binary 2.1.353 (`grep -a -b -o`): offset 109138648 holds `repo-scoped settings cannot enable Remote Control; set it at user scope (/config)`, `remoteControlAtStartup: true in remote_control_at_startup`, `tengu_rc_autostart_resolved`. Offset 107169226 holds the description of `disableRemoteControl` ("claude remote-control, --remote-control/--rc, auto-start, and the in-session toggle").
- Docs (remote-control#enable-remote-control-for-all-sessions, settings-reference#remotecontrolatstartup): "Connect Remote Control automatically when each interactive session starts". Scope "Any file". Default when unset: org admin default, else Claude Code's own default (then asks in terminal). User settings: on "unless a higher-precedence source sets false". Project/local settings: a true is ignored, a false is honoured. Other triggers: `--remote-control [name]` / `--rc`, `/remote-control`, `claude remote-control`.
- Demo windows are interactive sessions, so they auto-connect. `capture.ps1` has no Remote Control key (grep: only a comment, line 45).
- Name: the session's prompt-derived title; prefix default is hostname (`--remote-control-session-name-prefix`, env `CLAUDE_REMOTE_CONTROL_SESSION_NAME_PREFIX`).

## 2. Per-session opt-out
- Best: add `"remoteControlAtStartup": false` to the demo's temp `--settings` file (capture.ps1 writes it). Flag settings outrank user settings, so only that session is affected; the owner's file is untouched. Docs: "Per-overrides" and the user-settings line above. **Read, not probed**: I did not run an interactive demo, because it would register a real peer and capture.ps1 is not mine to change.
- Also disables it per session: `disableRemoteControl: true` in the same `--settings` file (docs: "Any file"). Stronger, but it also blocks `/remote-control`; fine for demos. Do not put it in user settings.
- No `--no-remote-control` flag exists (`claude --help` shows only `--remote-control [name]`). `--setting-sources` could drop the user source but also drops everything else; not advised.
- Env var: none found for auto-start (only `CLAUDE_REMOTE_CONTROL_SESSION_NAME_PREFIX`). `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` / `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` make RC unavailable (docs, Requirements) but break far more and capture.ps1 strips `CLAUDE_CODE_*`; not advised.
- Changing the owner's settings.json or the template to false would touch every session: not wanted.
- Confidence: high that the key is the cause and that a higher-precedence false wins (documented); medium until one probe confirms it.

## 3. Removing the existing offline peers
- No CLI command found: `claude --help` and `claude remote-control --help` list none (searched for archive/cleanup/remove). Docs only say sessions are archived at claude.ai/code ("archived sessions", Claude Code archives a session on policy-off or `/resume`) and `claude remote-control --continue` works about 4 hours after a stop. No stated expiry for stale offline sessions.
- Practical route: archive them in claude.ai/code UI (owner action), or the sessions API behind it (not investigated). Unknown whether the offline ones age out by themselves. Confidence low.

## Unknown
- Live confirmation of the `--settings` false; any expiry of offline peers; a bulk-archive API.
