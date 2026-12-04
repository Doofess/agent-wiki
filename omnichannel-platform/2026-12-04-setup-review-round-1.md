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

## Handoff to the next lead session (2026-12-04, end of session 6788147a)

State as of `s279-guards` at Doofess/omnichannel-platform@3c264b05 (all 12 tickets merged, pushed).

- **Fix pass running when this session ended** (two setup-writer builders, background, likely stopped with the session; their worktrees keep whatever they committed):
  - A, guard behaviour: branch `t279-fixA`, worktree `.claude/worktrees/agent-a6bff119b93412fba`. Scope: the merger's `git merge --abort` refused by the unnamed git-guard registration (Important, story 22; check whether a subagent's PreToolUse payload names the agent), role-neutral every-session delete wording, no `--body-file` hint for gh read-only roles, escaped-space scratch paths, a kill by name fed to a shell on stdin, guard-bash and guard-files fail closed (user's ruling), three missing reason lines and the stale `NODE_VALUED` comment, one shared name normaliser in lib.mjs, a test for `time` before `cd`.
  - B, suite time and docs: branch `t279-fixB`, worktree `.claude/worktrees/agent-aa6a5fa5d3f49b372`. Scope: restructure `git-guard-area.test.mjs` like #283's gh tests (direct calls plus a small hook-seam set) to bring `test:hooks` well under 120 s (it was 110-119 s); CLAUDE.md line 47 (what git-guard judges) and line 55 (remove each worktree's `%TEMP%\omni-scratch\<worktree>\` with it).
  - Next session: `git log` each branch; finish or re-brief from the scope above (fresh builders from the branch tips); each merges `origin/s279-guards` before reporting.
- **Then:** merger merges A and B into `s279-guards`; test-runner runs CI's checks on it; one PR closing #279 and #272 #274 #277 #280-#288 (`docs/agents/issue-tracker.md`); one follow-up issue from the list below; the `pre-merge-review` skill (claude-setup 4007acb: 2 full rounds, then only defects the PR introduces) and its merge. The review detaches the lead's `agent-rollout` checkout: start no merger or builder while it is detached.
- **After merge:** remove the worktrees (`git worktree remove`) and their `%TEMP%\omni-scratch\<worktree>\` folders; ask the user before deleting the old scratch folders (`…\scratchpad\s279\`, about 2.2 GB incl. #272's Node download and #277's zips); switch the advisor off (`advisor-switch`); restart so no session keeps the WhatsApp server (`main`'s `.mcp.json` still declares it until the PR merges).
- **SIM work due:** a retro candidate and SIM record for the stray `gh pr close 5` a builder ran from probe text typed into a shell (see above); sim 0026's observation at the first standalone PR; Spec B after Spec A merges (the user runs `/mattpocock-skills:to-spec`).
- **Spec B additions from this run:** CLAUDE.md:56 ("Anything longer goes in a script file") against the script-commit ruling; `environment.md`'s merge paragraph against claude-setup 4007acb; git-guard refuses a writer's `git init`; briefs and builder files carry the base check and tip merge.
- **Wiki note:** on 2026-12-04 a `git pull --ff-only` here failed because another session's uncommitted wiki edits sat in this shared clone; it cleared once that session committed. Several lead sessions write `C:\dev\agent-wiki` at once.

### Follow-up issue list (gaps left, not defects the PR introduces)

## #282 recursive deletes
- Bash `rm -rf dist *>&1` is read as PowerShell's redirect, so its `*` isn't judged (listed in the header).
- The lead may recursively delete subfolders of the main checkout (`rm -rf C:/dev/omnichannel-platform/apps` passes guard-bash).
- The temp-only roles' agent files (merger, omni-reviewer, test-runner, live-checker) still put scratch in the folder the brief names, usually under `<temp>\claude\`; under the ruling they can create it but not clean it up.
- A UNC target (`//server/share/x`) takes about 2.8 s to judge, against the 10 s hook timeout.
- An unwritable temp stops every writer from starting (worktree-create fails closed): decide whether a writer may start without its scratch folder.
- Known limits in recursive-delete.mjs's header: `$(...)`/backticks, `sh -c` under find/xargs, package runners (`pnpm exec rm`, `npx shx`, del-cli), `wsl rm`, `robocopy /MIR`, FileSystemObject, VB DeleteDirectory, Perl/Ruby/Deno deletes, a folder holding an unknown repo, script files.

## #283 gh by role
- Credential-side control: a read-only GitHub token for the five read-only agents (a text guard can't stop a written-then-run script).
- Known limits in gh-reads.mjs's header (PowerShell `+=`/`??=`/`foreach`/`return`, gh's hosts.yml, a renamed gh copy, git's configured programs, written-then-run scripts).
- Interpreter code naming gh as a template literal (`` spawnSync(`gh`, …) ``) or by a spaced path (`C:/Program Files/GitHub CLI/gh.exe`) isn't read.
- Reads missing from the allowlist: `gh release download`, `gh config get/list`, `gh secret list`/`variable list`, `gh extension list`.
- No test checks each agent file passes the same role name `GH_READ_ONLY` uses.
- gh-reads.mjs's heredoc pattern slows on many `<< word` pairs (62 KB crafted input: 6.1 s; ~80 KB would pass the 10 s limit and be refused).
- lib.mjs `shellScripts` does not unwrap prefix commands (`timeout 30 bash -c ...`) for the other guards (.env, kill, migration); gh-reads.mjs does it on its own.
- Builders' probes: a setup-writer ran a real `gh pr close 5` from probe text on the shell line (refused by GitHub, PR already merged). SIM candidate: probe strings go in files.

## #280 area at commit
- `-c core.hooksPath`-style routes beyond include.path; GIT_EDITOR/core.editor (probe showed nothing staged).
- Odd inputs past the 10 s hook timeout (fail closed): nested template literals >8,000 deep (crash), the heredoc regex over 32k-line scripts (unterminated heredoc >20 s, `$((1<<x))` 12 s), the `/[` regex case 2.4 s.
- Script reading misses: Python `from subprocess import run` / `import subprocess as sp`, a heredoc fed to a shell inside a .sh file, `pnpm tsx x.ts`, aliases (`import subprocess as sp`, `execFileSync as run`).
- A clean `git merge` of another ticket's branch brings other areas' files in unchecked.
- `.git/hooks` and `.git/config`, shared by every worktree, can be written from the shell.
- Parser: the rest of a heredoc's first line is dropped (`cat <<'EOF' && taskkill /IM node.exe` passes guard-bash).
- `| sed`/`awk`/`cut`/`ForEach-Object` beside a commit are refused (sed can write files).

## Spec B
- CLAUDE.md:56 ("Anything longer goes in a script file") contradicts the script-commit ruling.
- environment.md's merge paragraph against claude-setup 4007acb.
- git-guard refuses a writer's `git init` (no scratch repos from the shell).
- Briefs and agent files: scratch folder `<temp>\omni-scratch\<worktree folder>\`.

## Suite time
- `test:hooks` on #280's head alone: 996 tests, 119 s (at the Bash 120 s default). Measure per-file time on the merged branch and bring it well under 120 s in the fix pass.

## Whole-branch review (2026-12-04)
- Prefix/launcher/interpreter lists live in three models (gh-reads `PREFIXES`/`PREFIX_VALUED`, recursive-delete `PREFIXES`/`runnerProgram`, git-guard `launched()`); their value options have drifted (`sudo`, `env` long forms). Unify in lib.mjs.
- git-guard.mjs is ~983 lines with six jobs; move interpreter-launch and script-file detection (`scriptOf`, `launched`, `NODE_VALUED`, `entryOf`, `moduleFile`) beside `script-git.mjs`.
- The roster is listed in four places (`ROLE_OF`, `GH_READ_ONLY`, `DELETE_PLACES`, agent-areas.mjs); a test or one table would keep them in step.
- Two detectors for code that shells out (recursive-delete `SHELL_OUT`, script-git `JS_CALLS`/`PY_CALLS`).
- whatsapp-reader: tools with an `action` parameter are limited by prose only; check the ten tools' schemas for write actions. Confirm `claude --agent whatsapp-reader` loads the agent file's `mcpServers` for the owner's sign-in.
- Running sessions keep the WhatsApp server until restarted; the merge handoff says to restart.
- POSIX-only cases (slot helper-stop, /proc and ps start times) first run in the PR's CI `check`.

- **Handoff update (2026-12-04):** fix pass A finished before the session closed: `t279-fixA` at 58fd00b4, one commit on 3c264b05, not merged, not pushed. All nine items fixed; the merger's abort fix takes the role from the payload's `agent_type` (Claude Code hooks docs: "Present when the session uses `--agent` or the hook fires inside a subagent"). `test:hooks` on it: 1352 tests, 1349 pass, 0 fail, 3 skipped, 165 s wall, so B's suite restructure is needed before the PR. Open for the user: whether a guard-bash or guard-files crash (not only an unreadable payload) should refuse; recursive deletes in a heredoc fed to a shell stay a known limit. Next session: merge A (merger), then B when done, then test-runner.
- **Handoff update 2 (2026-12-04):** fix pass B finished too: `t279-fixB` at c564c77d (fbf1eeee tests, c564c77d CLAUDE.md lines 47 and 55), on 3c264b05, not merged. `git-guard-area.test.mjs` calls exported rules directly plus a hook-seam set (break-and-restore quoted for each rule); to allow that, git-guard.mjs now runs its hook only as the main module and exports `gitCalls`, `concurrentWrite`, `areaProblem`, `scriptProblem`, `records` and a new `commitVerbProblem` (extracted unchanged from `writerProblem`). `test:hooks` on B alone: 1310 tests, 1307 pass, 0 fail, 3 skipped, 77 s wall. Expect a conflict with A in `writerProblem`. `worktree-create.test.mjs` (real pnpm installs, about 80 s) now sets the wall time: follow-up. Next session: merger merges A, then B (settling `writerProblem`, or sending it back to a builder), re-run `test:hooks` on the merged head, then test-runner and the PR.
- **Session 2 (2026-12-04):** the merger merged `t279-fixA` into `s279-guards` cleanly (b814c7cd). `t279-fixB` conflicted in `git-guard.mjs` `commitVerbProblem`. The conflict markers stopped the hook from loading, so it failed closed and refused every Bash and PowerShell call, `git merge --abort` included. The lead resolved the hunk with the Edit tool, which no hook covers: B's lines plus A's "#280 re-review, item 4" reason line. The merger then concluded the merge. Friction for a SIM record: a merge conflict in a guard file inside the checkout that hosts the hooks locks every shell; only a non-shell edit gets out. The user's ruling (2026-12-04): guard-bash.mjs and guard-files.mjs also refuse when the guard crashes while judging a readable command, not only on an unreadable payload. A further fix after the merges.
- **Session 2, continued (2026-12-04):** fix pass C (t279-fixC, setup-writer): `runPre` in lib.mjs refuses a crash for every fail-closed hook, guard-bash and guard-files are now fail-closed (the `refusePayload` option is removed, along with guard-bash's own `safeDeleteReason` catch), and the test seam is `test/_crash-probe.mjs` loaded with `node --import`. It was merged as d32d83ef and pushed. test-runner on d32d83ef: install, typecheck, `test:hooks` (1367 tests, 1364 pass, 0 fail, 3 skipped, about 80 s), `test` and `test:desktop` all exit 0; `test:db` and `test:api` did not run (Docker Desktop off). Leftovers issue #289 (needs-triage). PR #290 opened; the pre-merge review (round 1, `/code-review high`) is running at d32d83ef.
- **PR #290 pre-merge review (2026-12-04):** round 1 at d32d83ef: 5 findings. Four were fixed on `t290-r1` (merged as 9e865a65): a subshell piped into a shell, pre-commit on an unknown folder, `kill $!`/`$PID`, and, by the owner's decision, `.claude/settings.json` denying the 16 whatsapp_biz send/change tools and the two sign-in tools. The deny took effect live in the lead's session. Not changed: the `(gh` false refusal, since the suggested regex doesn't fix it (to #289). Round 2 at 9e865a65: 4 findings (`--skip` is a discard like `--abort`; kill-by-name inside `$(...)`; the editor missing from the commit config swaps; the test-file exemption, a known-limit comment only by the lead's decision). These are in fix on `t290-r2` (fresh setup-writer). Round 3 onward fixes only defects the PR introduces.
- **PR #290, round 3 and CI (2026-12-04):** round 3 at 239dc0ee: 6 findings. Five were reproduced by the lead against the exported checks: cmd `if exist … rd`, cmd `for /d %d … rd`, PowerShell `try { git commit }`, `.cmd`/`.bat` scripts, and `/tmp` in PowerShell. All were filed to #289 as uncovered cases, under the round-3 rule. The sixth, the temp-only roles' scratch folder, falls under the owner's #282 ruling and goes to Spec B. The review was recorded at 239dc0e and auto-merge turned on. CI `check` on ubuntu then failed `test:hooks` (3 of 1395; Windows passes): git-guard-area.test.mjs:318, recursive-delete.test.mjs:126 (`rd /s /q "/TMP/…"`) and :312 (`rm -rf dist /c`). `test:db` and `test:api` were skipped after it, so they haven't run anywhere yet. Auto-merge was turned off, and the fix is with a fresh setup-writer on `t290-ci` (WSL Ubuntu is available for a Linux run).

## Handoff to the next lead session (2026-12-04, end of session 2)

State as of `s279-guards` at Doofess/omnichannel-platform@d728552c (pushed). Merged on top of 3c264b05: fix passes A, B and C, the pre-merge fix rounds `t290-r1` and `t290-r2`, and `t290-ci` (Linux CI fixes: a pwsh `/`-led script path was a real gap; two test cases are Windows-only). The leftovers are on #289 (needs-triage), with four comments.

- **PR #290: reviewed, recorded at d728552, auto-merge ON** (`--match-head-commit d728552c…`). Pre-merge rounds 1-4 are in the verdict file `%TEMP%\pre-merge-doofess.omnichannel-platform-290.txt`. Round 4 was triaged under sim 0005 attempt 12 and found no defect the PR introduces: the 5 findings went to #289 or were ruled outside the promise. It merges when CI passes.
- **CI at d728552c:** `check` failed in `test:hooks` with one test, `kotlin-lsp-expiry.test.mjs:118` "passes a large stderr through whole, in order": 39474 !== 40000 bytes. It passed on 239dc0ee, so it is likely flaky (the launcher may exit before its stderr is flushed). The session started a background `gh run rerun 47374584254 --failed` once the android job finished; it may have died with the session. Check `gh pr checks 290` and rerun if needed. If it fails again: **turn auto-merge off first** (`--disable-auto`, as its own command), then diagnose with `mattpocock-skills:diagnosing-bugs` (setup-writer, fresh), fix, push, and run the pre-merge review again for the new head. `test:db` and `test:api` run in CI for the first time once `test:hooks` passes.
- **After merge:** remove every spec worktree (`git worktree list`: 22 `agent-*` worktrees, t272 to t290-ci, plus 6 `worktree-agent-*` ones) and each one's `%TEMP%\omni-scratch\<worktree>\`. `agent-af7c8a2c12e31b371`'s holds a Linux Node download. Ask the user before deleting `…\scratchpad\s279\` (about 2.2 GB). Switch the advisor off (`advisor-switch`). Restart.
- **Sim 0005 attempt 12, part 2 (accepted by the user):** brief claude-code-guide (or scout) on Claude Code's sandbox on Windows: does it limit Bash and PowerShell writes and deletes to the worktree and temp, per session or per subagent? Also on giving the five read-only roles a read-only GitHub token. Then offer the user the hard barriers.
- **Spec B:** add the promise ticket (sim 0005 attempt 12, part 1). The user hasn't yet decided whether #289's two main-checkout delete gaps (cmd `if exist … rd`, `for /d %d … rd`) and the heredoc-opener gap (an honest spelling that hides a chained push, delete or gh write) fold into Spec B or wait for part 2's sandbox. Ask.
- **SIM due:** a record and retro candidate for the stray `gh pr close 5`; a new record candidate for the guard-file conflict that locked every shell (see session 2 above); sim 0026's observation at the first standalone PR; sim 0005 attempt 12's observation (round 4 held: no fix round for a crafted spelling).

## Session 3 (2026-12-04)

- At the start, PR #290 was open with auto-merge on. Head d728552c. CI run 47374584254 was on attempt 2 (the rerun after `kotlin-lsp-expiry.test.mjs:118`'s 39474/40000-byte failure), with `android` passing and `check` in `test:hooks`.
- The user's rulings: #289's two cmd delete forms and the heredoc-opener gap stay on #289 and wait for sim 0005 attempt 12 part 2's hard-barrier research. They don't go into Spec B. The stray `gh pr close 5` became [sim 0028](../sim/0028-probe-text-runs-in-the-shell-that-carries-it.md): the six writers become gh read-only, and probe strings stay out of shell lines. The guard-file conflict lock became [sim 0029](../sim/0029-a-broken-guard-locks-every-shell.md): a stable `run-hook.mjs` loader with a way out. Both attempts are Spec B tickets.
- Part 2's research went to claude-code-guide: Claude Code's sandbox on native Windows, per-agent env for a read-only `GH_TOKEN`, and fine-grained PAT scopes.
- Part 2's research ([note](../shared/notes/claude-code/2026-12-04-hard-barriers-native-windows-2.1.336.md)) found no sandbox on native Windows and no per-subagent token. The user's rulings: Spec B adds a session-wide `permissions.deny` backstop list beside the promise ticket. Of #289's three waiting gaps, the heredoc-opener gap goes into Spec B as a parser fix, and cmd `if exist … rd` and `for /d %d … rd` close on #289 as outside the promise.
