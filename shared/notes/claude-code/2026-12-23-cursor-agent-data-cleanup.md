# Cursor 3.32.10's "agent data cleanup": what it deletes, and what the 2026-12-23 scratch run did

Cursor 3.32.10 (not Claude Code; Claude Code 2.1.357 was the session's engine). Date 2026-12-23. Reading only: nothing was launched. Offsets are byte offsets in `%LOCALAPPDATA%\Programs\cursor\resources\app\`. For Doofess/better-tui#17.

## Answer
**The cleanup removed nothing of the owner's on 2026-12-23.** It deletes only old files inside `projects/*/agent-transcripts` and `projects/*/agent-tools`; no project folder had either.

## 1. The rule (read)
`extensions/cursor-agent-exec/dist/main.js`: constants at 8507349, walker `pe` at 8507449, entry `YD` at 9433485, per-project loop at 9433841.
```
const ae=2592e6,ce=864e5,le=[".txt",".json",".jsonl"],ue=["agent-transcripts","agent-tools"],de=100;
for(const u of l)if(u.isDirectory()){ ... for(const o of s){const s=join(projectsDir,u.name,o);
  try{if(!(await lstat(s)).isDirectory())continue}catch{continue}
  const l=await pe(s,t,r,n,"agent-tools"===o,c) ...
if(u.isDirectory()){if(!s){c=!1;continue}const e=await pe(...); ... if(!e.isEmpty){c=!1;continue} await rmdir(l)
else if(u.isFile()&&n.some(e=>u.name.endsWith(e))){ const e=await stat(l);
  Number.isFinite(e.mtimeMs)&&t-e.mtimeMs>r?(await rm(l,{force:!0}),a++):c=!1
```
- Walks each direct folder of the projects dir, then only its `agent-transcripts` and `agent-tools` (a real folder; a link is skipped by `lstat`).
- Deletes a file that ends in `.txt`, `.json` or `.jsonl` and whose mtime is more than 30 days old. Permanent (`rm`), no move.
- `agent-transcripts`: top-level files only, subfolders left. `agent-tools`: recursive, and emptied subfolders are removed.
- Never removes a project folder, `agent-transcripts` or `agent-tools` itself. Leaves `canvases`, `mcps`, `terminals`, `agent-notes`, any other extension and files directly in a project folder.
- A second identical copy: `extensions/cursor-agent-host/dist/4846.js` 74012, entry `je` in `9877.js` 51958, scheduled from `4978.js` 7636.

## 2. When (read)
- 30 s after the extension activates, then every 24 h (`Z=setTimeout(()=>{Q()},3e4),ee=setInterval(()=>{Q()},ce)`, main.js 10352522). No feature gate or version check at that call.
- First it creates `.agent-data-cleanup-<UTC date>` with flag `wx`; `EEXIST` returns at once. So at most one run per UTC day across all profiles sharing the folder. Old markers stay.
- The 10-10 marker's local time (10-11 00:39 +03) fits the UTC date.

## 3. Where, and `--user-data-dir` (read; the override not tried)
`main.js` 5918846: `projects dir = join(process.env.CURSOR_DATA_DIR?.trim() || join(homedir(), ".cursor"), "projects")`.
- `--user-data-dir` and `--extensions-dir` do not move it. That is why the marker landed in the real folder.
- `CURSOR_DATA_DIR` moves it. No `CURSOR_DATA_DIR` string in `out/main.js`; no command-line flag for it found. On Windows `homedir()` follows `USERPROFILE` (Node behaviour, not tried). The probes' `cleanEnv` stripped every `CURSOR*` variable (`vsc17\lib.mjs:13`).
- Other `~/.cursor` paths (argv.json, default extensions) come from the product's `dataFolderName`, not this variable.

## 4. Other writes and cleanups outside the user-data folder
Read, not exhaustive (I searched for a few names, not every `rm`):
- `~/.cursor/projects/<workspace slug>/{canvases,mcps,terminals}`: written per opened workspace (observed in the scout's snapshot: about 165 entries per scratch workspace).
- Stale MCP staging folders removed inside the current workspace's project folder (`cleanupStaleStagingDirs`, 9175401).
- `~/.cursor/.gitignore` ensured (managed block).
- Built-in skills sync into `~/.cursor/skills-cursor` with `.sync-manifest.json`. Its delete rules: **not read**.
- AI-code hashes older than 30 days deleted from the tracking db, on a 24 h timer (`out/main.js` about 2564815).
- Worktree cleanup (`cursor.worktreeCleanupIntervalHours`, `worktreeMaxCount`, `worktreesGlobalMaxSizeGb`); rule **not read**. `~/.cursor/worktrees` does not exist here.

## Disk today (observed by reading)
- No `agent-transcripts` or `agent-tools` folder anywhere under `~/.cursor`. The cleanup never removes those folders, and a removal by anything else would have changed the project folder's mtime.
- All four project folders and every folder inside them: mtime 2026-10-11, or 2026-11-30 under `empty-window`. A delete, add or rename of a child changes the parent's mtime, so nothing inside them was removed on 12-23.

| folder | files | cleanup would remove | verdict |
|---|---|---|---|
| `1791668596891` | 0 (`canvases`, `terminals`) | nothing | nothing was removed |
| `C-Users-HOMEOF-1-...-b98cbea0-...` | 147 (`canvases`, `mcps`), newest 10-11 | nothing (no walked subfolder) | nothing was removed |
| `c-dev-Airport` | 147 (`canvases`, `mcps`), newest 10-11 | nothing | nothing was removed |
| `empty-window` | 187 (`canvases`, `mcps`), newest 11-30 | nothing | nothing was removed |

- Under `~/.cursor`, `find -newermt "2026-12-23 00:00"` lists only `projects/` and the new marker. No file in `%APPDATA%\Cursor` is newer than that either.
- The scout's snapshot at 16:04 (`scratchpad\vsc17-cursor\out\cursorhome.before`, 1268 entries) against today: the only 165 entries gone are the scratch folder `...-vsc17-ws-cursor3-w`. No snapshot from before 15:38 was found.
- `projects/` mtime 16:16:03 is the lead session's `rm -r` of the scratch project folders (session 47b61659, 14:15:52Z and 14:16:02Z), not Cursor. The Cursor note of the same day says those 7 folders were "Not removed": they since were.

## Inferred
The 15:38:29 marker is the `cursor3` instance of `scratchpad\vsc17\stage4b.mjs` (launched about 15:37:50), about 30 s after start. Its user-data folder is gone, so no log confirms it.

## For later probes
A scratch Cursor writes into the real `~/.cursor/projects` and runs this cleanup on it. Set `CURSOR_DATA_DIR` to a scratch folder (read, not tried).
