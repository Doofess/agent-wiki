# Roster agent levers, language servers and their memory cost (2.1.357, 2026-12-23)

Engine 2.1.357 (`C:\Users\Home Office\.local\bin\claude.exe`), Windows 11. Probes by engine-scout on the real config in `dontAsk`, without the Agent tool, `CLAUDE*` variables stripped. Scratch: `...\scratchpad\levers` (stub.py, gate.py, mem.py, run.sh, logs) and `%TEMP%\lspprobe-levers` (removed). `enabledPlugins` and known marketplaces were identical before and after.

Marks: **[P]** probe on 2.1.357, **[P x.y.z]** probe on an older build, **[R]** read in binary, d.ts or changelog, **[D]** docs, **[O]** open.

## Short answer on a lock or cap

- One Python server per **session**, not per builder or worktree ([P 2.1.333, 2.1.345]; not re-proved with subagents on 2.1.357).
- It starts on the first matching edit, even in an agent without the `LSP` tool, and lives until the session ends.
- No engine cap on the number of servers or their memory was found.
- A heap cap (`NODE_OPTIONS`) makes pyright die, not slow down. A wrapper that refuses a slot is retried on every edit and harmless to the edits.

## 1. Agent file fields

- [R][D] Fields: `name`, `description`, `tools`, `disallowedTools`, `model`, `effort`, `permissionMode`, `mcpServers`, `hooks`, `maxTurns`, `autoCompactWindow`, `skills` (first 32), `initialPrompt`, `memory`, `background`, `omitClaudeMd`, `isolation` (`worktree`|`remote`), `color`, `experimental.cacheTtl` (`5m`|`1h`). d.ts `AgentSpec` lists the same minus `color`/`experimental`. The binary also has `observer*` names. Unknown keys are ignored; debug log says `does not recognize or apply` (2.1.296+).
- As a subagent: [P 2.1.332, partly again 2.1.346] `tools` is an exact allowlist; `disallowedTools` works beside it; `skills` preloads; inline `mcpServers` is that agent only (trusted folder), and all its tools appear whatever `tools` says; `hooks` that agent only (trusted folder); `model`, `effort`, `omitClaudeMd`, `isolation: worktree`, `maxTurns`, `memory` work; `permissionMode` inert under bypass; `background` no visible effect; `initialPrompt` not read.
- As the main session (`--agent`): `skills:` is **not** preloaded ([P 2.1.346]); `effort` was not applied ([P 2.1.354], project and plugin file alike); `omitClaudeMd` is ignored ([D][P 2.1.354]); `initialPrompt` applies there ([D]); `hooks`, `mcpServers` apply ([D]).
- [D] `permissionMode` is overridden when the lead is in bypass, acceptEdits or auto. Plugin agents ignore `hooks`, `mcpServers`, `permissionMode`, `initialPrompt` ([P 2.1.354]).
- Not used by the roster and possibly relevant: `autoCompactWindow`; `experimental.cacheTtl: 1h` (2.1.332 [R]: lifts the 180 s foreground Bash cap of async subagents, not re-checked); `memory` (adds Read, Write, Edit).

## 2. Language servers

