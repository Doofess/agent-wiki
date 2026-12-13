# Stop background_tasks after /clear, and per-row ids (claude-setup#235 items 6 and 11)

Engine: Claude Code 2.1.346. Date: 2026-12-14. Scout: engine-scout.

## Item 6: Stop's background_tasks after /clear, /resume, /branch

**Answer for /clear: refuted (the worry is wrong).** The shell is still in `background_tasks`. **observed**
- Probe: a mod in `--plugin-dir` with `on('classic.Stop')` logging `e.background_tasks`, run in `claude -p --input-format stream-json` in dontAsk, three messages: start `sleep 100` with Bash `run_in_background`, then `/clear`, then "Reply ok".
- Debug log (`$.ui.log` to debug):
  - Stop before: `sid=89b13907... tasks=[{"id":"bhc4y132j","type":"shell","status":"running","command":"sleep 100",...}]`
  - `session.load`, then `session.end reason=clear sid=89b13907...`
  - Stop after, new session id: `sid=2a10c819... tasks=[{"id":"bhc4y132j","type":"shell","status":"running",...}]`. The same task id, still running.
  - The shell's end arrived later as `prompt.submit` origin `task-notification` with `<task-id>bhc4y132j</task-id>`, then Stop had `tasks=[]`.
- The `id` is the Bash result's `backgroundTaskId`. The task store is per process, not per session.

**/resume and /branch: not probed.** In `-p`, `/branch` answers "/branch isn't available in this environment" (observed), and `/resume` is the same kind of command. `capture.ps1` refuses slash commands other than `/context`. So the claim for these two is **read only**: the d.ts says `session.load` is raised where `/resume`, `/clear`, `/branch`, `/btw`, `/rewind` swap the conversation, one path with `/clear`. Nothing in the d.ts says the task store is reset by it. An interactive hand check is the only way to prove them.

Other facts (read, d.ts 2.1.346):
- `StopHookInput.background_tasks?: BackgroundTaskSummary[]` is "in-flight background work (running/pending + backgrounded) registered in this session", with `id`, `type`, `status`, `description`, `command?`. It is optional, so absent says nothing.
- `session.end` with reason `clear` fires and no `session.start` follows. A mod that keys state on session id will see the id change.
- For a shell the Stop list omits, the mod's other signals are the `task-notification` `prompt.submit` and `tool.call` TaskStop (`result.task_id`).

## Item 11: a stable per-row id for transcript rows

**Answer: proven for UserMessage and AssistantMessage rows, with one trap.** The engine gives `e.requestId` on `ui.render`. It is the transcript message's `uuid`, the same one `$.session.messages` returns. **observed**
- Probe: a mod logging `ui.render` UserMessage and AssistantMessage plus `$.session.messages({last:10})` at Stop, in a `capture.ps1` demo (`-Prompt "say alpha" -Then "say beta"`).
- Result: user row "say alpha" drew with `requestId=a176aedb-0dc7-4988-85a8-0f0572ec1cd7`, and `$.session.messages` gave `uuid a176aedb-...` for that row. The same held for "say beta" (`863ad713-...`) and the assistant rows (`30d6ce4e-...`, `ff31b848-...`). Redraws kept the same id.
- **Trap:** a composer prompt first draws with `requestId="placeholder"` (twice, the second with `onScreen`), and only once stored with its uuid. All user rows share the placeholder id until then, so a mod must not claim a row on `placeholder`.
- d.ts text (read): `RenderInput.requestId` is "the tool_use_id for a dialog or tool row, the message id for a message, the agent id for a spinner"; `$.ui.scroll` takes it too. A `ToolUse` row's `requestId` is its `tool_use_id`, an `AgentRow`'s the agent's `id`. A `CodeBlock`'s is its content.
- No numeric row position exists: `UserMessage` props have only `text`, `origin`, `isExpanded`, `task`, `from`, `onScreen`. `onScreen` is the viewport's row range, not an index.
- Because the id is the stored uuid, a hot reload or lazy or out-of-order fullscreen drawing cannot change it. A reloaded mod sees the same id. **Not observed**: no reload was driven in this probe, so the reload half is **read** (inferred from the id being the stored uuid).
- To pair a row with its record without draw order: store the stored message's uuid on the record, or look it up with `$.session.messages({ after })`, and match `e.requestId`. The record exists at `prompt.submit`, before the uuid does. `prompt.submit` carries no uuid (read: its input is text and origin), so the pairing must happen at render, or by `$.session.messages` afterwards.

## Not found / unknown
- `/resume` and `/branch` leaving the shell in `background_tasks`.
- Whether `prompt.submit` or any event hands the mod the uuid of the row it is about to store (not searched past the d.ts).
- A hot-reload run for item 11.

## Method
Probe files (scratch): `C:\Users\Home Office\AppData\Local\Temp\claude\s\029132623974\scratchpad\probe235\` (mods `mod`, `mod2`, logs `d1.log`, `d2.log`, `out2.txt`). The probes used the user's normal config, with no credentials copied.
