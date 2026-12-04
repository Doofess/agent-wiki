# Does an edited project agent file reach the running session's next spawn?

Engine 2.1.336 (`claude --version`), 2026-12-04. All **observed** (probe ran) unless marked.

## Answer
Yes, but not at once. A file watcher on `.claude/agents` picks up an edit about 1.5 s after the save and reloads. A spawn after that uses the new body. A spawn within about 1 s of the edit still uses the old one.

## Probe
Scratch project `<scratchpad>/agentreload/` with `.claude/agents/probe-a.md` (haiku, tools Read, body "Reply with the single word ALPHA and nothing else."). A stream-json session ran under `--permission-mode dontAsk --allowedTools Read` with CLAUDECODE, CLAUDE_PID and CLAUDE_CODE_* removed. A shell outside the session did `sed -i 's/ALPHA/BETA/'` on the file between two user messages. Each message told the session to call Agent with subagent_type probe-a.

Run A (spawn 1s after edit): edit at 11:32:27Z, spawn 2 dispatched 11:32:28.77Z, reply ALPHA (old). Debug log: `11:32:28.963Z Detected skill change: ...\.claude\agents\probe-a.md`, 0.2 s after the spawn began.

Run B (15 s gap): spawn 1 11:33:23Z reply ALPHA, edit 11:33:49Z, log `11:33:52.211Z Detected skill change: ...probe-a.md`, spawn 2 11:34:06Z reply **BETA**. Final results: `REPLY=ALPHA`, `REPLY=BETA`. Same session, no restart.

Startup log line: `Watching for changes in skill/command directories: ...\.claude\skills, ...\.claude\agents, <project>\.claude\agents...`. The same watcher reloads skills, which is why the message says "skill change".

## Side finding
A first attempt had the probe session edit the file itself with the Edit tool. In dontAsk the Edit was refused even with `Edit(//c/Users/Home Office/.../agentreload/**)` allowed (three tries). It may be the `.claude` folder's protection. Not investigated. An external shell edit was used instead.

## Not probed
- `/agents` or any other forced reload: needs an interactive session; not tried. The watcher makes it unnecessary for file edits.
- Whether the watcher works for a trusted repo folder or `~/.claude/agents` (only the untrusted scratchpad project folder was tested). The log shows both folders watched.
- Edits made via an editor that writes atomically (rename); `sed -i` does rename too, so likely the same.
- The already-running agent (a subagent mid-run) is not touched; only new spawns were tested.