- [D][P 2.1.345] Configured only by a plugin: `.lsp.json` or `lspServers` in plugin.json / marketplace entry. Fields: `command`, `extensionToLanguage`, `args`, `transport`, `env`, `initializationOptions`, `settings`, `workspaceFolder`, `startupTimeout`, `shutdownTimeout`, `requestTimeout` (60000), `restartOnCrash`, `maxRestarts`, `diagnostics` (default true; false keeps navigation). No user-settings server entry. `enabledPlugins` (any scope, `--settings` too) or `--plugin-dir` turns a plugin on.
- [P] (marketplace.json on disk) Python: `pyright-lsp@claude-plugins-official`: `pyright-langserver --stdio`, `.py .pyi`. PowerShell: not found; searched the two marketplaces with a catalogue on disk (claude-plugins-official, rotemgrinhut) by `lspServers`, name and description.
- [R] (d.ts) LSP operations: goToDefinition, findReferences, hover, documentSymbol, workspaceSymbol, goToImplementation, prepareCallHierarchy, incomingCalls, outgoingCalls. No diagnostics operation.
- [P] Diagnostics come back by themselves after Edit and Write, no LSP call needed: a `diagnostics` attachment after a following tool result (the server publishes asynchronously, so not on the Edit result itself).
- [P] **But only when Bash is in the tools.** Stub server, main thread only: tools `Read,Edit,Write` (with and without LSP, `--agent` or `--tools`): the server got didOpen/didSave and published, the engine never called `getLSPDiagnosticAttachments` (probes B, C, F). With `Bash` added, or all tools: delivered (A, D, E, G, H). An LSP call after the edit does not help without Bash (I: `Read,Edit,LSP`, documentSymbol called, nothing). PowerShell without Bash not tried. Whether a subagent is gated by its own tools or the session's: [O].

## 3. Language servers, subagents, worktrees, memory

Sharing and count
- [P 2.1.333 parent PIDs, 2.1.345] One server per (plugin, entry) per **session**, children of the session's `claude.exe`, shared by subagents. One root: the session cwd (or `workspaceFolder`). Worktree files are opened by absolute URI. So a lead with 3 or 4 builders holds one Python server; each further lead session on the PC holds its own.
- [O on 2.1.357] Not re-probed with subagents (no Agent tool).
- [P] A file under `<root>/.claude/worktrees/agent-x/` is accepted (LSP call, didChange, diagnostics), although the engine refuses LSP in Claude's own folders such as the scratchpad.
- [P] (own client) Real pyright resolved a worktree test file's `from support import ...` to the worktree's own `support.py`, not the root's.

