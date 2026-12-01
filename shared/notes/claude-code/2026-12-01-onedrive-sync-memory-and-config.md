# Syncing auto-memory and ~/.claude between two PCs (OneDrive)

Engine: claude 2.1.333 (installed; `claude --version`), 2026-12-01. Binary `C:\Users\Home Office\.local\bin\claude.exe`.

## 1. Auto-memory location
- **read**: setting `autoMemoryDirectory` (schema text: "Custom directory path for auto-memory storage. Supports ~/ ... Ignored if set in projectSettings (checked-in .claude/settings.json) for security. When unset, defaults to ~/.claude/projects/<sanitized-cwd>/memory/"). Sources checked, in order: policy, flag, local, project (not trusted), user. Also env `CLAUDE_COWORK_MEMORY_PATH_OVERRIDE` and `CLAUDE_CODE_REMOTE_MEMORY_DIR` (internal host vars).
- **observed**: `--settings set.json` with `{"autoMemoryDirectory": "<scratch>\\target"}`, dontAsk, Write allowed: memory (MEMORY.md + topic file) written straight into target; nothing created under `~/.claude/projects/<key>/memory`. A user-level `settings.json` value is the same key (not probed at user scope; read only). One value = one folder for every project, so projects share one memory dir unless set per project in `.claude/settings.local.json`.
- **Junction** `projects/<key>/memory` -> scratch target:
  - bypassPermissions: **observed** works: files land in the target, junction survives, a second session reads them.
  - dontAsk, Write allowed only as `Write`: **observed** writes were refused (the path resolves outside the memory dir, so the memory auto-allow no longer applies; default mode would likely prompt - not probed, `-p` cannot prompt).
  - First attempt: junction made with a mixed-slash target path (`...scratchpad/memsync\target`); at startup the log says `memory index backfill: ENOENT scandir ...memory\`, and afterwards `memory` was a real directory, target empty. Cause unconfirmed; use a clean backslash target.
  - Folder junction under `projects/<key>/` itself not probed.

## 2. Project key
- **read** from binary: `key = cwdPath.replace(/[^a-zA-Z0-9]/g, "-")`; if longer than 200, first 200 chars + "-" + base36 hash. Override env `CLAUDE_CODE_PROJECT_DIR_NAME` (must match `^[A-Za-z0-9_-]{1,64}$`; honoured only when CLAUDE_CONFIG_DIR or the host var is set).
- **observed**: run from `<repo>/sub` of a git repo: memory dir was `projects/<key of repo ROOT>/memory`, not of sub. So the git root (not cwd) gives the key; a probe in a non-git folder used the folder.
- No user name, no hash for normal paths. `C:\dev\claude-setup` gives `C--dev-claude-setup` on any PC whatever the user folder is called. Only the `projects/` parent moves with the user profile.

## 3. Other ~/.claude state (docs code.claude.com/docs/en/claude-directory, read; local listing)
- Worth sharing (authored): `keybindings.json` (hot-reloaded), `settings.json` (template-installed here; local differences in `settings.json.doctor-backup*` are junk), `themes/`, `agents/`, `skills/`, `rules/`, `output-styles/`, `workflows/`, `CLAUDE.md`, `agent-memory/` (subagent `memory: user`; docs list it among "state files to keep").
- Personal history, shareable only with care: `projects/<key>/<session>.jsonl` transcripts (+ subagents/, tool-results/; swept after `cleanupPeriodDays`, default 30), `history.jsonl` (append-only, 4.5 MB here; two PCs writing it conflict), `file-history/`, `plans/`, `tasks/` (todo lists), `paste-cache/`, `stats-cache.json`. All plaintext. Session ids are uuids; transcripts hold absolute PC paths.
- Per-machine by design: `.credentials.json` (keep off OneDrive), `~/.claude.json` (outside ~/.claude: trust, MCP, per-project entries with absolute paths; `backups/` holds its copies), `plugins/` (installed_plugins.json, cache, marketplaces), `claude-setup-state.json`, `sessions/` (one file per running session, concurrency/crash detection), `session-env/`, `shell-snapshots/`, `daemon/`, `jobs/` (background session state), `debug/`, `cache/`, `ide/`, `policy-limits*`, `remote-settings.json`, `mcp-needs-auth-cache.json`, `gh-pr-status-cache.json`, `statusline-*`, `statusbar-overflow/`, `dev-mods/`, `__pycache__/`.

## 4. Relocating
- **read**: `CLAUDE_CONFIG_DIR` (must be absolute; "empty or relative" is warned) moves everything the docs list under `~/.claude` and also `~/.claude.json` into it. Engine blocks tools from writing to its jobs/, daemon/, shell-snapshots/, session-env/, state/deleted-transcripts, daemon.json (even via links). Settings `env` can set it ("honored").
- Moving the whole dir into OneDrive: **read/inference, not probed**: `.credentials.json` would sync (secret, and the other PC's login is shared/overwritten); `sessions/`, `daemon/`, `jobs/`, `session-env/` are live per-process state and would be sync-conflicted or seen as other PC's sessions; history.jsonl and transcripts are append/rewrite hot files that OneDrive will fork (`-PCNAME` copies); `plugins/` holds absolute paths, git clones and symlinks. No database or lock file named in the binary for the config dir was found (searched sqlite, lockfile near config text; the one hit was binary noise). Per-folder sync (autoMemoryDirectory, keybindings, agents) is the sane route.

## Cleanup
Probe junction and project folders removed from `~/.claude/projects` (3 `*memsync*` keys). Scratch in the scratchpad `memsync/` folder.

## Follow-up: autoMemoryDirectory scope (2.1.333, 2026-12-01)
Probe: scratch `CLAUDE_CONFIG_DIR` (its `settings.json` = user level; a copy of the credentials file was placed there for auth and deleted after), two scratch projects a and b, dontAsk, haiku. Script: scratchpad `memsync-run3.ps1`.
- **User level honoured: observed.** Config-dir `settings.json` `{autoMemoryDirectory: <tgtU>}`: both projects wrote `pa.md`, `pb.md` and one `MEMORY.md` into the same `tgtU`. **No per-project subfolder**; the value is used as is (read: `Gp()` normalises, appends a separator, nothing else).
- **Local level honoured: observed.** `b/.claude/settings.local.json` pointed b at `tgtL`; it won over the user value.
- **Placeholders: none (read).** `Gp()` expands only a leading `~/` or `~\` (to the home folder, rejecting `..` escapes). It requires an absolute path of 3+ chars, not a drive root, no NUL. No env vars, no project name/key. Observed: `%USERPROFILE%\x\${PROJECT}` was not absolute, so ignored and the default `<config>/projects/<key>/memory` was used (no literal folder created). An absolute path containing `%VAR%` was not probed.
- **Levels and precedence (read, `fC()`):** policy (managed) > flag (`--settings`) > local > project > user. Project and local values are read only when the folder counts as trusted; the schema says project `.claude/settings.json` is ignored "for security" and the engine's launch-folder filter lists the key. Project level not probed; local observed. Managed not probed.
- Consequence: per-project separation needs a different value per project (local settings), or one shared folder with a shared MEMORY.md.
