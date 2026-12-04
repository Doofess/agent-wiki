# 2026-12-01: setup-review round 1 (marshell)

The first of marshell's three setup-review rounds (decided 2026-11-30, [the rollout](2026-11-30-agent-workflow-rollout.md)), run by the user with `/setup-review round 1 spec 250` on Doofess/marshell@df841296, the merge of PR #264.

## The run

- 19 agents, none failed: 8 Opus factor reviewers, 8 Sonnet verifiers, 2 snapshot agents, 1 report writer. About 34 minutes, about 2.65M subagent tokens, 705 tool uses.
- 50 findings raised, 43 confirmed (17 important, 26 nit), 7 refuted. All five of the Matt Pocock workflow fidelity factor's findings were refuted; that factor noted it could not check builder preloads, AskUserQuestion, a re-run of `/setup-matt-pocock-skills` or the retro rate without spawning agents or reading session history.
- Integrity: the tree was already dirty at the start (an untracked `pf-ctrlshifttab-state.png`), and nothing changed during the run.
- The report was written to the desktop's temp folder (`%TEMP%\setup-review\setup-review-Airport-round-1-20261201-122016.md`). It is not durable; the spec carries the evidence.

## The important findings: 11 problems

Several factors found the same problem, so the 17 important findings come to 11.

1. The lead loads all three `.mcp.json` servers (48 tools). Bypass mode plus `skipDangerousModePermissionPrompt` approves pending project servers, so removing the approval keys in #251 changed nothing. #250's stories 24 and 25 unmet; `CLAUDE.md:128` and `AGENTS.md:84` false; the contract test green. (Toolset load, Correctness, Drift.)
2. The pre-merge gate's command ends in `; exit 0`, so a missing python or `gate.py` exits 0 and `onFailure: block` never fires: fail-open, against #250's decision. (Correctness, Safety, Drift.)
3. `guard-shell.mjs` (S1 to S9) is wired on `Bash|PowerShell` only; the lead and general-purpose agents hold Monitor. (Toolset load, Safety.)
4. S6 misses `pnpm tauri dev` behind the cargo-lock wrapper, the form `AGENTS.md:40` gives other CLIs and route-cargo's Monitor refusal hints at. (Correctness, Safety.)
5. S6 does not cover `marshell uninstall --yes`, which edits real CLI configs. (Safety.)
6. The credential guards miss Antigravity's `~/.gemini/oauth_creds.json` (present on the desktop) and Qwen's. (Safety.)
7. The scout has `omitClaudeMd: true`, so the global outside-text rule doesn't reach it, while it reads web pages with Bash and a push. (Context focus, Safety.)
8. `test-runner.md` still had `maxTurns: 40` and the old wait line: [sim 0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md) attempt 4 was accepted but not yet built. (Speed and cost, Drift.)
9. `ticket-loop`'s shared-file list leaves out core's `lib.rs` and `paths`, `crates/core/tests/`, `src-tauri/src/main.rs` and more, so a builder would report those edits as another builder's. (Context focus.)
10. A fresh clone has no commit identity; the desktop works only through `C:\dev\Airport\.git\config`. (Reproducible.)
11. Matt's plugin is never installed for a new clone, and nothing in marshell says to run `install.ps1 -Project`. (Reproducible.)

## Facts gathered during the grilling (2026-12-01)

- **MCP servers** (scout, note `docs/research/2026-12-01-mcp-disable.md` on branch `research-mcp-disable` at e7a848b5, from df841296, pushed; binary and docs read, no live run): in Claude Code 2.1.333 a name in `disabledMcpjsonServers` is "rejected" before the bypass auto-approval step, which runs only for pending servers; the docs say the list blocks a server in every permission mode. Inline agent `mcpServers` get scope "agent" and skip the list (a bare string entry would not). Copilot CLI 1.0.106 and Qwen Code 0.26.5 read no MCP key from `.claude/settings.json`. `enableAllProjectMcpServers: false` does nothing under bypass. Still open, with an acceptance check proposed in the note: the list in an untrusted folder, and inline servers beside a disabled name, live.
- **What the marshell binaries write** (Explore, as of df841296): `marshell uninstall` writes each CLI's hooks, skill and instruction copies. `MARSHELL_CLAUDE_SETTINGS`, `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `QWEN_HOME` and `COPILOT_HOME` redirect parts of it; Codex's `~/.agents` skill and every `~/.gemini` path move only with `USERPROFILE`; the WSL distros' files can't be redirected at all. Without `--yes` it reads stdin and treats end of input as no. `marshell new|focus --start` launches `marshell-app` with the caller's env. The app creates `~/Marshell` at start and writes CLI configs only through preview and apply in the UI. Tests call uninstall in-process, never the binary; the release smoke test refuses to run off GitHub Actions. S6 checked four variables (`MARSHELL_HOME`, `CLAUDE_CONFIG_DIR`, `MARSHELL_CLAUDE_SETTINGS`, `MARSHELL_DEFAULT_FOLDER`).

