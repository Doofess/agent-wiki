# Case pass for Doofess/better-tui#23 (Plan agent, 2026-12-23), condensed by the lead

Filed 2026-12-23 by lead `better-tui-lead-2ad4`: the first case pass on Doofess/better-tui#23 as the ticket's body stood that day, at `Doofess/better-tui@f153ee1`. The [design page](2026-12-23-vscode-live-check-design.md), part B, says how a reshaped rule would answer each case, and part E what a second pass corrected.

Short names: scout = .claude/agents/engine-scout.md; checker = .claude/agents/live-checker.md; skill = .claude/plugin/skills/live-check/SKILL.md; rules = CLAUDE.md; global = ~/.claude/CLAUDE.md; guard = .claude/hooks/git_guard.py; test = tests/roster.test.mjs; vsnote = round 1's VS Code note; cunote = the Cursor note. Numbers after a name are lines.

## Facts it checked on the PC
- F1. Round 1 kept the editor's workspace in the scratchpad; only the task's folder was C:\dev\better-tui (vsc17\stage3.mjs:8).
- F2. Both rounds added by hand --no-chrome, remoteControlAtStartup: false and CLAUDE_CODE_IDE_SKIP_AUTO_INSTALL=1 (vsc17\probe.mjs:36, vsc17-cursor\cl.mjs:8-10). The 2.1.357 binary holds the auto-install strings.
- F3. Both second rounds kept update.mode: none and extensions.autoUpdate: false (vsc17\lib2.mjs:15); vsc17-cursor\run.mjs:7 deletes only the telemetry key.
- F4. ~/.vscode/argv.json reads enable-crash-reporter: true, mtime 16:04.
- F5. A marker .agent-data-cleanup-2026-12-23 was created in ~/.cursor/projects at 15:38, the minute of round 1's Cursor launch; no note names it. (Lead: three older markers sit beside it; the owner's four folders still hold their files; a scout is reading what that cleanup removes.)
- F6. ~/.claude.json trusts C:/dev itself, so a plain folder under it is trusted; the scratchpad is not.
- F7. The scratch profiles are still on disk: 334 MB and 383 MB.
- F8. The owner's VS Code and Cursor settings hold no telemetry.* or update.* key.
- F9. 14 claude.exe ran, none from the scratchpad; no Code.exe or Cursor.exe.

