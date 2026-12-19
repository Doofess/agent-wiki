# TaskStop task_id vs the agent's id (2.1.353, 2026-12-19; for claude-setup#424)

**Answer: yes, same id.** A background subagent's TaskStop `task_id` is its `agentId`.

- **observed** (claude -p, haiku, dontAsk, real config, two runs): the Agent result `toolUseResult.agentId` was `a83924cb621df6b88`. The TaskStop `toolUseResult` was `{"message":"Successfully stopped task: a83924cb621df6b88 (Run sleep 120 background)","task_id":"a83924cb621df6b88","task_type":"local_agent",...}`. The transcript file is `subagents/agent-a83924cb621df6b88.jsonl`. A second run matched the same way (`a427da65ce2e2a6ca`).
- Caveat: the probe passed that id as TaskStop input, so the result echoing it also shows only that the engine accepts the agent id and answers it back. It does not show what TaskStop returns when called by a name (the d.ts says a named agent or teammate is accepted by name too, `task_id` input at d.ts line 26890). The result type's `task_id` is "The ID of the task that was stopped" (d.ts 32205); for a name call it is unprobed.
- **read** (d.ts 2.1.352): `AgentInfo.id` "The agent's one id: `agent.spawn` answers it as `agentId`, its loop's events carry it as `agentId`... The Agent tool's record spells it `agentId` too". So the mod's agent/task id is the same string.
- Binary: the strings are split in the minified bundle (`Successfully stopped task: ` at byte 110515710 of versions/2.1.353); the code path was not traced.
- **Aborted foreground agent:** not probed (no Esc in -p). **read**: d.ts `turn.complete.isAborted` "True when the turn ended by interruption (`reason === 'aborted'`)" at 21917, a subagent's run included. It is a different path from TaskStop: no TaskStop result, so no task_id; match on `turn.complete` agentId.
- Unknown: TaskStop by agent name; the live TUI's task-list stop path.

Probe folder removed; leftovers: two transcripts under `~/.claude/projects/...ts-probe`.
