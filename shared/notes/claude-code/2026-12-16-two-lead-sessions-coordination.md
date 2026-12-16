# Two `lead` sessions on one repo: messaging, worktrees, locks (Claude Code 2.1.348, 2026-12-16)

Marks: **observed** = a probe ran; **read** = text only (docs fetched 2026-12-16, which may trail the binary).

## 1. Cross-session messaging (ListAgents / SendMessage)

- Needs no setting or flag. "When a session meets the requirements, messaging is on with nothing to enable"; native Windows needs 2.1.234+. (read, https://code.claude.com/docs/en/cross-session-messaging.md)
- ListAgents works in a `claude -p` probe on this PC (observed). Output printed, verbatim shape:
  `This session is main-75 [5cbdf3] - the name other sessions use to message it ...` then `Peer sessions (1): Issue #334 [d20a91] · interactive · busy · started 5h ago`.
  So it lists the user's other live interactive session (name, kind, busy or idle, age, short id). Probe: `claude -p --model haiku --permission-mode dontAsk --allowedTools ListAgents --disallowedTools Agent`.
- Which sessions: subagents, own teammates, other local sessions "including background sessions"; a session appears only if it binds an inbox socket (a named pipe on native Windows). `claude -p` binds one too; `--bare` does not. (read, docs)
- Names (read, sessions.md "Name your sessions"): `--name/-n` at start, `/rename` later. Unnamed interactive sessions get a default display name = working-directory name + two-character suffix (`claude-setup-3f`). The probe's `-p` session was `main-75`. The `lead` command passes no `--name` (grep of install.ps1, docs/manual.md found only `--agent ... --settings ... --plugin-dir`), so leads get auto names. Duplicate names: Claude adds the short id from the listing (`[d20a91]`) to the address. User can `@`-mention a session by name (2.1.232+).
- Delivery (read, docs): receiving Claude reads the message between tool calls during a turn; an idle session gets a new turn started with the message (it wakes). Counts as usage like a typed prompt. `SendMessage` also takes `notify_when_idle` (2.1.236+): one notice when the other session next goes idle or exits; main conversation only, local sessions only, expires in 12 h.
- Reply-to: the receiver gets the sender's name and a reply address, and replies with SendMessage (read, docs "What a message looks like"). Binary strings agree (offset 108040817 region): `<cross-session-message ...>`, "This is from another Claude session, not your user. After completing your current task, decide whether/how to respond", "reply via SendMessage to the `from=` address".
- Marked as not from the user (read, docs + binary): cannot approve a permission prompt, slash commands arrive as plain text, receiver's own permission prompts still apply. Shown as a dim line `Message from @name: ...`, Ctrl+O for full text.
- Inbound control `crossSessionInbound`: `accept` / `hold` / `refuse` (any settings file). With none set, the default is by permission mode class: a receiver that bypasses permissions HOLDS a message (approval dialog) unless the sender also identifies as bypassing; a prompting receiver delivers unless the sender bypasses. dontAsk, acceptEdits, auto count as prompting; plan counts as bypassing when bypass is available. Held messages wait for the dialog, `dialogExpiry` default 5 min, then dropped; max 100 held. (read, docs "Control inbound messages")
  - Consequence here: the user's default is `bypassPermissions`, so two bypass leads should deliver to each other. A lead in another mode, or a `-p` sender in dontAsk, makes the default hold. Safest: put `"crossSessionInbound": "accept"` in the lead settings file (`--settings`). Not tested end to end (no second live session started).
  - A project `.claude/settings.json` or `settings.local.json` that sets `hold` overrides the user's value (binary string at 107372203); `refuse` from project/local wins over every other source.
- Limits (read): same-machine message cap about 1M chars; rapid burst refused at the sender; receiver rate-limits per sender, drops identical repeats, queues max 50; slow ping-pong between two sessions can run unbounded (no prompt) and costs tokens; after a long exchange `Not delivered: this session keeps answering other sessions` until the user types.
- Sandboxed Bash and hooks get `CLAUDE_CODE_MESSAGING_SOCKET` / `CLAUDE_CODE_MESSAGING_TOKEN`; on Windows the auth line is mandatory (read, docs; env names also in the binary at 104903175).
- Turn off: deny rules `SendMessage` / `ListAgents` (also removes subagent messaging) and `crossSessionInbound: refuse`.

## 2. Lead started inside a linked worktree (observed)

Probe: scratch repo `main` (commit A) plus `git worktree add ../linked -b lk` with commit B on `lk`; `.claude/settings.json` `{"worktree":{"baseRef":"head"}}`; agent `wtprobe` (`isolation: worktree`); `claude -p --model haiku --permission-mode dontAsk` run with cwd `linked`.
- Debug log: `Created agent worktree at: ...\wt-probe\main\.claude\worktrees\agent-af87a8954c6153bd2 on branch: worktree-agent-af87a8954c6153bd2`. So the subagent worktree goes into the MAIN checkout's `.claude/worktrees/`, not the linked worktree's (which got no such folder).
- The subagent's `git log --oneline` printed `4128004 B-on-linked / 480de78 A`, and `git worktree list` showed the new worktree at `4128004 [worktree-agent-...] locked`. So with `baseRef: "head"` it is cut from the linked worktree's HEAD (B), not main's (A). Docs agree: "Inside a worktree, "head" resolves to that worktree's HEAD, not the main checkout's."
- The new worktree is `git worktree lock`ed at creation (observed). A clean one is removed when the agent finishes (debug log `Removed agent worktree`, first probe).
- Transcripts follow the cwd: the probe session's folder was `~/.claude/projects/...-wt-probe-linked/`, with the subagent under `<session>/subagents/` (observed).
- Cleanup crossing sessions (read, worktrees.md "Clean up subagent and background-session worktrees"): removal at agent finish is of that agent's own worktree. Separately a periodic sweep removes subagent and background-session worktrees older than `cleanupPeriodDays` (default 30) that hold no changes, untracked files or unpushed commits, and releases locks of sessions whose process exited. It never removes one with work, nor one made by `git worktree add`. So one session's sweep can remove a clean, old, unlocked worktree another session made; a builder worktree with commits is kept. Not probed (needs 30 days).
- "How Claude Code enforces isolation" (blocks edits and git redirects into the main checkout) applies only to a session isolated by `--worktree` or `EnterWorktree`, not to one just started with its cwd in a `git worktree add` folder. Not probed.
- Project config for a session in a linked worktree comes from that worktree's own checkout; auto-memory, plugins installed at project scope and "don't ask again" Bash approvals (`settings.local.json` of the main checkout, except on Windows where the rule stays with the worktree) are shared with the main checkout (read, docs "What worktrees share").

## 3. Locks and shared state between two sessions of one project

- Not found: any per-project engine lock, or any warning when two sessions share one project. Searched docs and binary strings (`concurrentSessions`, `sessionRegistry`, lock). What exists: a lock on `~/.claude.json` writes (binary strings "Config lock compromised", offset 107972300 region) and a per-session pid-file registry (`[concurrentSessions] ... pid-file`) that feeds the session list.
- Transcripts: one `<session-id>.jsonl` per session under `~/.claude/projects/<cwd slug>/`; two sessions never share a file unless one resumes the same id twice (docs, sessions.md: both write one transcript, use `--fork-session`). A linked worktree has its own slug (observed: `...-wt-probe-linked` vs `...-wt-probe-main`).
- Auto-memory: "per repository, shared across worktrees": one directory for all worktrees of the repo (read, memory.md). Two sessions writing it can overwrite each other; no lock documented. (This PC sets its own memory folder; unverified how that interacts.)
- `settings.local.json`: shared across worktrees by the approvals rule above (read); no lock documented.
- Git: the stash stack is shared; the subagent's system prompt itself says "other Claude sessions may push or pop it concurrently. Never use bare `git stash`" (observed in the probe transcript).
- Agent-team task lists: `~/.claude/tasks/session-<8 chars>/`, one team per session (docs).

## 4. Other coordination features

- Agent teams: experimental, off unless `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` (env or settings `env`). Lead plus teammates, shared task list (`~/.claude/tasks/<team>/`, file-locked claims), mailbox files under `~/.claude/teams/<team>/inboxes/`. "One team per session: ... You can't ... share a team across sessions." So it does NOT link two separately started sessions. Side effect when on: a subagent Claude names launches as a teammate, which would change this repo's roster spawns. Not recommended. (read)
- Channels (https://code.claude.com/docs/en/channels.md, `channelsEnabled` setting in binary): push external events (CI, chat) into a session; not fetched in detail. Not session to session.
- Background sessions / agent view (`claude agents`, `claude attach`, `--bg`): sessions run in background and appear in ListAgents; `claude --bg --worktree` gives each its own worktree. Not probed.
- Remote Control: only for sessions on other machines or cloud; `isolatePeerMachines` irrelevant on one PC.

## Unknown

- No two live interactive leads were run, so delivery between two bypass-mode leads, the wake-up of an idle lead and the approval dialog are read from docs only.
- Whether a lead (`--agent claude-setup`, bypass) and its roster agents count as one session for the inbound class is not tested.
- Sweep of another session's worktree: docs only.
