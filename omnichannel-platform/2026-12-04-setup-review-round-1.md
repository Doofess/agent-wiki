# 2026-12-04 omnichannel-platform setup-review round 1

Round 1 of `/setup-review` on omnichannel-platform, run by the lead at Doofess/omnichannel-platform@8b6388a6 (the `agent-rollout` worktree, equal to `main`). Workflow run `wf_ed12cc22-80b`, 19 agents, about 1.77M subagent tokens, 23 minutes. Report (not kept in the wiki, OS temp): `setup-review-agent-rollout-round-1-20261204-121255.md`. Earlier history: [the rollout page](2026-12-01-agent-workflow-rollout.md).

## Result

- 59 raised, 48 confirmed (9 important, 39 nits), 11 refuted.
- Workflow integrity flagged ignored files only: `supabase/.temp/cli-latest` (6 bytes, the Supabase CLI's version check) and `node_modules/.pnpm-workspace-state-v1.json`. No tracked or untracked change. The lead judged both caches from reviewers' read-only commands and left them.
- Important findings, as of 8b6388a6:
  - AGENTS.md sends the lead and seven roster agents to read about 293 KB of docs before any work.
  - The whatsapp_biz MCP server's 26 tools, sending and account-changing ones included, reach every session and subagent with nothing denying them under bypassPermissions.
  - The kill-by-image-name guard misses wrapped shells (`powershell -Command`, `cmd //c`) and `Stop-Process -Id` loops over a name.
  - chief-of-staff's roster-routing.md says builders do implement-spec's base check and integration-tip merge; no builder file has either.
  - The edit-area guard covers only Edit, Write and NotebookEdit; shell writes pass it.
  - Only test-runner is told what to do when a command passes the 180 s foreground cap.
  - `git worktree remove` fails on this clone's long pnpm paths (core.longpaths unset).

## The user's decisions (2026-12-04)

- whatsapp_biz leaves `.mcp.json` for a new read-only agent (for example `whatsapp-reader`) whose frontmatter lists only the read tools; the lead sends account questions there.
- Shell writes: git-guard refuses a writer's commit whose staged paths leave its area (the commit-time check), not shell parsing.
- AGENTS.md's reading list is scoped by area.
- Implement-spec's base check and integration-tip merge go into each builder file.
- A guard refuses recursive deletes of a variable-built or empty path, outside the agent's worktree and the temp folder, the main or lead checkout, or under `~/.claude`.
- Per-role gh lists: reader roles, the merger and the scout get gh reads and `gh api` GET only.
- Every confirmed nit in this repo goes into the fix spec. The global-layer ones (chief-of-staff's adr line and roster-routing claim, the installed `autoCompactWindow` against the template) went to the claude-setup session as an issue to file generically; #148/#149 is already there.
- The auto-memory index's duplicate "claude-setup stays generic" entry: the lead merged the two memories (2026-12-04).

## The fix spec takes in

Round 1's confirmed findings and the decisions above; #272 (slot-lock liveness), #274 (git-guard's round-3 gaps) and #277 (the pinned SHA-256); the accepted SIM attempts of 2026-12-03 (sim 0003 attempt 4, 0007 attempt 9, 0017 attempt 4's cap line, 0019 attempt 3, 0021, 0022, 0023); `docs.md` against `CLAUDE.md` on the edit route (sim 0006, 0022); a `tools.md` line on the Kotlin expiry warning (#278).

## Claude-setup alongside

- claude-setup#148 (the pre-merge-review lines of sim 0024, 0016 attempt 3 and 0026) is PR Doofess/claude-setup#149. On 2026-12-04 its round 3 still found changes, and the claude-setup lead stopped for the user. Its step-2 `git switch --detach` ran in claude-setup's lead checkout three times without a guard refusal.

## Two specs (the user, 2026-12-04)

The fix work splits into two specs, A merging first:
- **Spec A, guards and safety:** the area check at commit; the kill, recursive-delete and per-role gh guards; the WhatsApp read-only agent; #272, #274 and #277; the guard nits.
- **Spec B, context, docs and speed:** AGENTS.md's reading list by area; duplicated and lead-only text; the base check and tip merge in builders; the 180 s line; core.longpaths for worktree removal; the drift nits; the SIM attempts' lines; the docs edit route; the tools.md Kotlin expiry line.

## Later the same day (2026-12-04)

- claude-setup#148 merged as Doofess/claude-setup@1406e48 (PR #149) and was installed; the global-layer findings are claude-setup#150 (chief-of-staff lines) and #151 (the template's `autoCompactWindow` moves to 400000, the user's choice). Round 4's leftovers are claude-setup#152.
- The user ran `/mattpocock-skills:to-spec` for Spec A. Seams agreed with the user: the hook process (PreToolUse payload in, decision out) for all guard work, the slot helper's own tests for #272, the kotlin-lsp installer tests for #277, and a new config test reading `.mcp.json` and the `whatsapp-reader` frontmatter. Published as #279 (ready-for-agent).
- `/mattpocock-skills:to-tickets` for #279 (the user approved the breakdown as drafted, edges included): twelve sub-issues. New: #280 area at commit, #281 kills by name, #282 recursive deletes, #283 gh reads by role (high risk: #280, #282, #283), #284 whatsapp-reader (setup-writer), #285 its setup doc (docs-writer, blocked by #284), #286 guard nits, #287 CRLF whitespace (sim 0022), #288 spaced and 8.3 path tests (sim 0023). Existing, now sub-issues and ready-for-agent: #272, #274, #277. Tickets that only share a file run in parallel (sim 0003 attempt 4). The lead switched the advisor to opus for the implement-spec run.
- `/mattpocock-skills:implement-spec #279` (2026-12-04): integration branch `s279-guards` from 8b6388a6, pushed, checked out in the lead's `agent-rollout` worktree (the merger's checkout). The builder files lack implement-spec's base check and tip merge until Spec B, so each brief carries both. Wave 1, all `setup-writer` in their own worktrees: #280, #281, #272, #284. Queue: #283, #282 (after #281, to reuse its unwrapping), #274, #277, #286, #287, #288, then #285 once #284 merges.
- #284 merged into `s279-guards` as 1a54bf55; #285 waits for a free slot. #283 started in #284's slot.
- claude-setup #150 (PR #153, f610b45) and #151 (PR #154, 57d894f) merged and were installed from 57d894f; leftovers are claude-setup#155, #156 and #157. roster-routing.md gained a bullet, "Before the user runs `implement-spec`", which asks the lead to make sure each builder file carries the base check and the integration-tip merge before the run. This run started before that line existed, and the builder files lack both until Spec B, so each #279 brief carries them instead.
- Merged into `s279-guards`: #281 (7b4b63b8), #272 (4e986cb4), #285 (58181106). #282 went to omni-reviewer; #274 started.
- omni-reviewer on #280 (head 423f60e4): fix before merge. Its probes showed out-of-area changes still reaching a commit through a settled merge that keeps HEAD's side or uses `-s ours`, a clean cherry-pick or revert, redirects or pipes beside the commit, `GIT_INDEX_FILE` or pathspec-mode settings, and a commit run inside a script file or `node -e`. Fix round 1 was sent to the same builder.
- The user ruled on script commits (2026-12-04): git-guard refuses a writer's script or inline code that holds a git commit, merge, cherry-pick, revert or rebase; commits go as their own plain call. Spec B rewords CLAUDE.md:56 ("Anything longer goes in a script file") to match.
- #274 merged into `s279-guards` as 23c500ef (not high risk; git-guard follows Push-Location/popd/keyword-led cd, an unresolvable cd target is an unknown folder, the `--abort` forms are discards, a bare checkout passes; scout.md creates its branch). #277 started.
- omni-reviewer on #282 (head 28d4e46e): fix before merge. Critical: a relative recursive delete after an unresolvable `cd` (`cd $SCRATCH && rm -rf *` with SCRATCH unset reaches the home folder) passed, and a glob that is not `*`, `.git` or `.claude` (`rm -rf .claude/worktrees/agent-*` in the main checkout) passed for every session; also backslash-escaped spaces, brace expansion, cmd's `rd //s //q`, PowerShell parenthesised/array targets and `find -delete`. Fix round 1 sent to the same builder.
- The user's rulings on #282 (2026-12-04): the merger and the read-only roles may recursively delete only in the OS temp folder; writers only in their own worktree and their own scratch folder (derived from the worktree, not the whole temp folder); inline interpreter recursive deletes (`node -e` rmSync, `python -c` rmtree, rimraf, `[IO.Directory]::Delete`) are refused for every session, script files a known limit. Spec B updates the briefs and agent files to the scratch-path rule.
- Merged: #277 (a3ece349, the kotlin-lsp installer checks a pinned SHA-256 per arch), #286 (a7b3051f, guard nits), #287 (df7e1b8d, `.gitattributes` `whitespace=cr-at-eol` for `*.md` and `*.json`, the user's choice after the builder found no hook checked whitespace). #288 started. #280 and #282 back with omni-reviewer after fix round 1; #283 in fix round 1.
- #282's fix round sets each writer's scratch folder as `<os.tmpdir()>\omni-scratch\<worktree folder name>\`; writers may recursively delete only there and in their worktree. Spec B points the briefs and agent files at it. Friction for Spec B: git-guard refuses a writer's `git init` ("not on a writer's list"), so a writer cannot make a scratch repo from the shell.
- #280 re-review (cf474cac): earlier findings closed; fix again: the script check matched comments and prose, refusing setup-writer's own hook runs (36 tracked scripts matched), plus abbreviated options, `-X` clusters, hooksPath/config-env, launchers and a slow regex. Fix round 2 went to a fresh builder (branch `t280-fix2`), the first builder's context being past 240k tokens.
- #283 fix round 1 done (ce94b7df); re-review running. Lead decisions in it: `run download`, `label`/`cache`/`ruleset`/`alias list`, `browse -n` are reads; all of `gh api graphql` and `--web` are refused for read-only roles.
- #282 re-review (918521f1): earlier findings closed; fix again: trailing-dot and `FileSystem::` paths, cmd's spaced `cd`, and the writers' scratch folder named only in the hook. The user narrowed ruling 1 (2026-12-04): the merger and read-only roles may not delete under `%TEMP%\claude\` or `%TEMP%\omni-scratch\`. Lead decisions: the scout counts as a writer for deletes; a repo root inside temp stays refused. Fix round 2 (fresh builder, `t282-fix2`) also has worktree-create make the scratch folder and the six writer files name it.
- #288 merged as 374c010f (one real fix: a dangling migration link spelled by its 8.3 path passed). The user chose (2026-12-04) to drop `worktree-create.test.mjs` from the path-form re-run, since its pnpm installs took `test:hooks` from about 62 s to 135 s, past the Bash tool's 120 s default; follow-up on `t288-trim`.
- claude-setup's global layer at Doofess/claude-setup@4007acb (installed 2026-12-04, reported by its lead session): pre-merge-review's round rule and verdict file (#158, #164), chief-of-staff's builder-file check before implement-spec (#150, #162). Spec B should check omnichannel's `environment.md` merge paragraph against it. While the lead's `agent-rollout` checkout is detached for #279's PR review, no merger or builder may start from it.
- Incident (2026-12-04): #283's fix-round-2 builder (fresh setup-writer) typed a probe on the shell command line that held `$(gh pr close 5)` as test text; the outer shell ran it. GitHub refused it (PR #5 already merged); the lead confirmed PR #5 unchanged (`gh pr view 5`: MERGED 2026-10-20, no new events). The builder then kept every probe string in a file. Cause: the setup-writer is not a gh read-only role, so its own guard let the call through; probe text with command substitution was written straight into a shell call. Candidate for a retro and a SIM record.
- #283 fix round 2 (857ad48f, 8ffb60b7): all items closed; the suite grew to about 5 minutes (1157 per-role spawned cases); the builder is restructuring the parse cases into direct `ghWrite` calls with a small per-role hook-seam set.
- #282 round 3 (defect-only): one Important (a PowerShell `a, b` list read as an empty target) and five minors, all introduced by the ticket; the same builder is fixing them.
- Ticket-level review rounds followed the new pre-merge-review rule in spirit: from round 3 only defects a ticket introduced were fixed, gaps went to a follow-up list for the spec's follow-up issue. Fresh builders took fix round 2 of #280, #282 and #283 (the first builders' contexts were past 200k tokens).
- Merged: #282 (4718a6e5) after its round-3 defect fixes, without a ticket-level round 4 (the whole-branch reviews come next); #280 (9e3bb738) after its round-3 fixes. #280's head alone ran `test:hooks` in 119 s (996 tests): suite time goes to the spec's fix pass.
- #283 is the last ticket, in its round-3 fix (an argument list extended after its first `]` passed as a GET; the token text rule narrowed to gh commands by the lead).
- All 12 tickets merged; `s279-guards` at 3c264b05 (#283 last). Whole-branch reviews: `/mattpocock-skills:code-review` (Standards: no hard breach; duplicated parsing across five hook files, git-guard.mjs at 983 lines with six jobs, three refusals without a reason line; Spec: in line apart from the items below) and omni-reviewer (running).
- The user's rulings on the spec review (2026-12-04): a writer's commit stays its own plain call (even an in-area `git add && git commit` is refused); the commit-area check's extensions beyond `git commit` (merge `-s`/`-X`, abbreviated options, `rebase --exec`/`-i`, cherry-pick/revert without `-n`, a settled merge dropping the merged branch's change, `-c include.path`) are part of the spec; guard tests may call a guard's exported check directly for parse cases, with a small per-role set through the hook proving the wiring (#283 done, #280's suite to follow); `guard-bash.mjs` and `guard-files.mjs` fail closed on an unreadable payload.
