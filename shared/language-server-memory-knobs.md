# Language server memory knobs (checked 2026-12-11)

On 2026-12-11 the claude-setup lead checked an outside comment on [Doofess/claude-setup#232](https://github.com/Doofess/claude-setup/issues/232) from `sanjay-senthilkumar01`, who is not the repo's owner. The comment proposed capping each language server's memory through a local LSP plugin. Two checks ran that day. An `engine-scout` probe on Claude Code 2.1.345 ([notes](notes/claude-code/2026-12-11-lsp-config-fields-and-behaviour.md); also [engine facts](claude-code-engine-facts.md)) checked the engine side. A general-purpose web research agent read the servers' own source and docs for the server side; its report was not kept as a file, so the links below are its sources. Related: [sim 0038](../sim/0038-parallel-builders-language-servers-exhaust-memory.md).

## Engine side (2.1.345, probed 2026-12-11)
- A plugin's LSP entry passes `initializationOptions` to `initialize` unchanged. `env` sets variables in the server process, and `GOMEMLIMIT` was read back. `settings` arrives through `didChangeConfiguration` and `workspace/configuration`.
- When two plugins map the same extension, the first plugin loaded wins, and the loser never starts (a WARN in the debug log). An invalid `.lsp.json` is logged as an ERROR in the debug log, and one bad entry drops the whole file.
- After each Edit or Write the client sends `didChange` and then `didSave`.
- There is one server per entry per session, with one root: the session's cwd, or `workspaceFolder`. Files in other worktrees are opened by absolute URI, and `didChangeWorkspaceFolders` is never sent. This supersedes the 2026-12-06 claim in #232's body and sim 0038 that each worktree starts its own servers. The memory scales instead with how many worktrees' projects the one server holds at a time.
- There is no idle shutdown in the engine. A crashed server respawns on the next request, and `maxRestarts: 2` did not stop five respawns.

## Server side (sources as of 2026-12-11)
- **typescript-language-server v6.1.0:**
  - `maxTsServerMemory` is real: it passes `--max-old-space-size` to each tsserver process ([configuration.md](https://github.com/typescript-language-server/typescript-language-server/blob/v6.1.0/docs/configuration.md), [serverProcess.ts](https://github.com/typescript-language-server/typescript-language-server/blob/v6.1.0/src/tsServer/serverProcess.ts)).
  - Since v6.0.1, the whole language server exits when tsserver dies; the wrapper does not restart it ([lsp-server.ts](https://github.com/typescript-language-server/typescript-language-server/blob/v6.1.0/src/lsp-server.ts)).
  - It drives only Node tsserver (TypeScript 6 and older), not TypeScript 7's native `tsc --lsp`.
- **TypeScript 7 native (`tsc --lsp`, stable 7.0.2, source on `microsoft/TypeScript` main):**
  - There is no memory init option or flag ([generate.mts](https://github.com/microsoft/TypeScript/blob/main/tools/scripts/lsp/generate.mts), [lsp.go](https://github.com/microsoft/TypeScript/blob/main/tsc/cmd/tsc/lsp.go)).
  - `GOMEMLIMIT` applies: Microsoft's VS Code client sets it for `js/ts.server.goMemLimit` ([client.ts](https://github.com/microsoft/TypeScript/blob/main/packages/vscode-typescript/src/client.ts)). It is a soft limit, so GC works harder (up to about 2× slower), memory can still exceed it, and there is no crash ([Go GC guide](https://tip.golang.org/doc/gc-guide)).
  - The server keeps one project per tsconfig in use and releases a project once its files close ([projectcollectionbuilder.go](https://github.com/microsoft/TypeScript/blob/main/tsc/internal/project/projectcollectionbuilder.go)).
  - Agent tools that leave files open keep projects loaded: 50 files across 5 projects reached 9.8 GB ([typescript-go#2780](https://github.com/microsoft/typescript-go/issues/2780#issuecomment-3931052114)). Claude Code 2.1.345 does send `didClose` for evicted documents; the eviction size is unknown.
- **rust-analyzer 2026-12-07** ([configuration_generated.md](https://github.com/rust-lang/rust-analyzer/blob/2026-12-07/docs/book/src/configuration_generated.md)):
  - `cachePriming.enable: false` lowers memory at load and while idle, not a peak driven by symbol or reference queries.
  - `checkOnSave` is a boolean and also runs once at startup. Turning it off saves the cargo and rustc child processes, not rust-analyzer's own memory.
  - `numThreads` is a CPU setting.
  - `lru.capacity` is accepted but does nothing: its code is commented out ([ide-db lib.rs](https://github.com/rust-lang/rust-analyzer/blob/2026-12-07/crates/ide-db/src/lib.rs)).
  - `procMacro.enable` and `cargo.buildScripts.enable` set to false save real memory at an accuracy cost.
  - `files.exclude` keeps paths, such as nested `.claude/worktrees/`, out of the file store; by default only `.git` and `target` are excluded.
  - One instance holds one merged crate graph, so identical crates are stored once.

## Verdict on the comment (lead, 2026-12-11)
- **Holds:**
  - The local-plugin mechanism, and the need to turn the official plugin off.
  - That `checkOnSave` matters.
  - `cachePriming` as a modest saving.
  - The advice to measure peak memory before loosening a cap.
- **Does not hold:**
  - `maxTsServerMemory` cannot reach a native `tsc --lsp`, and on the Node path a hit cap stops the server instead of restarting it.
  - `maxRestarts` did not bound respawns.
  - `lru.capacity` does nothing.
  - `numThreads` saves CPU, not memory.
  - An invalid file is logged, not quiet.
- **Not in the comment:** `GOMEMLIMIT` through `env` is the native TypeScript server's equivalent, and `files.exclude` for nested worktrees is a candidate for rust-analyzer. Neither has been measured.

- 2026-12-23, pyright 1.1.414 on `Doofess/claude-setup`'s 40 Python files (27k lines), driven by a scout's own client, not by Claude Code: 63 MB idle, 139 MB with one file open, 350 MB with all open (peak 528), about 1.27 GB with four worktree copies also open. `NODE_OPTIONS=--max-old-space-size` at 512 and 256 ended the server process instead of slowing it. With a stub server in Claude Code 2.1.357: a wrapper that refuses to start is started again on each edit and each `LSP` call and the edits succeed; one that waits past 60 s makes `LSP` calls fail. Note: [2026-12-23-roster-levers-and-lsp-memory-2.1.357.md](notes/claude-code/2026-12-23-roster-levers-and-lsp-memory-2.1.357.md); the research it was for: [roster capability research](../claude-setup/2026-12-23-roster-capability-research.md).
