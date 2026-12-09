# 2026-12-09 current directory: the implement-spec run of #400, session 3

Continues [session 2](2026-12-08-current-directory-implement-spec-2.md). Source: the lead session of 2026-12-09 in the worktree `.claude/worktrees/current-directory-400` (integration tip `Doofess/marshell@cd3903d0` at start).

## The owner's rulings on session 2's four questions (2026-12-09)
- #409 ruling 1 (Doofess/marshell issuecomment-7547648179): the ssh destination is shown as typed, from the command line in ssh's own precedence. Marshell never runs `ssh -G` and never reads an ssh config file. This drops #409's `-G` and `Match exec` criterion parts and the earlier ruling B (the system-wide config scan). Why: each review round found another place where Marshell's copy of ssh's config reading disagreed with ssh, the same pattern as #406's typed-line parser. Supersedes session 2's "#409: … the system-wide ssh config is scanned too".
- #409 ruling 2: the one-watcher-pass lag before a directory report applies is accepted. It goes in the PR as a known limit against story 15's "as soon as".
- #408 ruling 3 (issuecomment-7547648720): in WSL, Marshell names the three supported harnesses with their mark and colour. Grok Build and Copilot CLI, which run Claude Code's hooks, must never be named Claude Code; where they can't be named, they keep WSL's mark. The way chosen: the distro hook command adds `GROK_HOOK_EVENT` and `COPILOT_CLI` to `WSLENV`. This is a config write through the config service, and an existing setup shows partial until it is set up again. It needs a live check. Naming recognised harnesses more broadly in WSL is research, #432.
- #408 ruling 4: approval cards from a typed `wsl` in a PowerShell tab stay refused. #238 (6aa-2b) replaces the cards anyway.

## Work started this session
- #409 fix round 2, a fresh core-builder fast-forwarded from `worktree-agent-a01a3896626b520e5@27342fd0`.
- #408 fix round 3, a fresh adapters-builder fast-forwarded from `worktree-agent-a28ef687cbbc0fc7a@64c8936a`.

## Research merged
- Session end order on a conversation switch (`Doofess/marshell@51e81ba5`, note `docs/research/2026-12-09-session-end-order.md`, read not run). Claude Code's `/resume` and `/clear` send the old session's end before the new start; `/compact` sends a start only. Codex CLI's `/new`, `/clear` and `/resume` don't end the old thread, so a new Codex session looks nested. Antigravity has no end event. This goes to the #423 brief, and to the owner if it needs a ruling.

## Outside study (private; never cited in Marshell's repo)
- 2026-12-09: on the owner's request, a general-purpose agent read herdr-app at `68723d07` and herdr-core at `8519dde1` (both Apache-2.0) for their ssh handling. They do almost nothing with an ssh typed in a terminal: they show an SSH icon only. Their remote work runs their own core on the far host over `ssh -T`. On Windows they pick the newest direct child of the shell, and their own code admits it can't tell a shell from its jobs, which is the same weakness as #409's Important 2. They pass the destination as typed, which agrees with ruling 1. Ideas noted for later: restart in the last folder, an opt-in resume escape, reconnect backoff, and remote links never opened locally. The full notes were in the session scratchpad (`study-ssh/notes.md`), which is not durable.