## Open cases, most serious first
1. [clash: trust] Every interactive session stops at the trust dialog in an untrusted folder, hook of its own or not (cunote:43). scout:37 sends only a probe that needs trust to the repo root. Where does every interactive session run: the main checkout (which #23 reports as the fault), or where?
2. [clash: trust] May that folder be one under C:\dev\livecheck-scratch\<lead name>, trusted (F6) and not the repo? skill:139-141 gives it to a named lead, empties it whole, allows no other folder under C:\dev; the scout's brief names no lead, and scout:44 keeps its shell writes in the scratchpad.
3. [applies] Rule 1 says scratch profile, not scratch workspace. May the scout open the repository itself in the app when the probe needs the session's folder to be the workspace (cunote:25)? That puts the repo in the shared recent list, needs .vscode/tasks.json in the checkout (scout:29, rules:45), and runs the app's git there unseen (guard:42). Round 1 avoided it (F1).
4. [stuck, clash] How does an interactive session end, one parked at the trust dialog among them? scout:50 and rules:98 say never stop claude.exe; stopping the editor's main PID takes the session down too. A stop within 10 s of the first frame is a strike toward machine-wide fullscreenAutoDisabled (skill:38). Decides whether rules:98 stays true; test:297-298 allows the stop sentence once per file.
5. [partway] The scout is cut between first launch and last (budget stop, timeout, interrupt). The editor runs on, detached, a session inside, no after-report. No other agent may stop it (scout:50); no token as skill:133 has. Where are the PIDs and the before-record kept, who finishes, does a resumed scout reuse the first record?
6. [applies, who] #17's "Done when" asks for a live check of a light VS Code window at 4.5:1. capture.ps1 opens only Windows Terminal (skill:43); the live checker has no live-probe step and loads no CLAUDE.md (checker:10, rules:80); mod-dev can run a demo too (test:54). Who opens the editor for that check, and do the two rules bind that agent? In round 1 the scout took and measured pictures (vsnote:46-48), the checker's job by rules:13 and rules:74.
7. [clash] Rule 2 names two flags; "like a headless one" (scout:34) knows none of an interactive start's steps. Which of capture.ps1's protections does the session carry: --no-chrome (skill:17), remoteControlAtStartup: false (skill:18), the 15 s hold (skill:38)?
8. [clash] Claude Code in an editor's terminal installs its IDE extension unless a variable or setting stops it (F2). Rule 1 covers what the app writes, not what Claude Code writes into the app; scout:34 strips every CLAUDE_CODE_*, that variable included. Which wins? Where the install would land is not probed.
9. [clash] A plugin probe on the real config in a light window makes better-tui rewrite the user's ~/.claude/themes/better-tui-*.json, which redraws his sessions (skill:33). capture.ps1 saves and puts them back. scout:38 does not name them as leftovers, scout:44 forbids the write, scout:35 stops only for the user's settings. Save and put back, or stop?
10. [clash] The design bans an update setting, but both second rounds kept theirs (F3) and no note shows one changing a shared file. Without it a scratch instance may fetch and apply an update to the installed program, which every profile shares. Banned or required?
11. [stuck] argv.json follows the level of the profile started last (vsnote:70). "No telemetry setting" leaves it alone only where the owner sets none (true today, F8). Where he sets one, does the scout copy his value (vsnote:73)? Is telemetry sent by a default-level scratch instance (cunote:83) a reported effect?
12. [stuck] The recent list and per-project folders are written by any launch with a folder. Launch and report, or stop as scout:35 does; is there a write past which it stops (an update, sync)? scout:29 allows only the leftovers the live-probe step names; decides whether rules:78 ("changes nothing") stays true.
13. [stuck] What when the list cannot be found beforehand: a closed app, a file new in a version (vsnote:71), one seen only after (cunote:82, F5's marker)? Finding by reading only, or by a watched trial launch? How wide is the after-search; may an older note's list be reused?
14. [who, stuck] Who removes the per-project folders, the recent entries in a SQLite file and the scratch profiles (F7)? scout:49 names no app profile, scout:44 forbids a shell write under ~/.cursor, scout:38 gives the lead only plugin and marketplace repairs, global:27 makes scout notes information only.
15. [reversed] May the scout put a shared file back from its record, as capture.ps1 does for themes (skill:33), or only report? The app re-syncs the file itself (vsnote:70; F4), so a later put-back could overwrite what the owner's own app wrote since.
16. [partway] Round 1's first launch rewrote argv.json and five more followed (vsnote:70-71). Check after the first launch and stop on a change it did not expect? #23 says only "reports after the last".
17. [two] Two scouts, or two leads' scouts (global:13, rules:45), probe one app at once: each after-diff holds the other's changes, a fixed debugging port (vsnote:7) serves whoever binds first. One at a time by brief (as rules:74), or under the machine-wide lock of skill:102?
18. [two] The owner's own editor is running and writes the same shared files between before and after; the scratch instance's writes also reach his. Check first and wait, stop, or report the diff as not attributable?
19. [clash] Is the before-record a hash or a copy, and where kept? A copy of the app's shared storage can hold account data. scout:35 bans copying credentials but names only Claude's files; scout:39 redacts only notes and logs; other agents share the scratchpad (scout:44).
20. [applies] When the answer needs the app signed in (cunote:70-75): the owner's real profile, a sign-in to the scratch one, or a paste-in check for the owner, as round 2 did? scout:35-36 cover Claude's config only.
21. [applies] Which apps count beyond "(an editor, a browser)": wt started directly (its settings are the user's, skill:100-102), another terminal, the Claude desktop app (cunote:20), an app's CLI with no window, an app with no profile switch, an app Claude Code opens itself? rules:13 says "No browser".
22. [applies] Which sessions does rule 2 cover beyond "in such a window"? --init-only ran the probe's and the user's hooks in the untrusted scratch folder (cunote:42), so a hooks-only question may need no trusted folder. Also: a session in a window or pty the scout starts itself outside capture.ps1, and one the editor's own Claude extension starts, which takes no flags.
23. [clash] Rule 2 fixes dontAsk on a session that sends no prompt. capture.ps1 runs such a demo in bypass so the row shows the owner's mode label (skill:26-27, checker:31). Which holds for "what the user sees today" (vsnote:44), and may a brief override it? Decides whether rules:83 stays true.
24. [applies] May the brief give a slash command (/theme to pick Auto is #17's case) or keys (Shift+Tab leaves dontAsk)? capture.ps1 refuses all but /context and three keys, as no permission mode gates a command (skill:21, skill:23). Keys the owner types into a window that took the foreground also reach the session (skill:43).
25. [clash] A probe that sets a repo's branch uses a scratch repo (scout:61). A folder holding .git is a trust root of its own (skill:145, against scout:45), so never trusted for an interactive session; the trusted repos are real ones the scout may not change (scout:60). Stop and report the answer as unknown?
26. [clash] Does "you never accept trust for a folder" (scout:37) cover the editor's own Workspace Trust? Both rounds switched it off by flag (vsc17\lib.mjs:33), harmless on a scratch workspace but not under case 3.
27. [two] A session at the main checkout shares the project's transcript folder and ~/.claude.json entry with the lead's sessions (F9). An accepted leftover? scout:38 names the transcript, not where it lands.
28. [who] scout:56's 150 words name "a real-config probe's leftovers", and the real config is Claude's (scout:36). Does another app's before and after go in the report, the notes file, or both?
29. [stuck] The user's own SessionStart hook ran twice and what it records was not checked (cunote:81). Not among scout:38's leftovers. Who checks it?
30. [the change itself] (a) test pins nothing of the live-probe step (frontmatter 285-289, 291-307, heading 271; "promises, not wording", test:4), so "where it pins their neighbours" names no place. (b) devops-manifest.toml:146 lists where the roster was decided; global:36 asks for an update in the same commit; #23's criteria name no manifest.

## Dropped, with the line that settles each
- Who answers a trust prompt: nobody but the owner (scout:37, checker:30, skill:145).
- Stopping the owner's own editor or sessions: by PID only (scout:50, rules:98).
- The session's Agent tool, and its tool list when the brief gives a prompt: scout:34.
- A login for Claude in a scratch config: scout:35-36.
- Claude's own before and after, leftovers and repair: scout:38.
- Git in a scratch workspace: writes pass under the temp folder only (scout:61, guard:22-26, 794-796); the guard does not trip on an editor's git paths or VSCODE_GIT_* names (guard:74).
- Tokens a probe prints: scout:39.
- A demo through capture.ps1: its own records, put-back and stop (skill:33, 100-104, 131-135).
- Index-lock clashes with a lead's git writes: rules:49.
- A version raise: rules:39.
- Where notes go and who files them: scout:55, notes_guard.py:40.
