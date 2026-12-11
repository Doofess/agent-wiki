# LSP server entries: fields and behaviour (claude-setup#232 comment checked)

Engine 2.1.345, 2026-12-11. Probe: two scratch plugins (`--plugin-dir`) with a stub Python LSP server logging every JSON-RPC message, run `claude -p --model haiku` in dontAsk with Read,Edit,Write,LSP,ToolSearch. Probe files: scratchpad `lsp-probe/` (stub.py, logA.txt, debug*.log). A probe folder under the scratchpad or `~/.claude` is refused for LSP ("language servers don't open files in Claude's own folders"), so the project lived in `%TEMP%\lspprobe-x` (removed after).

## 1. Fields accepted (observed + read)
- Read (binary schema descriptions, offset ~108308944): command, args, transport, env, initializationOptions, settings, extensionToLanguage, workspaceFolder, startupTimeout, shutdownTimeout, maxRestarts, restartOnCrash, requestTimeout (default 60000), and a boolean to push publishDiagnostics into context (default true). All seven the commenter named exist.
- Observed: `initializationOptions` reaches `initialize` unchanged (`{"cap":{"mem":3072},"x":[1,2]}` arrived as sent). With none set the server gets `{}`.
- Observed: `settings` -> `workspace/didChangeConfiguration {"settings":{...}}` right after `initialized`, and the server's `workspace/configuration` request is answered from it (`[{"k":"v"}]`; `[null]` with no settings). Client advertises `workspace.configuration` true only when `settings` is set.
- Observed: `env` is set in the server process (PROBE_ENV, GOMEMLIMIT read back by the stub). So Q6: yes, `GOMEMLIMIT`/`NODE_OPTIONS` work.
- Observed: `workspaceFolder` sets the server's cwd, rootUri, rootPath and workspaceFolders to that folder (without it: session cwd).
- Observed: `command` with a space is rejected ("Command should not contain spaces. Use args array"); `extensionToLanguage` must have one mapping.
- `restartOnCrash` / `maxRestarts` / `startupTimeout` exist (see 5); not all semantics proven.

## 2. Same extension, two plugins (observed)
- First wins, and the loser is never started. Debug log WARN: `LSP: extension .zzz already handled by "plugin:lsp-b:zzz-b"; "plugin:lsp-a:zzz-a" will not be used for .zzz files`.
- Order = plugin load order. With `--plugin-dir pa --plugin-dir pb` A won; with `pb pa` B won. For installed plugins the order was not probed (read: presumably the enabled-plugin list order); the commenter is right in effect, and disabling the official one is not needed to *predict* the winner but is the safe way.
- Servers start lazily (on first file use), not at session start.

## 3. Invalid `.lsp.json` (observed, partly)
- Not silent in the debug log: `[ERROR] LSP config validation failed for .lsp.json in plugin lsp-c: bad.command: Command should not contain spaces...`, then `Total LSP servers loaded: 0`. In `-p` the model just sees no LSP tool; nothing on stdout.
- One bad entry drops the whole file: a `.lsp.json` with a good entry and a bad one loaded 0 servers (the good one never ran).
- Read: start failures (missing binary, timeout) have text pointing at "the Errors tab in /plugin". Whether the validation error shows in that tab was not probed (interactive UI).

## 4. didSave (observed)
- Initialize advertises `textDocument.synchronization.didSave: true`.
- After an Edit: `textDocument/didChange` (full text, version 2) then `textDocument/didSave` (no text). Before it, `didOpen` happens on the first LSP tool call on the file, or earlier on edit. So rust-analyzer's `checkOnSave` is triggered by every Edit/Write. `willSave` is false.
- (Not probed: whether a file never opened gets didOpen+didChange+didSave on a first Write.)

## 5. Worktrees, one server (observed) and lifecycle
- One server per (plugin, entry) per session, one root: the session cwd (`workspaceFolders` = that one folder). The client advertises `workspace.workspaceFolders: false`, so no `didChangeWorkspaceFolders`. Files in any other folder are simply `didOpen`ed with their absolute URI (tested a sibling folder outside the root: worked, no refusal in -p). So N worktrees = one rust-analyzer/tsserver with one root, plus out-of-root files; no new server per root.
- Read: strings `rootMovedNotice`, "started somewhere other than the session's current folder ... start with --add-dir", "Failed to report that an LSP server root moved" show an advisory/notify path when the root changes; not probed.
- Shutdown: `shutdown` + `exit` at session end (observed). No idle shutdown found: searched the binary for idle/LSP combos; none.
- Crash (observed): server exit code 3 mid-request -> the request fails with "Pending response rejected since connection got disposed"; the next request starts a fresh process. With `maxRestarts: 2` and `restartOnCrash: true`, five consecutive crashing requests produced five server starts; no give-up seen. So `maxRestarts` did not cap this on-demand respawn path. Strings exist for `Max restart attempts (` and `exceeded max crash recovery attempts`, probably the startup/timeout path; not reached.
- Read: telemetry names `lsp_server_oom_killed_tool_cgroup`, `lsp_server_crashed`, `lsp_server_start_timed_out`. The engine does not itself cap memory.

## Verdict on the comment
- `initializationOptions`, `env`, `settings`, `workspaceFolder` work as claimed; `maxTsServerMemory`/rust-analyzer keys are server-side, not checked here.
- "First registered wins": right (load order), and the loser is logged WARN.
- "Invalid .lsp.json is skipped quietly": skipped, with an ERROR in the debug log; Errors-tab display unproven; and one bad entry drops the whole file.
- `checkOnSave: false` is meaningful: the client does send didSave after each Edit.
- `maxRestarts: 3` as a loop guard: not shown to work for crash-on-request; do not rely on it.
- The comment's memory numbers (3072, 64) were never measured; unchanged.

Not found/unknown: installed-plugin ordering; Errors tab content; Windows memory effect of any cap.