Subagent access
- [P 2.1.332][D] Needs `LSP` in `tools` when `tools` is set. [R] changelog 2.1.280 fixed background subagents lacking LSP.
- Diagnostics after a subagent's edit: [O]. The 2.1.332 result (subagent got nothing, the main session got them) is **confounded**: that probe agent `p-diag` had `Read, Edit` only, no Bash (read from the old session transcripts), while the main session had Bash. Do not conclude that builders get nothing. Settling probe (needs the Agent tool; from a `%TEMP%` scratch repo): `claude -p --model sonnet --permission-mode dontAsk --allowedTools "Read,Agent,Edit(//c/<probe>/**)" --plugin-dir <stubplug> --agents '{"with":{"description":"w","prompt":"do the steps","model":"haiku","effort":"low","tools":["Read","Edit","Bash","LSP"]},"without":{"description":"n","prompt":"do the steps","model":"haiku","effort":"low","tools":["Read","Edit","LSP"]}}' --debug-file <log> "Spawn with, then without: read sample.py, append a line, read it twice, quote any STUBDIAG"`; read both subagent transcripts and the main one for `diagnostics` attachments.
- Per agent: no. A plugin is session-wide; agent files take no `lspServers` field (not in the field list). Per session kind: yes (a lead settings file's `enabledPlugins`, or `--plugin-dir`).

Start and stop
- [P] Starts on first use, not at session start: a Read alone started nothing; an Edit/Write of a matching file or an LSP call starts it.
- [P] **An agent without `LSP` still starts it** by editing (B, main thread). Withholding the LSP tool does not bound memory.
- [P 2.1.345, again here] Stops at session end (`shutdown`, `exit`), not when an agent ends. No idle shutdown ([P 2.1.345][R]: none found).

Memory (pyright 1.1.414, a copy of this repo's 40 tracked .py files, 27k lines; own LSP client, not Claude Code; node.exe working set; plus cmd.exe 9 MB). Two uncapped runs agreed within 40 MB.

| State | Working set | Peak so far |
|---|---|---|
| started, nothing open | 63 MB | 77 |
| 1 file open | 139 MB | 139 |
| all 40 root files open | 350 MB | 528 |
| + worktree 1 (40 copies) | 540 MB | 717 |
| + worktree 2 | 866 MB | 877 |
| + worktree 3 | 920-954 MB | 1097 |
| + worktree 4 | 1264-1274 MB | 1274 |

A heavy case: every file of every worktree opened once, no edits or reference searches, so neither a typical builder nor an upper bound. Pyright's default excludes `**/.*`, so unopened worktree copies are not indexed. How long Claude Code keeps documents open (2.1.345: it sends `didClose` on eviction, limit unknown) and whether removing a worktree frees anything: [O]. Engine-launched pyright's memory was not sampled.

Heap cap [P, own client, one run each, `NODE_OPTIONS=--max-old-space-size=N`]: N=512 reached about 500-545 MB and the server process ended while worktree 2's files were being opened; N=256 ended while the 40 root files were being opened. No plateau. The client only saw a broken pipe; out of memory is inferred. In Claude Code a dead server is respawned on the next request (2.1.345), so a low cap would give a crash loop.

Existing caps
- [R] Found none: no setting or env var (binary searched for `*_LSP_*`; only `ENABLE_LSP_TOOL`) and no per-PC count. Telemetry names an OOM kill inside a "tool cgroup" (Linux). The engine does cap diagnostic volume.
- [P 2.1.345] `maxRestarts` did not cap on-demand respawns.

Outside levers (lock)
- [P] Wrapper that **always refuses** (exit 1 at start): 2 edits, 1 LSP call, 1 edit gave 4 starts, one per use, no back-off and no give-up; all 3 edits succeeded; the LSP call returned `crashed with exit code 1`. Cost of a refusal: one short process per edit, and the session simply has no Python intelligence until a slot frees.
- [P] Wrapper that **waits** 20 s: the Edit returned in 28 ms; the queued documentSymbol and didOpen/didSave went through once it served.
- [P] Wrapper that waits 75 s: the LSP call failed with `is still starting. It did not answer within 60000ms. Try again later`; a second call gave the same; one wrapper process only (no second spawn). The session ended before 75 s, so whether it serves later: [O]. At session end the engine timed out stopping it after 1 s; no leftover process.
- So refusing is the simpler shape than queueing. A lock has to hold: a machine-wide count of live servers (one per session), held for the server's life (the whole session, no idle stop), released when the process dies. [O] The probe wrapper ran the stub in-process; a real wrapper that runs pyright as a child must pass stdio through and make sure the child dies with it on Windows. `command` must contain no spaces (`python` + `args`).
- "LSP tool to one agent at a time" does not work as a bound (see above).
- `diagnostics: false` stops injection, not the server.

MCP servers (the owner's condition names them too)
- [D] An inline `mcpServers` entry connects when its agent starts and disconnects "when the last agent using them finishes"; a string reference shares the session's connection. Session and plugin servers live once per session.
- [O] Whether several parallel copies of one agent share one inline server process or start one each. Memory of the roster's servers (Playwright with Edge) was not measured. A search for an engine cap on MCP processes or memory was not made.

## 4. Windows

- [P] pyright-lsp's command, launched by the engine by bare name from the npm install (`pyright-langserver` 1.1.414, `%LOCALAPPDATA%\Programs\node`), initialized; hover and one diagnostic worked. Needs `pyright-langserver` (and Node for the npm package) on the PATH `claude` starts with.
- [D] A missing binary shows `Executable not found in $PATH` in `/plugin` Errors and `LSP server <name> failed to start` in `--debug`. [R] 2.1.323 added a warning when a server can't start.
- [R] LSP recommendation: `~/.claude.json` here has `lspRecommendationDisabled: true`, so no dialog. [D] Otherwise it appears after an edit, once a session; five ignores disable it.
- Noise: `pyright` CLI on the copy (30 files; dot folders skipped): 1638 errors, 10 warnings, 1462 of them in `tests/test_install.py`; 33 errors outside `tests/`. Mostly `reportAttributeAccessIssue`. A `pyrightconfig.json` to quiet it was not probed.

## 5. Other levers per agent

- [P 2.1.332][D] Skills: a subagent sees the skill listing only with `Skill` in `tools` (roster: skill-writer). `skills:` preload works without it.
- MCP: [P 2.1.332] an agent with a `tools` list gets no session MCP tool it doesn't name; [P 2.1.333] server **instructions** still reach every subagent. An MCP server can be one agent's (inline `mcpServers`); a plugin cannot (session-wide); claude.ai connectors are session-level, only filterable by `tools` names (inferred). In the lead probe connectors are off (`[claudeai-mcp] Disabled via disableClaudeAiConnectors`).
- Hooks [D][P 2.1.346]: settings and plugin hooks fire inside subagents. Here: the user-level `marshell-hook.exe` on 11 events, the lead plugin's `gate.py` on `Bash|PowerShell|Monitor`, better-tui's mod hooks.
- [P 2.1.346] Preload a skill without the lead seeing it: no. `off`/`user-invocable-only`/`disable-model-invocation` also break preload; `name-only` leaves the name (non-plugin skills only); plugin skills ignore `skillOverrides`.
- [P 2.1.332][D] `omitClaudeMd: true` (live-checker, machine-checker, merger, test-runner) drops user, project and local CLAUDE.md together (global rules, gh rule, guard rule, subagent scope line, DevOps manifest rule, repo CLAUDE.md). Managed files still load.

## 6. Plain general-purpose agent in a lead session

- [P] Lead init (`claude -p` with `lead`'s arguments plus `--disallowedTools Agent`), 29 tools: Bash, PowerShell, Read, Write, Edit, NotebookEdit, Glob, Grep, Skill, ToolSearch, WebFetch, WebSearch, Workflow, Monitor, SendMessage, ListAgents, TaskStop, ScheduleWakeup, Cron*, Enter/ExitWorktree, PushNotification, RemoteTrigger, ReportFindings, SavePlugin, McpTaskCheck, `mcp__claude-code-remote__list_events`. MCP servers: 0. LSP servers: 0. 50 skills. Plugins: setup, lead, mattpocock-skills, better-tui and built-in `cc-plugin-*`. Agents listed: the 9 roster agents, claude-setup, claude, Explore, general-purpose, Plan, statusline-setup, web-fetch.
- [D] general-purpose: every subagent-available tool (removed: AskUserQuestion, CodeHost, EndConversation, Enter/ExitPlanMode, propose_skills, ScheduleWakeup, WaitForMcpServers, Workflow, Agent at depth limit; background agents get a smaller fixed set plus MCP), Skill tool with no preloads, inherits MCP tools, loads CLAUDE.md, inherits the lead's model. [O] its real list on 2.1.357 was not read from a spawned one.

## Also found

- [R] changelog 2.1.349: **Claude Platform** is a built-in plugin (`claude-platform@builtin`) on Pro, Max and Ultra in **interactive** terminal sessions; off switch in `/plugin`. It adds MCP server `plugin:claude-platform:docs`: the scout's own (lead-spawned) session had its instructions, and the `-p` lead probe had no MCP server. So "no MCP server starts with a session" (repo CLAUDE.md) does not hold interactively.

## Differences from older notes

- 2026-11-29 (and engine facts): "a subagent's diagnostics go to the lead, the builder gets nothing" is confounded by a missing Bash (section 3).
- 2026-12-21 (2.1.353) says diagnostics attach to the next LSP call: on 2.1.357 they attach with no LSP call. That probe's `--allowedTools` had no Bash, but allow rules do not remove Bash from the session's tools (inferred).
- No older note records the Bash condition.
- The binary's schema text still says `disallowedTools` is "Ignored if `tools` is set"; probes (2.1.332) and docs say otherwise.
- SIM 0038 attempt 1's "each worktree starts its own servers": superseded 2026-12-11, still superseded.

## Leftovers

Transcripts under `~/.claude/projects/C--Users-Home-Office-AppData-Local-Temp-lspprobe-levers` and one in the `C--dev-claude-setup` project (the lead-arguments probe).
