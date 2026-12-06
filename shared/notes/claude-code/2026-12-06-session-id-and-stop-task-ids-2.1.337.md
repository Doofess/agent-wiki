# session.id vs session.start, and Stop background_tasks ids (2.1.337, 2026-12-06)

## Q1: `$.session.id()` after /clear, /resume, /compact
- **read**: `session.start` "Fires once per process for each loaded plugin ... then once per fresh load of one (never `/clear`)" (claude-code.d.ts, `'session.start'` doc, ~line 6727). So it does NOT fire when the id changes on /clear, and in general not on /resume or /branch (they swap the conversation inside the same process; no fresh plugin load).
- **read**: the event for a swap is `session.load`: "Fires when the conversation is about to be swapped: a resume, a clear, a branch or a rewind ... `next(e)` resolves `{ id }` once the new one is bound" (d.ts ~6802; raised for `/resume`, `/clear`, `/branch`, `/btw`, `/rewind`). `session.end` also fires on /clear and resume (reason `clear`/`resume`, d.ts ~6890).
- **read**: `$.session.id()` is "the session's id (the transcript file's name)" (d.ts ~3880). `session.compact` is a separate event; /compact keeps the same transcript, so no id change expected (not probed).
- Consequence: a mod that caches the id and refreshes only at `session.start` goes stale after /clear and /resume. Refresh in `session.load` (after `next(e)`, use the returned `{ id }`) or call `$.session.id()` fresh. Not probed live (interactive /clear needs a demo window).

## Q2: Stop `background_tasks[].id` vs Bash `backgroundTaskId` vs task-notification `<task-id>`
- **observed** (claude -p, haiku, dontAsk, Stop command hook via --settings; Bash `sleep 90` with run_in_background):
  - Bash tool result `backgroundTaskId`: `br0z0ija4`
  - Stop input: `"background_tasks":[{"id":"br0z0ija4","type":"shell","status":"running","description":"Sleep 90 seconds in background","command":"sleep 90"}]`
  - transcript task-notification: `<task-id>br0z0ija4</task-id>`
  - Same id in all three. After the shell finished, the next Stop had `"background_tasks":[]` (so "no longer listed" does signal the end; entries are running/pending, ended ones drop out).
- d.ts: `BackgroundTaskSummary { id, type ('shell','subagent','monitor','workflow'), status, description, command? ... }`; Stop input `background_tasks?` is optional and "Empty array when nothing is in flight" (~line 1183, 19073). Treat absent as unknown, not as empty.
- Caveat: only a shell was probed; ids of subagents/monitors not compared. Stop does not fire on every task change, only at turn end.

Probe folder removed.