## Owner's ruling, 2026-12-09: a new conversation ends the old one
- A harness that starts a new conversation in a tab whose last one hasn't ended ends the old one, and the new one becomes the tab's. This covers Codex's `/new`, `/clear` and `/resume`. Carried by #423, and recorded on that issue.
- The same day, for Session History (recorded on #423): if Codex keeps each conversation separate and Marshell can read that, History shows two conversations. Otherwise it shows one conversation with a line where the new one began, and Resume picks the latest part. The History work goes with #431, the spec's other Session History ticket. A scout is checking how Codex stores them.
- #422 ruling (recorded on #422): a hook's name holds through the watcher's first reading of the program the shell started (`bun`, `deno`, `node`). Raised by #408's round-4 reviewer.

## #408 round 4
- Review of `2ecc089b` found a Critical: distro hook entries had a bare `/bin/sh` command with the rest in `args`. Grok Build ignores `args`, so `sh` ran the hook's JSON payload as a script, and `$(…)` in prompts or file content ran before Grok's permission prompt (reproduced). Fix: one self-contained shell string per entry. A fresh adapters-builder took fix round 4 from `2ecc089b`.
- Codex conversation split (note `docs/research/2026-12-09-codex-conversation-split.md`, read from Codex `rust-v0.175.0` source): `/new` and `/clear` get a new thread id and rollout file, and `/resume` reopens the target's own. Marshell's recorder keys on `(agent, session_id)`, so History already shows two rows. Under the owner's ruling, History needs no new work. Recorded on #423.

## #409 round 2 landed on the builder's branch
- A fresh core-builder at `worktree-agent-a5127addbc088dfad@3bf03615` built ruling 1: the destination as typed, first-wins `-l`, `-p`, `user@`, `ssh://` and `-o`, and no `-G` or config reads. An ssh on another console is ignored, through undocumented `NtQueryInformationProcess` class 49. Reviewer round 3 started.
- Owner's ruling, 2026-12-09 (recorded on #409): a background `ssh box &` in Git Bash or zsh on the tab's own console still takes over the tab. Known limit for the PR.
- Superseded the same day: the owner pasted a second opinion from a claude.ai chat. A stopped background ssh stays alive; `-f` and ControlPersist background themselves; the suggested remedy was a nonce in OSC 133 prompt markers, as VS Code does. The owner chose the nonce (recorded on #409). A scout is researching the cleanest design on `research-prompt-marker-nonce`. It becomes its own core ticket after #409, blocking #411 and #413. The open questions are whether a "Not an ssh session" escape is wanted (the lead recommends no) and whether to file a per-command-state slice (the lead recommends yes, after #400).

## #408 round 4 fix
- Fresh adapters-builder `worktree-agent-a0d205cf41c4cbc6c@3789f3a6`: each distro entry is one `/bin/sh -c '<script>' '<bridge>' <role> …` with no args. Reviewer round 5 started.

## #408 merged
- Review round 5 passed `3789f3a6` (probe: hostile bridge paths, payloads and `WSLENV` all inert). Merged as `Doofess/marshell@18587cdc`. Left for the live check: whether Grok Build runs a spaced `command` through a shell or splits it (either way stdin is never a script).
- #431 started (fresh adapters-builder).

## Setup change, 2026-12-09 (owner's request)
- The owner turned on a GitHub plugin in Claude Desktop and wants it kept out of the CLI. The lead set `disableClaudeAiConnectors: true` and `syncClaudeAiPlugins: false` in `~/.claude/settings.json` on this PC. The project already had both (`.claude/settings.json` and `settings.local.json`). Not yet in claude-setup's template, so the laptop lacks it.

## Nonce research (2026-12-09)
- Scout note `docs/research/2026-12-09-prompt-marker-nonce.md` (branch `research-prompt-marker-nonce@f0ab129a`, being merged). It recommends a per-tab nonce in `MARSHELL_NONCE` (plus `WSLENV`), which the script reads and then clears. Attested OSC 633 marks in VS Code's positional form (`A;<nonce>`, `C`, `D`, `E`, `P;Cwd=`); 633 rather than 133 because recordings strip 633. Local state comes only from attested marks. Rule: an ssh is in front when an interactive ssh is alive and the local shell is not at an attested prompt. #411 types only at an attested prompt. Limits: local same-user code can forge marks; a WSL child can read the nonce from `/proc/<ppid>/environ`; a builtin loop beside a background ssh; cmd gets none; Windows 10 before 22000 may echo it. Unproven: Ctrl+Z/`fg` under ConPTY, and zsh and fish.
- Process: the scout copied upstream sources to `AppData\Local\Temp\scoutnonce\`, outside its sanctioned scratch folder. Cleanup was left to the owner.
- The owner set up a claude.ai Claude Project connected to the repo for hard-problem research. Its first test is the same question (sent with `/send-to-project`), so the two answers can be compared.

## Rulings on the nonce design, and new issues (2026-12-09)
- The owner answered "recommended" to all of these:
  - adopt the review's amendments (a)–(d);
  - close the WSL `/proc/environ` leak with an fd hand-off, or list it as a known limit;
  - leave out the creation-time refinement;
  - leave the ssh typed inside WSL unseen (#432);
  - commit the review note with the owner's name removed;
  - no "Not an ssh session" action;
  - file the per-command-state slice;
  - add the plugin block to claude-setup's template.
- The review note is merged as `Doofess/marshell@acf5462e`.
- #434 is filed (Core: nonce prompt marks), a sub-issue of #400, blocked by #409 and blocking #411 and #413. The advisor caught two draft gaps: the drop rule must spare the harness end mark `633;P;MarshellEnd`, and `P;Cwd` must use the strict OSC 7 decoder.
- #411's gate now has the three conditions. #433 is the per-command-state slice, outside the spec.
- The owner's Claude Project gets #432 (WSL foreground program) as a cold, independent test. A scout studies the same question on `research-wsl-foreground`.
- #409 round 3 merged #408 with conflicts in `registry.rs` and `foreground.rs`. Reviewer round 4 checks the resolution and a flaky `console_host_tells_a_process_on_another_console`.

## #432 WSL foreground program (2026-12-09)
- The Project's cold test and a scout reached the same design independently: a pid report, then reading `/proc` over the `\\wsl.localhost` share. The scout proved the share serves procfs text, at about 4 ms a read. The Project added the `children` walk and a per-pass deadline. The scout's security rule was taken: the distro name comes from the profile, never from the shell. Both notes are being merged into `current-directory-400`.
- Owner's rulings (on #432):
  - the deciding live check runs when convenient, or in #400's live check;
  - the reading beats a hook in WSL;
  - the shutdown race is a known limit;
  - #432 is its own slice after #400, including the WSL ssh row.
- claude-setup PR #245 adds `disableClaudeAiConnectors`, `syncClaudeAiPlugins` and `syncClaudeAiSkills` to the template. The pre-merge review is running. The PC's `~/.claude/settings.json` has all three.

## Approval cards and the DevOps manifest (2026-12-09)
- The lead proposed an "unknown" card state (#435). The owner reminded the lead that #238 removes the approval cards (Needs you / Done only). #435 was closed, and #431 keeps only the security fix (comment on #431). Saved to auto-memory.
- The owner asked for a "DevOps manifest" of features: #436 (Marshell; research the industry-standard format first; a slice after #400; workflow touchpoints accepted). It is also a global rule of work: claude-setup#246. SIM [0044](../sim/0044-a-features-lifecycle-lives-only-in-an-issue.md). The project guard refused a direct edit of `~/.claude/CLAUDE.md`, so the rule lands through claude-setup's install.
- #409 passed review round 4 and is being merged. To fix before the PR: a pid-reuse flake in `proctree.rs:458-461` (the ping test), and `tests/permissions.rs:158` timing out once on the integration branch.

## Handoff (2026-12-09)
- Merged: #409 as `4a01b3e7`, #431 as `443283fb` (tip). #437 is filed: transcript links in three core files, from #431's sweep.
- The handoff comment on #400 is issuecomment-7551773300. It holds the frontier (#420, #422, #410, #434, #437, #424 ready), the notes for briefs, the fixes before the PR, the live-check list and the known limits.
- claude-setup PR #245 is in pre-merge round 2. The open question for the owner is whether to keep `disableClaudeAiConnectors` global: it also turns off Claude in Chrome's tab reading and the `/schedule` connector setup. The lead recommends dropping it from the template and from the PC's settings, and keeping the plugins and skills switches.

## Session close (2026-12-09)
- The owner ruled that `disableClaudeAiConnectors` leaves the claude-setup template and their global settings. Only `syncClaudeAiPlugins` and `syncClaudeAiSkills` stay global, and claude-setup's own project settings keep connectors off. The edits were made first by another session (`fcfa4a5`, its origin unclear), then kept.
- claude-setup PR #245: rounds 1–4 are recorded (pending). Head `34049a97` was handed to the claude-setup lead session for round 5, the merge and the install.
- claude-setup#246 (the DevOps manifest rule) merged as PR #247 (`f5ac1b7`) and is installed on the desktop PC.
- Claude Code 2.1.340's description of the sync settings: only false is honoured; they are not read from a project's `.claude/settings.json`; at user level, synced items move to `.trash` at the next launch.