## Decisions (the user, 2026-12-01, `/mattpocock-skills:grill-with-docs`, each the lead's recommended option)

1. **Scope:** every confirmed finding whose fix is in the repo, in one spec, with sim 0008 attempt 4.
2. **The gate fails closed** in marshell: `; exit 0` goes; the SessionStart note names the cause; a payload test with the script missing. claude-setup keeps its own gate open because the PC installs from that repo ([sim 0009](../sim/0009-guard-reach-has-gaps.md) attempt 1); that reason doesn't hold here.
3. **S6 patched inside the guards' promise:** `guard-shell` on Monitor; S6 reads through the cargo-lock wrapper; route-cargo's refusal for `tauri dev` points at `live-check.ps1`.
4. **New PC:** a New PC section in README's Develop (pnpm through corepack, the MSVC build tools, PowerShell 7, `install.cmd -Project <clone>`); the SessionStart note warns when the clone has no commit identity or no project-scope plugin install; a generic claude-setup issue for `-Project` to set the identity (filed as Doofess/claude-setup#136).
5. **The leftover `agent-rollout` folder** (only `node_modules`, 642 junctions all inside it) is deleted once the peer session `agent-rollout-ee` has ended.
6. **Auto-memory:** the `skillOverrides` line dropped; the status-line rule kept without a file name. Done the same day.
7. **SIM records to `shared/sim/`:** answered yes, then overtaken the same day by the user's decision in claude-setup: one flat `sim/` store ([SIM records](../shared/sim-design-history.md)).
8. **The docs writer** loses `context7`, `microsoft-learn` and the Rust after-edit hook; the setup writer keeps the servers; the contract test narrows.
9. **`SCOPE.md` lines 9-10** (the user's file) become "The research notes in `docs/research/` for the work at hand" and "`docs/PLAN.md`, only where a ticket changes a binding rule"; the contract test's sweep for the retired method reads `SCOPE.md`.
10. **Discards of uncommitted work** (`checkout -- <path>`, `restore` without `--staged` and the like) are refused in every session, the lead and general-purpose agents included.
11. **Global and system git config writes** are refused in every session; reads stay allowed.
12. **The scout's Bash writes** stay unguarded: `scout.md` says it writes files only with Write or Edit, and the spec records #250's story 46 as enforced for the file tools only.
13. **`marshell uninstall`** with `--yes`, `-y` or piped input is refused in every session, whatever the env.
14. **S6 reaches every app start** (`tauri dev`, `marshell-app` run directly, `marshell new|focus --start`) and requires the scratch set `AGENTS.md` lists for a live check, checked against what `live-check.ps1` sets.
15. **Lead-only lines** in `CLAUDE.md` (`:29`, `:110`, `:143` at df841296) get the scope marker; no lead-only skill.
16. **The 180 s rule** (never read a running check's output file; wait for the completion notice) goes into `ticket-loop`, the merger, `marshell-reviewer` and `marshell-live-check`.
17. **`AGENTS.md`** says CI runs what `ci.yml` runs; a contract test compares marshell-ship's step-1 commands with `ci.yml`'s run steps.
18. **README:** no counts; line 120 points at the road map (#236) and the spec issues, with PLAN.md §9 as history.

## Following from the facts or earlier decisions (the lead, confirmed in the shared summary)

- `"disabledMcpjsonServers": ["webview", "microsoft-learn", "context7"]`, a contract assertion, `CLAUDE.md:128` and `AGENTS.md:84` corrected, and a live check that the lead has no project server while each roster agent keeps its own.
- S4 and the Read deny list gain `~/.gemini/oauth_creds.json` and `~/.qwen/oauth_creds.json`.
- The scout's outside-text line; `ticket-loop` points at `CLAUDE.md`'s shared list, with a contract test; the test runner's sim 0008 attempt 4.
- `CLAUDE.md:29` says the lead keeps lookups and one-line doc fixes (the user's decision of 2026-11-30, round 1).
- The merger's messages take the `merge: #<ticket> …` form (the lead's ruling during #250's end review).
- The reviewer reads named PLAN.md sections, §9 by grep only; `setup-writer.md:42` names the two vendored folders; `.agents/rules/marshell-development.md` points at `AGENTS.md`; the live-check skill's attach fallback becomes stop and report; marshell-ship has the lead name the two S6 throughput tests when a branch touches the pty; builder bodies keep only area facts; `agy-ask-run.test.mjs` and the four `.pathname` tests stop depending on the checkout's path.

## The handoff from #250's lead session (2026-12-01, by message)

The rulings this round's fixes must keep: crafted forms go to #265, not into more parsing; the PowerShell brace rule (a `{` is text only directly after `@`, `$` or `/`); route-cargo only rewrites, with no permission decision; no role runs `git branch -d/-D/-f/-m/-M/-C`; `merge --abort` stays allowed; `git rm -f`, option-valued wrappers and the reviewer's `git diff --output` stay known limits in #265.

## SIM attempts from this round

Matched after reading the whole store: [0005](../sim/0005-text-guards-get-bypassed.md) attempt 7, [0006](../sim/0006-agent-text-copies-drift.md) attempt 3, [0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md) attempt 5, [0009](../sim/0009-guard-reach-has-gaps.md) attempt 4, [0011](../sim/0011-agents-write-into-shared-places.md) attempt 2, [0013](../sim/0013-outside-text-reads-as-the-owners.md) attempt 3. New: [0018](../sim/0018-a-contract-test-pins-text-not-effect.md), [0019](../sim/0019-a-fresh-clone-lacks-per-clone-state.md).

## Declined offers

None.

## The spec (2026-12-01)

- The user confirmed the test seams (recommended option), all existing ones from #250: (A) the contract test in `test:claude`; (B) hook payload tests; (C) the SessionStart suite; (D) the lead's live proof that a fresh bypass-mode lead lists no project MCP tools while the live checker and a builder keep theirs.
- `/mattpocock-skills:to-spec` published Doofess/marshell#266, "Spec: setup-review round 1 fixes: guard reach, a fail-closed gate, no MCP servers in the lead, new-PC state and drifted lists", labelled `ready-for-agent`, no parent slice issue (like #250). 48 user stories. The lead's routing notes in it: most tickets are the setup writer's; README, `SCOPE.md` and Antigravity's rule file are unlisted in the roster table, so the lead routes them in to-tickets; guard and router tickets are high risk.
- Next: the user types `/mattpocock-skills:to-tickets 266`; the lead holds its breakdown to one area per ticket. The scout's branch `research-mcp-disable` reaches the integration branch through the merger.
- **Tickets** (`/mattpocock-skills:to-tickets 266`, 2026-12-01; the user approved the breakdown with the recommended options: ticket 4 stays one ticket, #270 and #271 run side by side with the merger keeping both appended contract-test blocks, #270 and #272 stay separate): 7 sub-issues of #266, labelled `ready-for-agent`, native edges checked with `gh`.
  - #267 Setup: no MCP servers in the lead, a fail-closed gate, the SessionStart warnings (and the agy-ask runner test). High risk.
  - #268 Docs: README's new-PC steps and wording that doesn't age (README unlisted in the roster; the lead routed it to the docs writer).
  - #269 Side pane: source-scan tests pass from a path with a space (the Browser's cover scan plus three shared `src/styles` tests).
  - #270 Setup: the shell guard reaches Monitor, every app start, uninstall and every sign-in file. Blocked by #267. High risk.
  - #271 Setup: agent files and skills. Blocked by #267.
  - #272 Setup: every session refuses discards and global git config writes. Blocked by #270. High risk.
  - #273 Setup: the instruction files agree (`SCOPE.md` and Antigravity's rule routed here), and the lead's live proof. Blocked by #267, #268, #269, #271, #272.
  - Frontier at the start: #267, #268, #269.

## The build (`/mattpocock-skills:implement-spec 266`, 2026-12-01)

The lead session ran in the worktree `setup-review-r1`, from `df841296`, with draft PR #274 opened after the first merge.

### Tickets and merges
Each ticket went to its area's builder in its own worktree, and the merger merged it.
- The scout's `research-mcp-disable` (e7a848b5) became 73186f4c.
- #268 (docs-writer) became cc33df60.
- #269 (side-pane-builder) became b977f4ca.
- #267 (setup-writer, high risk) became e30e3505, after `marshell-reviewer` passed it with three minors fixed.
- #271 became 6eaa0393.
- #270 became 6569c09c, after one Important finding: unexported Bash assignments counted as set.
- #273 (instruction files, started early beside #272) became 1ce8458e.
- #272 became 8b02d9f4, after two fix rounds. The first opened an Important hole: `*>` was dropped in Bash, so a glob discard passed.

### The owner's rulings during the build (each recorded on #266)
- `cargo run` of the app crate joins S6, while `Start-Process … -ArgumentList` goes to #265.
- `MARSHELL_DOWNLOADS` and `QWEN_HOME` join the scratch set, in S6, `AGENTS.md` and `live-check.ps1`.
- S6's `tauri dev` reading is **split by runner**: JS runners read broadly, as `main` did, and cargo reads narrowly. The lead took this design to the owner after three rounds on the reading kept finding gaps (`CLAUDE.md`'s guard rule).
- After pre-merge round 3: fix three findings, and round 4 fixes only a regression or an important finding.
- After round 4: S10/S11 **ask** when the command names git the guard can't read, and round 5 **only records**.

### The lead's rulings
- S4 refuses scratch copies of sign-in files.
- `reset --merge` joins S7's ask.
- The merger keeps HEAD on a branch.
- After the pre-merge review, HEAD stays on a branch for builders and scouts too. This reversed the lead's own earlier ruling, because a builder's commits after a detach land on no branch.

### The lead's live proof (#273, recorded in its comment)
- Run on 1ce8458e with Claude Code 2.1.333.
- A fresh `claude -p` bypass lead session listed 0 `mcp__` tools. The control on main at df841296 listed 5.
- `claude mcp get` showed the servers Rejected, also in an untrusted copy of the settings.
- The live checker and `shell-builder`, spawned from a fresh session, listed 43 and 5 tools.

### The end review (`/mattpocock-skills:code-review`, Standards and Spec)
- Fixes went one builder per area, each resumed in its own worktree. Among them: S6 ignored PowerShell order, the discard rule existed in two drifted copies, and the Compact instructions lacked their marker.
- The path-dependent suites passed from a checkout at a spaced path under the temp folder, at 8b02d9f4 and again at 9375664f.
- The test runner ran CI's full list at 9375664f: cargo 4946 passed and 7 ignored, `pnpm test` 8534, `test:claude` 2415, and the tauri build.

### The pre-merge review
`/code-review high` ran **five rounds**:
- **Rounds 1 and 2:** 6 and 8 findings, the fixes resumed to the ticket builders, and each guard delta re-read by `marshell-reviewer`.
- **Round 3:** 10 findings, two of them Important. The lead stopped and asked the owner, per the pre-merge skill.
- **Round 4:** 7 findings, three of them Important. The owner ruled on the ask design.
- **Round 5:** 9 findings, recorded only.

Its fix rounds kept reopening the guards: three regressions came out of round 3's heredoc fix alone, each caught by `marshell-reviewer` before the merge.

Recorded at ec7bd7c; PR #274 merged as **d39a398b**. CI's Windows job failed twice on Rust timing tests the branch doesn't touch (`agents::tests::tree::run_*_timeout_ends_the_whole_process_tree`, `new_creates_then_fills`), then passed at ec7bd7c6 in 32 min.

### Filed
- **#265, known limits:** many comments of 2026-12-01. **Fix first:** round 5's item 1 (comment 7317616813). A heredoc fed to a wrapped shell takes the next shell's body, so a role's git guard passes what `main` refused.
- **#275, leftovers** (needs-triage):
  - a SessionStart flake risk;
  - safe-side false refusals;
  - README's new-PC steps unverified;
  - the S7 `+refspec` gap;
  - the CI flakes;
  - review nits.

### Friction (2026-12-01)
- **Guard parser fix rounds did not converge** ([0005](../sim/0005-text-guards-get-bypassed.md), [0016](../sim/0016-prose-review-rounds-do-not-converge.md)): five pre-merge rounds, each finding new edge forms in `git-calls.mjs` and S6.
- **`marshell-reviewer` built probe git repos through a node script** that its git guard would refuse from the shell, and stopped when the guard refused a direct `git init` ([0010](../sim/0010-scouts-cannot-build-probe-fixtures.md)).
- **#269's builder ran vitest in a copy whose `node_modules` was a junction**, and pnpm's pre-run install through it emptied the builder's own worktree `node_modules` ([0011](../sim/0011-agents-write-into-shared-places.md)).
- **#268 and #269 stayed open briefly** although the PR body had `Closes` lines: GitHub's auto-close lagged.
- **The user accepted all three friction offers (2026-12-01).** They're filed as one setup ticket, Doofess/marshell#276, and recorded as [0005](../sim/0005-text-guards-get-bypassed.md) attempt 9 (a guard-PR round budget), [0010](../sim/0010-scouts-cannot-build-probe-fixtures.md) attempt 2 (reviewer probe repos) and [0011](../sim/0011-agents-write-into-shared-places.md) attempt 5 (no `node_modules` junctions).

### Cleanup (2026-12-01, the user's OK)
- Removed: six agent worktrees and their branches, and the two spaced-path test checkouts. Their deep `node_modules` passed Windows' path limit, so `rmdir /s /q` with the `\\?\` prefix was needed.
- Left in place:
  - #272's worktree `agent-a0b0e9cebacc12d08`, locked by a running `claude` process (PID 58960);
  - the integration worktree `setup-review-r1`, which was this session's own folder.
- PID 58960 was the lead's own session (started 13:03), so its lock lifts when that session exits. Also still there on 2026-12-01 after the user pulled `main` to d39a398b: the scout's worktree `agent-a8a2332c034a0d12e` (branch `research-mcp-disable`), the local branches `worktree-agent-a0b0e9cebacc12d08` and `worktree-agent-a8a2332c034a0d12e`, and the remote branches `origin/setup-review-r1` and `origin/research-mcp-disable`. All of them were merged into `main` and clean.
- Later on 2026-12-01, with the user's OK ("Remove all"): removed the scout's worktree, the branches `research-mcp-disable` and `worktree-agent-a8a2332c034a0d12e`, and `origin/research-mcp-disable`. GitHub had already deleted `origin/setup-review-r1` at the merge. Left for the next session, once the merging session has exited: the worktrees `agent-a0b0e9cebacc12d08` and `setup-review-r1`, with their branches.
- Next session, 2026-12-01, at the user's request: PID 58960 had exited, and both worktrees were clean, with their branches merged into `main`. `git worktree unlock` and `git worktree remove` took both, and `git branch -d` took `worktree-agent-a0b0e9cebacc12d08` and `setup-review-r1`. Both folders still held a `node_modules` that git couldn't delete, so `rmdir /s /q` with the `\\?\` prefix finished the job. Still in `.claude/worktrees/`, but not registered as git worktrees: the folders `agent-a04d66677a074a7c1`, `agent-a5d92526c88779fc8`, `agent-a8dce3b00408f5de2`, `agent-aef813e1891df608a`, `agent-af7a374b75189eb2f` and `agent-rollout`. Not touched: not in the user's request.

### What came next (2026-12-01, the user's decisions)
- **Next work:** first, #265's item 1 (comment 7317616813): a heredoc fed to a wrapped shell (`exec`, `command` and the like) takes the next shell's body, so a role's git guard passes what `main`'s refused. It's built on `fix-heredoc-wrapped-shell` in `.claude/worktrees/fix-heredoc-wrapped-shell`, off d39a398b. #276 comes after it, since both touch `.claude/hooks/`. #265's items 2 to 5 stay open there.
- **#265 item 1's build (2026-12-01, the next session):** `setup-writer` tied each heredoc body to the segment whose `<<` opened it (`403d9bfe`), and `marshell-reviewer` found a Minor regression: a `<<` in a comment or a quoted `$(…)` hid a pipe into `bash`. The writer's fix (`cfb2780a`) drew two more, `${x:+<<A}` and PowerShell `<# <<A #>`. A fix had opened a new hole for the second round running, so the lead took the design to the user, who chose to **fail closed** when the heredoc stripper and the tokenizer disagree about a `<<` (#265 comment 7320257918; [sim 0005](../sim/0005-text-guards-get-bypassed.md) attempt 10). Forms that pass both before and after the fix went to #265 (comment 7319890566). One of them, `bash<<A` with no space, may be an honest form.
- **The rest of #265 item 1's build (2026-12-01 to 2026-12-03):**
  - **The fail-closed build** was `9ef74ebd`. `marshell-reviewer` found no regression against d39a398b. It found one Important gap: a `$(` inside a comment opened a substitution that wasn't real, so a `<<` after it raised nothing. The writer fixed it in `3bacbed2`.
  - **The fourth read died on the weekly limit** on 2026-12-01, with its sweep done but not judged. It was then about 251k tokens deep, and the writer about 214k.
  - **On 2026-12-03 the user said to keep each agent's task small** ("make sure that each session/subagent doesn't get too big of a task"). The lead gave the last read to a fresh reviewer, limited to the 20-line delta.
  - **The user's decisions that day:**
    - Cap a resumed agent at two fix rounds: #277, [sim 0017](../sim/0017-fix-rounds-respawn-builders-from-scratch.md) attempt 3.
    - Run #276 in a new session in its own worktree, after the fix PR merges, split into small writer spawns.
    - Keep Claude Code 2.1.335's own `claude-artifacts` MCP server on for the lead (it replaced the built-in `Artifact` tool; [engine facts](../shared/claude-code-engine-facts.md)). Only `CLAUDE.md`'s "The lead loads none" gets reworded to "no project MCP servers", added to #277 (#275 comment 7380743104).
- **The fifth fix round (2026-12-03):**
  - **The commit:** a fresh `setup-writer` fixed 3bacbed2's Important false refusal in `7d544718`. `substitutions()` now skips each comment `tokenize` reads, so an honest commit heredoc after a `#` comment holding an apostrophe or backtick passes again.
  - **The review:** a fresh `marshell-reviewer`, limited to that 27-line delta, found an Important regression against d39a398b. `tokenize`'s `#` rule marks comments where bash keeps reading: after `$(…)`'s `)`, after an escaped blank, after a `\`-newline, inside `${…}`, `$[…]` or `((…))`, and in cmd text. So `echo $(true)#$(git checkout .)` passed every role and S10 while `main` refused it.
  - **A gap that predates the branch:** the same misread passes a plain `echo $(true)#;git checkout .` on `main`.
  - **The owner's ruling:** one narrow round, then stop. Inside a comment span, a quote or lone backtick opens nothing, but a `$(…)` or backtick pair that closes inside the span is read. If the next review finds any further regression, the PR ships `3bacbed2` instead ([#265 comment 7381575594](https://github.com/Doofess/marshell/issues/265#issuecomment-7381575594)). The same writer was resumed for it, its first of two fix rounds.
- **The sixth round and the fallback (2026-12-03):**
  - **The commit:** the writer built the narrow fix as `62337bda`.
  - **The review:** a fresh `marshell-reviewer` found an Important regression against d39a398b. Where bash doesn't treat a `#` as a comment, it does open a quote after that `#`, so letting a quote open nothing there leaves `substitutions()` with the opposite quote state. Then a real `$(git …)` passes every role and S10: `echo $(true)#'\n'$(git checkout .)`, `echo $(true)#'$(' "$(git checkout .)"`, and a backtick pair across a newline.
  - **Why the class can't close:** the reviewer judged that this class can't be closed while `tokenize`'s `#` rule stays unchanged.
  - **The outcome:** by the ruling's fallback, the PR ships `3bacbed2`. Both comment-skip commits stay on branch `worktree-agent-a04a61ded52ae690f`, unmerged, and the writer is retired.
  - **The cost of the fallback:** at 3bacbed2 an honest commit heredoc after a `#` comment holding an apostrophe or backtick stays refused for the roles and asked in S10.
  - **What's left:** the honest fix needs `tokenize`'s `#` rule to match bash, a change to all seven callers' reading. It goes to #265.
- **PR #278 (2026-12-03):**
  - **The PR:** `fix-heredoc-wrapped-shell` merged `3bacbed2` as `51863bd7`, and PR #278 opened. The test runner's CI checks were green, and so was GitHub CI (36m).
  - **Pre-merge round 1:** five findings, all verified by the lead's probe. Four are holes `main` already has:
    - a heredoc fed to a shell inside `"$(…)"`, which the PR's own comment wrongly said the substitution reads;
    - a wrapper whose option takes a value, so that even a plain `nice -n 10 git push origin main` passes every guard on `main`;
    - `bash -c 'bash' <<A`;
    - ANSI-C `$'…'`.
  - **The one new finding:** a false refusal from `inBraces`, `echo "${x:-it's}"; cat <<EOF`.
  - **The owner's ruling:** fix only the PR's own finding (and the wrong comment), and file the four on #265. The open forms are suggested as a guard-parser slice rather than more patch rounds. A fresh `setup-writer` took the fix.
  - **The fix was wrong:**
    - **The commit:** `76ea0e12` read a `'` inside a double-quoted `${…}` as text.
    - **The review:** a fresh `marshell-reviewer` showed in Git Bash 5.3.15 that bash reads that `'` as a quote. So the "false refusal" was a bash syntax error that runs nothing, and the change reopened `echo "${x:-'}'"<<A"}"`, which bash runs.
    - **The revert:** the same writer reverted the logic in `fb027a59`, keeping the comment fix with a one-line reason and adding pin tests. It merged as `2325257a`.
  - **Round 2:** five findings, all passing on `main` the same way, including `${x:-$(echo })<<A}`, a `}` inside `$(…)` within an open `${`. No code changed. The findings went to #265 with the rest ([comment 7386426173](https://github.com/Doofess/marshell/issues/265#issuecomment-7386426173)).
  - **The merge:** #278 merged on 2026-12-03 as Doofess/marshell@2379d4fb. [SIM 0005](../sim/0005-text-guards-get-bypassed.md) attempts 9 and 10 are observed. Next: #276, in a new session in `.claude/worktrees/setup-276`.
  - **Cleanup (2026-12-03, with the user's OK):**
    - The two dropped comment-skip commits (`7d544718`, `62337bda`) were pushed to origin as `archive/265-comment-skip`. Their local branch `worktree-agent-a04a61ded52ae690f` is deleted, so that name above is now a dead pointer.
    - The three agent worktrees and their branches are removed, along with the probe scratch folders.
    - GitHub deleted `origin/fix-heredoc-wrapped-shell` on merge.
    - The lead worktree `fix-heredoc-wrapped-shell` stays until its session ends.
    - The setup-276 worktree was made from `origin/main` at `2379d4fb`.
- **#276 item 2:** the fixture helper in the hook tests' shared code, so the reviewer's guard gets no new path rule ([comment 7319272474](https://github.com/Doofess/marshell/issues/276#issuecomment-7319272474)).
- **#276 starts (2026-12-03, a new session in `.claude/worktrees/setup-276`, branch `setup-276` off `2379d4fb`).** The user's decisions ([#276 comment 7387327158](https://github.com/Doofess/marshell/issues/276#issuecomment-7387327158)):
  - **Item 1's round budget takes #278's narrowing:** a guard-parser PR fixes only findings it introduces; holes `main` already has go to #265 from round 1.
  - **Item 4 added:** a bash cross-check in the hook tests, on item 2's helper, its own writer task after item 2 ([sim 0005](../sim/0005-text-guards-get-bypassed.md) attempt 11).
  - **A retro** on the `setup-writer` session that built `76ea0e12` (subagent `agent-a08b1f265f5a33d2d` of lead session `4ad07863`), before #276's briefs.
  - **Cleanup:** the lead worktree `fix-heredoc-wrapped-shell` and its local branch are removed.
- **The retro on `76ea0e12` (2026-12-03, the user's `/mattpocock-skills:retro`).** A claim about bash went from the round-1 `/code-review high` finding to the lead's brief to the writer, and none of the three ran bash. The lead's "verification" probe only compared the guard with itself. Sources: lead session `4ad07863` and its subagents (listed in [sim 0024](../sim/0024-tool-behaviour-claims-pass-unproved.md)). The user's decisions:
  - **#276 item 4 checks both directions:** honest test commands must also parse and run in bash ([#276 comment 7388733496](https://github.com/Doofess/marshell/issues/276#issuecomment-7388733496); [sim 0005](../sim/0005-text-guards-get-bypassed.md) attempt 11, revised).
  - **One triage line in claude-setup's `pre-merge-review`:** a claim about another program is settled by running it ([Doofess/claude-setup#148](https://github.com/Doofess/claude-setup/issues/148); [sim 0024](../sim/0024-tool-behaviour-claims-pass-unproved.md) attempt 1).
  - **Lower-severity notes, no file change:** the writer issued almost every call twice (wrong working folder first, since the lead's brief named the lead's worktree path), and the reviewer ran `pnpm test:claude` on top of the two files it covers. Builder briefs name no worktree path, and reviewer briefs ask for one suite run.

- **#276's build (2026-12-03):**
  - **Items 1 to 3** merged into `setup-276` as `3de1dde8`, `b961e121` and `84f173ee`. Item 2's kit is `.claude/hooks/test-kit.mjs`. A gap it found, git through `node -e` or `python -c`, went to #265 (comment 7389618662).
  - **Item 4, the bash cross-check:**
    - `marshell-reviewer` failed `d6b5f8c0` with three sandbox findings. A fresh writer fixed them in `5e21ec37`, taking over from the first writer, which was about 208k tokens deep.
    - The resumed reviewer failed `5e21ec37` with two new escapes.
    - The user ruled parse-only ([sim 0005](../sim/0005-text-guards-get-bypassed.md) attempt 11, revised again). The reviewer's four blind-spot forms went to #265 (comment 7392469529).

- **PR #279 (2026-12-03 to 2026-12-04):**
  - **Local checks:** CI's list passed on `82483d58`. The first `cargo test` lost 6 `github_api` tests to the known load flake while #277's writer ran its suite; a quiet rerun passed 4946 with 7 ignored.
  - **Pre-merge round 1:** 2 Important findings and 4 nits.
    - **The parse check:** it passed commands to Git Bash as arguments, and Git Bash rewrote any command without a space. The lead proved it before briefing: `echo'unclosed` passed `bash -n` that way, and failed on stdin. It now sends commands on stdin.
    - **The junction line:** it lacked the no-junction clause, and it now has it.
    - **Three nits fixed:** the Flow pointer's section, the kit's inherited global git config, and option-like ref names.
    - **One nit not changed:** temp-folder probe repos.
  - **Round 2:** 7 nits. The user chose to merge and file leftovers, on [#280](https://github.com/Doofess/marshell/issues/280), including whether `lib.mjs` and `guard-files.mjs` join the budget's file list.
  - **The merge:** #279 merged as Doofess/marshell@558475f3 and closed #276. The bypass-half commits `d6b5f8c0` and `5e21ec37` are in `main`'s history through item 4's branch.
  - **Next:** #277, built at `a3b44f05` on top of `setup-276`, gets its own PR.

- **PR #281, #277 (2026-12-04, a new lead session in #277's agent worktree, from a handoff):**
  - **Local checks:** CI's list passed on `aadf262d`, run alone: `cargo test` 4946 passed, 7 ignored; `pnpm test` 8534/8534; `pnpm test:claude` 3029/3029.
  - **CI's first run** on `aadf262d` failed `changes_follows_the_shell_from_one_checkout_into_another` (`crates/core/tests/changes_api.rs:254`, kind `failed`, not `listed`). The PR changed no Rust, so the user chose one rerun, and it passed. Filed as [#282](https://github.com/Doofess/marshell/issues/282), cause unknown.
  - **Pre-merge round 1:** 6 nits. The user chose to fix three. #277's first writer couldn't be resumed, since its id wasn't in the handoff, so a fresh `setup-writer` fixed them in `bf3effb2`: "of the same kind" in place of "of the same area" (a reviewer has no area), and narrower test patterns. The other three were not changed.
  - **Round 2:** 2 Important findings and 5 nits. The same writer, resumed once, fixed three in `52f470a7`: "An agent is resumed" (the old subject, "a builder or reviewer", left out the writers), the reviewer's fix round keeping its area checks, and a stale Why comment.
  - **Round 3:** 1 Important finding and 7 nits. The Important one was not changed: a fresh agent can take over an old branch by merging it, as #276's `5e21ec37` on `d6b5f8c0` shows. The user chose to merge and file the new findings as [#283](https://github.com/Doofess/marshell/issues/283): the handover's how-to, fix-round counts at compaction, a resumed reviewer's fix range, and limits on what the lead publishes through `claude-artifacts`.
  - **The merge:** #281 merged as Doofess/marshell@f81229f3 and closed #277. It also settles #275's `claude-artifacts` item, while #275 stays open for its other items.

### Declined offers
- 2026-12-03, the retro on `76ea0e12`: a `CLAUDE.md` Flow line saying a brief states a claim about an outside program as proved (command and output) or as "prove first". Declined: the triage line proves the claim before the brief is written.
- 2026-12-03, the same retro: `setup-writer.md:56` widened from Claude Code to bash and git, and a `marshell-reviewer.md` line to check each changed guard reading in Git Bash. Declined: #276 item 4's two-way cross-check covers guard readings mechanically.
