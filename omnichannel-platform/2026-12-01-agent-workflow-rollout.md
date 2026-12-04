# 2026-12-01 omnichannel-platform agent workflow rollout

Step 3 of the [agent workflow rollout](../shared/agent-workflow-rollout.md). It started on 2026-12-01 in a fresh lead session in `C:\dev\omnichannel-platform` on the desktop PC, at Doofess/omnichannel-platform@85977d78. The user's goal that day: "do the same setup overhaul that we are doing to Marshell" ([marshell rollout](../marshell/2026-11-30-agent-workflow-rollout.md)).

## Starting state (2026-12-01, at Doofess/omnichannel-platform@85977d78)

- **The clone was current.** The desktop's checkout matched `origin/main` after a fetch: clean, no other local branches or worktrees, no open pull requests. The rollout's "push laptop work before its session" could not be checked from the desktop.
- **The repo is private.** 189 merged PRs and 17 open issues (`gh`, 2026-12-01). `deleteBranchOnMerge` is on and the default merge method is a merge commit.
- **Main is protected.** The ruleset "Protect main" (id 25596203) is active on the default branch: no deletion, no force-push, a pull request with 0 approvals, the required check `check`. Its one bypass actor is the repository admin role, with bypass mode `pull_request`. The lead's reading, not yet verified: the owner can merge a pull request past the required check, which is narrower than the rollout's "admins included".
- **Matt's plugin is not enabled.** `claude plugin list` in this checkout showed `mattpocock-skills@claude-plugins-official` 1.3.1 installed at project scope for other projects and disabled here.
- **The setup** comes from claude-setup's clean slate of 2026-11-28: `CLAUDE.md` importing `AGENTS.md` (25,283 bytes; shared with Codex), six files in `.claude/rules/`, five agents in `.claude/agents/` (`android`, `backend`, `desktop`, `omni-reviewer`, `worker`), hooks in `.claude/hooks/` (`agent-areas.mjs` holds each domain agent's folders), and vendored skills in `.claude/skills/` including superpowers.
- **No auto-memory** files existed for this project.
- **This PC:** the SessionStart note said `.claude/settings.local.json` lacks the `syncClaudeAiSkills` and `syncClaudeAiPlugins` keys and kotlin-lsp 271.2085.0 is not installed.
- **The global layer:** claude-setup's main at Doofess/claude-setup@3a7845e.

## Decisions

- **2026-12-01, the user:** the desktop's existing clone is the working copy; it matched GitHub's `main` (the user asked whether it had been cloned fresh, and the lead showed both at 85977d78).
- **2026-12-01, the user (recommended option):** Matt's plugin is turned on in its own small PR first, as marshell's PR #235 did, then `install.ps1 -Project` runs for this clone.
- **2026-12-01, the user:** slice 2's queue (Q4 to Q12) pauses until the setup overhaul finishes, "and then we change the future planning to match the new setup better. as asked for Marshell". The road-map rework is part of this step's grilling, as in marshell's.
- **2026-12-01, the user (recommended option):** the closing `/setup-review` gets 3 rounds, as for marshell and claude-setup.
- **2026-12-01, the user (recommended option):** this PC's gaps are fixed now. The lead created `.claude/settings.local.json` with `syncClaudeAiSkills` and `syncClaudeAiPlugins` false (the clone had none, and no `node_modules` either), ran `setup:kotlin-lsp` and `pnpm install` in the main checkout, and installed gitleaks with winget after the project's pre-commit hook refused a wiki commit without it (the hook judges whichever repo a commit targets).

## Matt's plugin (2026-12-01)

- **Built:** PR #239 by `worker` on branch `setup/matt-plugin` (head bb9fdfac): the `enabledPlugins` line in `.claude/settings.json`, a `tools.md` bullet, a WORKLOG entry and the manifest.
- **Six hook tests fail on this PC on main itself** (85977d78, `pnpm test:hooks`: 242 pass, 6 fail, confirmed by the lead): `guard-bash` "denies an absolute path outside cwd", three `lib.resolveRepo` cases (a leading `cd`, `git -C`, Git Bash `/c/...` paths) and two `pre-commit: target repo` cases (the worktree a leading `cd` names, `/c/...` paths). All are path handling; CI runs `pnpm test:hooks` too. Not diagnosed yet; a grilling agenda item, since the pre-commit hook may judge the wrong repo on this PC.
- **Pre-merge review round 1** (`/code-review high`, bb9fdfac): 7 findings. Checked against the plugin: the phase skills the bullet names carry `disable-model-invocation: true` in 1.3.1; tdd, diagnosing-bugs, pr, code-review, research, prototype, codebase-design, domain-modeling, grilling, writing-for-agents and a few others stay model-invocable. A bare `code-review` still runs the built-in (engine facts). **The user decided** (recommended options): the overlap of Matt's model-invocable skills with superpowers stays until the grilling; a session-start warning for a clone with the plugin enabled but not installed goes to the rollout spec. Prose fixes (the `tools.md` header names the exception, `CLAUDE.md:53`'s "no install" sentence removed, the WORKLOG entry's verification and references) went back to the resumed worker: ce3da2dc, then fd5cecb4 (the entry no longer called `CLAUDE.md` unchanged).
- **Round 2** (fd5cecb4): 5 findings, none changed. Two repeated round 1's (the phase skills are guarded by their frontmatter). A worktree runs with the plugin, since a project-scope install covers every checkout under the main one (marshell's evidence, 2026-11-30). `STATUS.md:345` is a dated 2026-11-29 line. **The user decided** (recommended option): `tools.md:28`'s "vendor it or add it to `.mcp.json`" rule and `CLAUDE.md:54`'s "Once per PC" line (no `install.ps1 -Project`) wait for the rollout's rewrite of both files; merge now. **For the grilling agenda:** those two lines, the plugin's pin (the marketplace updates it without a PR; marshell's same known limit), the session-start warning, and what `STATUS.md` becomes.
- Recorded at fd5cecb with the verdicts of both rounds; auto-merge on with `--match-head-commit`.
- **Merged** as Doofess/omnichannel-platform@dbe7ce5b (2026-12-01 10:26 UTC; CI `check` passed in 16m59s). The lead fast-forwarded the main checkout and ran `install.ps1 -Project C:\dev\omnichannel-platform` (claude-setup@3a7845e): "installed … at project scope for C:\dev\omnichannel-platform", all checks passed; `claude plugin list` then showed it enabled.
- **The lead's miss in round 2:** `.claude/rules/docs.md` (a path rule, loaded only when a docs file is read) says "`docs/STATUS.md` gets one line per change", so round 2's STATUS finding held and the "not changed" verdict, which reasoned only from the dated line, was wrong. The STATUS line for #239 goes into the rollout branch's first docs commit. Lesson: check a docs finding against `docs.md` too.
- **Rollout worktree:** `C:\dev\omnichannel-platform\.claude\worktrees\agent-rollout`, branch `agent-rollout` from dbe7ce5b, `settings.local.json` copied, `pnpm install` run by the lead.
- **Cleanup** (the user's OK, 2026-12-01): `git worktree remove` of `matt-plugin` and `git branch -d setup/matt-plugin` (GitHub had deleted the remote branch). The folder stayed behind holding only ignored `node_modules` under the root, `apps/` and `packages/` (2,156 junctions, none pointing outside it, by a PowerShell scan), and was deleted with `Remove-Item -LiteralPath … -Recurse -Force`. The same leftover pattern as marshell's worktrees.

## Next session (set 2026-12-01)

The session starts in `C:\dev\omnichannel-platform\.claude\worktrees\agent-rollout` and runs, in order: the user types `/mattpocock-skills:setup-matt-pocock-skills` (GitHub Issues, the default triage labels, single-context, per the rollout's 2026-11-29 decision), then `/mattpocock-skills:grill-with-docs`. The lead's grilling agenda, drawn from the sections below (nothing in it decided yet):

1. **The road map rework, the user's main goal** (as for marshell): slice 2's Q4 to Q12, the launch gates, the older open choices and the 17 open issues, reshaped for Matt's chain (marshell chose a pinned road-map issue with one slice issue each and native "blocked by" edges).
2. **Work tracking and memory:** what `STATUS.md`, `WORKLOG.md` and `COLLABORATION.md` become against GitHub Issues and the wiki (the global rule puts project history in the wiki); whether `DECISIONS.md` (D001 to D556, cited everywhere) stays the ledger beside or instead of `docs/adr/`; a `GLOSSARY.md` with the Hebrew and English domain terms; `AGENTS.md`'s Codex framing now that Codex has stopped (`COLLABORATION.md:74`).
3. **Builder areas:** today's per-app agents against the history (75 Android-desktop pairs under D431, strings and generated files riding along with slices); who owns the shared files (`Generated.kt`, `openapi.json`, the string catalogs, `AppRoot.kt`, `apps/api/src/app.ts`, `bridge.ts`).
4. **New roster agents:** merger, test runner (CI's `check`: typecheck, `test:hooks`, `test`, `test:desktop`, Supabase `test:db`, `test:api`, plus the Android gate), scout, live checker (desktop through Chrome DevTools; Android through an emulator?), docs and setup writers; models and efforts.
5. **Superpowers out or in:** its vendored folder, SessionStart hook and the CLAUDE.md flow, against Matt's `tdd`, `diagnosing-bugs` and `code-review` (the interim overlap the user left for this grilling).
6. **The lead builds nothing** (`CLAUDE.md:19`, `:43`, `:47` as of 85977d78).
7. **Running agents:** three to four at once, each writer in its own worktree (`isolation: worktree`, `worktree.baseRef: "head"`, `pnpm install` per worktree); one local database reset at a time; the generators running alone.
8. **MCP servers:** `whatsapp_biz` (OAuth) in `.mcp.json` for the lead or in an agent's frontmatter; Context7 per agent.
9. **Guards and levers:** the pre-merge gate with `Monitor`; role git guards; an after-edit check; `maxTurns`; `omitClaudeMd`; the 39.7 KB each subagent loads (`AGENTS.md` alone 25 KB).
10. **The ruleset's admin bypass** on pull requests against the rollout's "admins included".
11. **PR #239's leftovers:** `tools.md:28`'s rule, `CLAUDE.md:54`'s "Once per PC" line, the plugin's pin, a session-start warning when the plugin is missing, the STATUS line for #239.
12. **The six hook tests that fail on this PC** (path handling; the system temp folder here is the short path `C:\Users\HOMEOF~1\…`, which may be the cause; not diagnosed).
13. **Closing:** `/setup-review`, 3 rounds (decided 2026-12-01), then everything on GitHub main so the laptop can install and continue.

## The setup against the global layer (as of Doofess/omnichannel-platform@85977d78; read 2026-12-01 by an Explore agent)

The grilling agenda. Line numbers are in the project's files at that commit; "judgement" marks the agent's reading.

- **Parallel cap.** None set. `CLAUDE.md:41` runs dispatches in parallel only when their files don't overlap, lets one reset the local database, and runs the generators alone. The global rules say three to four in the background.
- **Planning method.** All superpowers: `CLAUDE.md:15-21` (writing-plans into `docs/superpowers/plans/`, executing-plans by default, subagent-driven-development with a `.superpowers/sdd/` ledger, then `omni-reviewer`). The vendored superpowers SessionStart hook (`.claude/skills/superpowers/hooks/hooks.json:3-14`) loads `using-superpowers` in every session. `android.md:10`, `backend.md:10` and `desktop.md:11` preload superpowers' TDD. No `docs/agents/`, `GLOSSARY.md`, `docs/adr/`, `## Agent skills` block or Ticket routing.
- **Workflows.** No file mentions the Workflow tool.
- **MCP servers.** `.mcp.json:3-10` gives `whatsapp_biz` and `context7` to the lead; `settings.json:178-180` approves only `context7`. The domain agents reach Context7 by `tools: mcp__context7__*`, not their own `mcpServers:`; `desktop.md:13-21` already carries chrome-devtools in its frontmatter.
- **Memory.** No file mentions the wiki. `CLAUDE.md:9` and `AGENTS.md:7`, `:90` keep project history in `docs/WORKLOG.md`, `docs/DECISIONS.md` and `docs/STATUS.md`.
- **Who builds.** The lead builds: `CLAUDE.md:19` (executing-plans by default; only a task that edits more than a couple of files is dispatched), `:43` (the lead runs the tests), `:47` (the lead makes worktrees by hand from origin/main).
- **Gates.** The pre-merge gate is in the `Bash` and `PowerShell` matcher groups (`settings.json:35`, `:74`), without `Monitor`, fail-open as in claude-setup. `environment.md:36` names `/code-review high` bare, which turns ambiguous once Matt's plugin brings its own `code-review`. `guard-bash.mjs` covers `Bash|PowerShell` only; the agents' `agent-scope` hook covers `Edit|Write|NotebookEdit` and fails closed (`android.md:20`).
- **Isolation.** No agent has `isolation:`, and `settings.json` has no `worktree.baseRef`. `.worktreeinclude:1` lists only `.claude/settings.local.json`. `agent-areas.mjs:90` already judges a file against its own worktree's top level.
- **Codex.** `AGENTS.md:1` and `docs/COLLABORATION.md:1` are titled for Claude and Codex, but `COLLABORATION.md:74` says Codex no longer works in this repo. The last Codex WORKLOG entry is 2026-10-20 (`docs/WORKLOG.md:262`).
- **The roster** (agent files at 85977d78; none sets `omitClaudeMd`, `maxTurns`, `isolation`, `permissionMode` or `memory`):
  - `android`, `desktop`: Sonnet at high; Read, Edit, Write, Grep, Glob, Bash, PowerShell, LSP, Skill, Context7 (desktop also chrome-devtools); frontend-design, superpowers TDD and verification preloaded; the `agent-scope` hook.
  - `backend`: Opus at high; the same tools; supabase-postgres, TDD and verification preloaded; `agent-scope`.
  - `worker`: Sonnet at medium, no tools list (every tool), no hooks.
  - `omni-reviewer`: Opus at xhigh; Read, Grep, Glob, Bash, LSP; no git guard.
  - Git rules are text only (`android.md:35`, `backend.md:37`, `desktop.md:51`, `worker.md:13`); no hook guards git per role.
- **Missing** against claude-setup's and marshell's rosters: a merger (here the lead merges, `environment.md:36`), a scout, a test runner, a live checker (the `desktop` agent does live checks, `desktop.md:42-46`; Android has none), docs and setup writers (`worker` covers them), role git guards with `Monitor`, an after-edit check hook, `maxTurns`.
- **Instruction bytes per subagent:** `CLAUDE.md` 6,495 + `AGENTS.md` 25,283 + `environment.md` 2,819 + `tools.md` 5,150, about 39.7 KB (marshell's was 27.7 KB), plus path rules on file open and preloaded skills (about 16 KB for `desktop`). `AGENTS.md:7` also sends every session to read `COLLABORATION.md` (18,738 bytes) and other docs.

## How work is tracked (as of 85977d78; read 2026-12-01 by an Explore agent)

- **`docs/DECISIONS.md`**: a table ledger, D001 to D556, cited across the repo, issues and PRs. The agent's judgement: keep it; a `docs/adr/` beside it would split the citation scheme.
- **`docs/STATUS.md`** (349 lines): one bullet per plan, S-slice or Q-row; its header is dated 2026-10-28 and many lines lag the merges (plans 14 to 22 "not built", "Next step" pointing at done plans).
- **`docs/WORKLOG.md`** (9,441 lines): about 224 Claude entries and 4 Codex ones; the recent ones are all Claude.
- **`docs/COLLABORATION.md`**: the handoff format and a P-row ownership table last used 2026-10-19 (Codex claims).
- **Plans:** 115 files in `docs/superpowers/plans/`, 6 specs. About 38 merged plans still have only unticked boxes, so plan files can't tell done from pending. No `.superpowers/sdd/` ledgers are tracked.
- **Labels:** GitHub's defaults only; no triage labels.
- **Open issues** (17, all by the owner, every comment by the owner, all unlabelled): all are review leftovers, none a feature. #238 (status-bar icons follow the phone's dark mode), #237 (date picker, PR #235), #236 (register reveal, PR #234), #232 (Q1: legacy name inputs and SQL overloads, waits for the installed apps), #228 (S31 search), #226 (`providerKindFor` ignores the acting branch, a bug), #225 (phone calendar title), #209 (bidi at sentence edges), #205 (S07), #202 (S06), #198 (S08 role icons), #195 and #194 (branch chooser, apps and server halves, possibly stale), #192 (`GET /operations/{id}` ignores the acting role, security-adjacent), #189 (city field), #172 (member-import's tunnel skips `--confirm`), #85 (desktop installer minors; STATUS:110 says PR #87 fixed them, still open).

## Future plans (as of 85977d78; read 2026-12-01 by an Explore agent)

- **Slice 2** (`docs/superpowers/plans/2026-11-22-changes-slice-2.md:41-78`, 36 rows): S01 to S36, W1 to W3 and Q1 to Q3 built. Queued, phone-only (D534, so no D431 pair), one at a time in D556's order with the Android gate and no hand check: Q4 solid surfaces (D546), Q5 ripple and flat buttons (D547), Q6 snackbar (D548), Q7 rounded list groups (D550), Q8 extended add button and full-page forms (D549), Q9 month swipe (D551), Q10 birth-date picker (D553), Q11 predictive back (D552, tried with the user), Q12 Google Sans with Hebrew (D554, licence check). Then one hand check of the whole slice file. No plan file exists for Q4 to Q12.
- **Waiting on the user:** the slice hand check (many S-rows); S02's check; Hebrew drafts and rulings in D517 to D530; `compileSdk` 37.1 for BOM 2026.11.01 (D555 note, `DECISIONS.md:1183`), not installed here or in CI.
- **Launch gates** (`docs/pilot/LAUNCH_READINESS.md`, all unticked but O17): Windows W1 to W3 (signing, installer, auto-update); operations O1 to O18 (support, backups, keys, hosted Auth, push, worker host, deploy); O11 passkeys stubbed; store and brand O19 to O26 and D445 notices; privacy O28, O29; O30 TLS check; Meta business verification and the `gymbro_verify_code` template.
- **Older open choices:** `docs/pilot/DATA_MODEL_AND_API.md` §8 rows Q01 to Q19 (a numbering clash with slice 2's Q1 to Q12) and `END_TO_END_AUDIT.md:75-99`, much of it overtaken by later decisions.
- **Outside the pilot** (preserved, not authorised): classes, employee scheduling, hours display and announcements, gate/QR entry, promotions, the main application, payments.
- **Stale text found:** STATUS's header and "Next step", the WORKLOG tail ("then Q4" after PR #235 merged), Twilio/SMS text superseded by D200.

## Merged-PR history for sizing the roster (189 PRs, #1 to #235, 2026-10 to 11-30; read 2026-12-01 by an Explore agent)

Areas from `gh pr list --json files` (capped at 100 files per PR, so 34 PRs are floors; `FILE_MANIFEST.json` left out), kinds from titles, review rounds from branch commit subjects. Thirds by PR number: #1-69, #70-144, #145-235. All approximate.

- **Mix:** 108 build slices, 33 docs/plan only, 28 fix/maintenance, 15 CI/deploy/release/operator tooling, 5 Claude Code setup (23, 62, 63, 110, 229).
- **Areas, PRs by third:** `docs/` 170 (51, 60, 59); `apps/android` 103 (18, 38, 47, rising); `apps/api` 84 (33, 22, 29); `apps/desktop` 82 (11, 29, 42, rising); `packages/strings` 54; `tests/integration` 49; `supabase/migrations` 45 (20, 9, 16); `packages/api-contract` 43; `packages/booking-domain` 34 (20, 7, 7, falling); `packages/api-client` 22; `packages/client-core` 17; `.claude` 17; `scripts` 16; `.github` 9 (none in the last third); `packages/branch-setup` 7, `member-import` 6.
- **Slices cross areas.** 120 of 189 touch two or more code areas. Android and desktop together: 75 (8, 26, 41), the D431 pairs; android alone 28, desktop alone 7. 44 touch android, desktop and the API; 55 the API plus a client. Backend pairs: API + migrations 44, API + integration tests 43, API + contract 42.
- **Generated files ride along with slices:** `openapi.json` changed in 27 PRs (26 also touch both clients and the API), `strings/Generated.kt` in 63; the generator scripts themselves in only 4 (87, 160, 183, 216).
- **Recurring jobs:** Android builder (103 touching; 65, 66, 67, 69, 94, 117); desktop builder (82; 101, 130, 139, 173); backend (84 API, 45 migrations; 1, 2, 3, 19, 98, 193); migrations with RLS tests (24; `rls.test.ts` in 21); strings and Hebrew copy (54); plans (97 PRs add one); research docs (8); staging and deploy (about 15); live or hand checks rare in commit subjects (about 4; 104, 177, 178).
- **Review fix rounds:** 105 PRs have a commit with "review" in its subject; 67 have two or more, 40 three or more (by third, two or more: 11, 19, 37). Most: #230 11, #183 and #67 10, #224, #145, #144, #69 8.
- **High-risk reach:** migrations/RLS 45; sign-in work 40 by path (98 to 103: the server, both clients, Supabase Auth removed); booking concurrency 39 (20 in the first third; 9 migrations name an exclusion constraint); branch isolation in 114 and 182 to 196.
- **Most-touched shared files:** `docs/WORKLOG.md` 166, `docs/STATUS.md` 155, `docs/DECISIONS.md` 123, `Generated.kt` 63, `docs/FRONTEND_PLAN.md` 57, `catalog.he.ts` 50, `catalog.en.ts` 47, `DATA_MODEL_AND_API.md` 46, `AppRoot.kt` 30, `Endpoints.kt` 29, `apps/api/src/app.ts` 27, `bridge.ts` 27, `openapi.json` 27, `rls.test.ts` 21.
- **Too small for an agent:** dependency bumps, issue clean-ups, flake fixes (56, 61), the five setup PRs, `branch-setup`, `member-import` and `.github`.
- **The agent's reading:** the work is full-stack and shifting to the clients; a builder per layer would split about 75 Android-desktop pairs.

## Matt's per-repo setup (2026-12-01, the lead in the `agent-rollout` worktree)

- **The user's answers** to `/mattpocock-skills:setup-matt-pocock-skills`, each the recommended option: GitHub Issues; the default triage labels; single-context (one root `GLOSSARY.md`, made lazily); decisions stay the D-rows in `docs/DECISIONS.md`, with no `docs/adr/` (so `docs/agents/domain.md` maps "write an ADR" to "add the next D-row"). After the lead raised [sim 0012](../sim/0012-gh-prints-less-in-an-agent-shell.md) and [sim 0013](../sim/0013-outside-text-reads-as-the-owners.md), the user had the tracker doc match marshell's (issue reads keep `author` and each comment's `authorAssociation`).
- **Built** by `worker` as Doofess/omnichannel-platform@95edb1d8 on `agent-rollout`: `docs/agents/{issue-tracker,triage-labels,domain}.md`, `CLAUDE.md`'s `## Agent skills` between `## Tools` and `## Compact instructions`, a WORKLOG entry and the manifest. `triage-labels.md` went CRLF to LF, because the commit hook flags CRLF as trailing whitespace. The lead checked each file against its source. PR #240 opened.
- **Labels** `needs-triage`, `needs-info`, `ready-for-agent` and `ready-for-human` created by the lead with claude-setup's colours; `wontfix` existed.

## Grilling round 1 (2026-12-01, `/mattpocock-skills:grill-with-docs`)

The user's answers, each the lead's recommended option:
- **Road map:** a pinned "Road map" issue, one GitHub issue per future slice as its sub-issues, ordered by native "blocked by" edges; plan files stop listing future work.
- **Builders: clients + server.** A clients builder owns Android, Windows and `packages/strings`, so a D431 pair is one ticket; a server builder (Opus) owns the API, Postgres/RLS, the domain and the OpenAPI contract. A vertical ticket splits at most in two, server first, linked by "blocked by". Chosen over marshell's product areas because this repo is organised by layer and the contract is the seam both apps consume.
- **Superpowers is removed:** the vendored folder, its SessionStart hook, `CLAUDE.md`'s writing-plans/executing-plans/SDD flow and the agents' preloads. Matt's `tdd`, `diagnosing-bugs` and `code-review` take over; frontend-design stays; the 115 plan files stay as history.
- **The lead builds nothing** (`CLAUDE.md:19`, `:43`, `:47` as of 85977d78 go); it keeps lookups and one-line doc fixes.
- **Parallel:** three to four at once, each writer in its own worktree (`isolation: worktree`, `worktree.baseRef: "head"`, `pnpm install` per worktree), with machine-wide locks for the local Supabase stack (db reset, `test:db`, `test:api`) and the Android gate, one slot each until a measured run.
- **Ruleset bypass removed:** the lead ran `gh api -X PUT repos/Doofess/omnichannel-platform/rulesets/25596203` with `bypass_actors: []` on 2026-12-01; the reply showed "Protect main" active with rules deletion, non_fast_forward, pull_request, required_status_checks and no bypass actors.
- **AGENTS.md** stays the shared rules file; the Codex framing goes. Slimming it is a later question.
- **Glossary entries** carry the canonical English term and the Hebrew word the app shows.

## Grilling round 2 (2026-12-01)

The user's answers, each the lead's recommended option:
- **`agent-rollout` is the rollout's integration branch** and #240 its PR, merged after the setup-review rounds. The rest goes through `/to-spec`, `/to-tickets` and `/implement-spec` there, `worker` building until the new roster exists.
- **`STATUS.md`, `WORKLOG.md` and `COLLABORATION.md` freeze** with a dated header: status lives in the road-map issue, handoffs in PR bodies, history in this wiki. `AGENTS.md` and `docs.md` drop the per-change STATUS line and WORKLOG entry. `DECISIONS.md` stays the live ledger. (PR #239's pending STATUS line is moot.)
- **Roster:** merger, test runner, scout, live checker, docs writer and setup writer join the clients builder, the server builder and omni-reviewer; `worker` retires.
- **One PR per spec:** tickets merge into the spec's integration branch; one PR to main with "Closes #N" for the spec and every ticket and pre-merge-review; minors go to Known limits and one leftovers issue labelled `needs-triage`; the lead closes the slice issue.

## Findings during the grilling (2026-12-01)

- **The six hook tests** (agenda item 12), diagnosed by an Opus agent at 95edb1d8: a test bug. `tmpDir()` (`.claude/hooks/test/_helpers.mjs`) expands `C:\Users\HOMEOF~1` to `C:\Users\Home Office` and the six tests interpolate it unquoted (`lib.test.mjs:27,32,40`, `pre-commit.test.mjs:135,152`, `guard-bash.test.mjs:157`), so the parser splits at the space. CI's ubuntu temp path has no space. In real use the pre-commit hook judges the right repo (both sides go through `git rev-parse --show-toplevel`).
- **A real guard gap** found on the way: `migrationStatus` in `.claude/hooks/lib.mjs` compares the long repo path from git with an unresolved 8.3 short path, so `rm` or an Edit of an applied migration through `C:/dev/OMNICH~1/...` is allowed by guard-bash and guard-files (the long path is denied). `agent-areas` resolves real paths first and is not affected. Proposed fix: resolve the nearest existing parent with `realpathSync.native` (move `realFolderOf` from `agent-areas.mjs` into `lib.mjs`), with a Windows-only short-path test. Matches [sim 0009](../sim/0009-guard-reach-has-gaps.md).
- **No Android SDK on the desktop** (default path absent, `ANDROID_HOME` unset) and CI (`.github/workflows/ci.yml` at 95edb1d8) does not run the Android gate: Android changes are built and tested only on the laptop.
- **Dependabot:** the push on 2026-12-01 reported 21 alerts on main (7 high, 11 moderate, 3 low).
- **Plugin pin** (Claude Code docs read by claude-code-guide, 2026-12-01): a github/git marketplace in `extraKnownMarketplaces` can pin a full SHA in `ref` (v2.1.324+) and plugin entries take `ref`/`sha`; whether the reserved `claude-plugins-official` can be pinned is not documented; `autoUpdate` is per marketplace, not per plugin; no documented hook detects an enabled-but-missing plugin (the `/plugin` Errors tab shows it).
- **Road-map catalogue** (Sonnet agent, read-only): eight slices proposed: (1) slice-2 Android look Q4-Q12, absorbing #238, #237, #236, #225; (2) slice-2 hand check and close-out, absorbing #198, #202, #205, #209; (3) hygiene and security debt (#172, #192, #194, #226, #228, #195's rest, #189's retry, #232 later); (4) launch build items needing the user's answers (account deletion, passkeys, challenge numbers, review account, privacy text); (5) outside parties (Meta, Apple/Google, the name, production, signing); (6) counsel and accessibility; (7) cutover and release; (8) beyond the pilot. #85 closable once its two live checks move to W3; #189 retitle, #195 shrink. §8's Q01-Q19 clash with slice 2's Q1-Q12 (suggested "OQ"). It found no pending list behind "Hebrew rulings D517 to D530".
- **Glossary survey** (Sonnet agent, read-only): 56 concepts and 16 ambiguities, worst first: workout/session/credit; member/trainee/client; whether a tour is an appointment; "activity"; notice and reminder; slot/window/week; move/hand-off/cancel and the one Hebrew word for both; provider; manager; organization/company/chain; fitness manager's Hebrew; package kind; appointment words in Hebrew; admission and approval; colour; card.

## Grilling round 3 (2026-12-01)

The user's answers, each the lead's recommended option unless noted:
- **Generators follow their source** (the user: "option 1. we also need to plan one for swift ui, once i have my MAc"): the server builder changes the contract and runs `openapi:generate`/`openapi:kotlin`, committing their output in the client folders (generated files only); the clients builder owns `packages/strings` and runs `strings:kotlin`; hand-written files belong to one side, the other asks through a ticket.
- **iOS:** a road-map slice "iOS app (SwiftUI)" blocked by "Mac available", adding its own iOS builder that runs on the Mac, a Swift output for the server's generators, and D431 pairing widened to iOS. Nothing built now.
- **Android verification:** an Android job in CI running `scripts/android-gate.sh`, made required, and the Android SDK plus an emulator installed on this desktop for the test runner and live checker.
- **Hook fixes** go into the rollout spec for the setup writer: quote the six tests' paths; `migrationStatus` resolves short paths (a Windows-only short-path test first). An attempt on [sim 0009](../sim/0009-guard-reach-has-gaps.md) once built.
- **Models as drafted:** clients builder Sonnet high; server builder Opus high; omni-reviewer Opus xhigh; setup writer Opus high; docs writer Sonnet medium; scout, live checker, merger Sonnet medium; test runner Haiku low.
- **Reviews:** omni-reviewer on each high-risk ticket (migrations and RLS, booking concurrency and overlaps, sign-in and sessions, branch isolation and permissions, credits) before the merger; Matt's code-review on the spec branch before the PR; then pre-merge-review.
- **Live check once per spec** on the integration branch after every ticket merged, before the end review; builders mark "needs a live check"; a failure becomes a fix ticket for that builder, failing test first; checks needing the user's hands stay with the user and the lead.
- **MCP:** context7 into the builders' and scout's frontmatter; chrome-devtools to the live checker only; `whatsapp_biz` stays in `.mcp.json` for the lead (OAuth through `/mcp`, every Meta change needs the user's go-ahead).
- **Research** in `docs/research/`: the scout's dated note on its own branch, taken into the spec's integration branch by the merger, linked from the issue.
- **Plugin pin:** a known limit, as in marshell.
- **Instruction weight:** the merger, test runner, live checker and scout set `omitClaudeMd`; `AGENTS.md`'s product sections that repeat `docs/pilot/README.md` and the D-rows shrink to pointers.
- **Guards:** claude-setup's set: the pre-merge gate on `Monitor` too, role git guards (builders commit only on their ticket branch, only the merger merges into the integration branch), `maxTurns` on every agent, an after-edit check; each with a one-line reason, designed lever by lever in the spec and proven live.
- **Road map slices** as the catalogue proposed, with a slice 0 "Agent setup rollout" blocking all: 1 slice-2 Android look Q4-Q12 beside 3 hygiene and security debt (plus the 21 Dependabot alerts); 2 slice-2 hand check and close-out after 1; 4 launch build items; 5 outside parties, started early; 6 counsel and accessibility feeding 4 and 5; 7 cutover and release after 4 to 6; iOS after "Mac available"; classes, scheduling, hours, QR, promotions and POS/CRM as "Later" lines.
- **Q4 is on the laptop, unpushed** (the user, 2026-12-01); it is pushed before slice 1 starts and slice 1 picks up from it. #238 was found by Q4's whole-branch review on emulator screenshots.
- **Slice 1 skips the grilling** and builds Q5-Q12 in the slice file's table order.
- **Issue clean-up:** close #85 after moving its two live checks into LAUNCH_READINESS W3; retitle #189 (retry only); trim #195 to what PR #196 left; every other open issue goes under its slice issue as "Absorbs"; DATA_MODEL §8's Q01-Q19 become OQ01-OQ19.
- **Overtaken:** the agenda's "Hebrew drafts and rulings in D517 to D530" (this page, "Future plans"): D517-D530 are all decided and built (`docs/DECISIONS.md:676-689` at 95edb1d8); nothing is pending there.

## Grilling round 4: the glossary (2026-12-01)

The user's answers to the 16 ambiguities of the glossary survey (and four follow-ups), each the lead's recommended option. Glossary entries carry the canonical English term and the Hebrew word the app shows (round 1).
- **Session credit** is the countable unit a package holds; **session** alone is a trainer appointment; "workout" and bare "credit" are avoided in prose; code names stay.
- **Member** = a person with a member record at a branch; **trainee** = a member assigned to a trainer, relative to that trainer; **customer** = the organization-wide identity record behind members; "client" and "subscriber" avoided, except **client number** (D286), which keeps its name.
- **A tour is not an appointment**: its own thing (a guest recorded by name and phone, its own rules), offered by the booking form beside appointment types (D450).
- **Membership status** (active or inactive) says whether a member can be booked; **Activity** is only the tab of notifications and requests (D529); **acting role** everywhere (the English label "Active role" becomes "Acting role").
- **Notification** = a message (push plus Activity); **booking notice** = the trainer's 6-36 h minimum; **appointment reminder** (automatic, to members), **WhatsApp reminder** (the trainer's manual one), **lock reminder** (to providers before the Friday lock).
- **Availability week** (not "period"); **free window** = open bookable time; **offered start** = a start a member can pick; **standing time** = a weekly recurring time; "slot" retired in prose; code names stay.
- Verbs: **move** (change the time), **hand off** (give an appointment to another trainer), **reassign** (change a member's assigned trainer), **cancel** (remove an appointment); "delete" and "reschedule" avoided. Hebrew: move = הוזז, hand off = הועבר ל<trainer's name>.
- **Provider** = a trainer or consultant who gives appointments, never all staff; Hebrew נותן שירות, with איש צוות avoided for it.
- **Branch manager** = the one role; **manager roles** = the family (branch, vice, fitness and area manager, and the CEO); the glossary says which roles a power covers where it matters.
- **Organization** = one business running one or more branches; "company", "chain" and "tenant" avoided in prose (code names stay).
- **CEO** (מנכ״ל) is the top role's term, as the app shows it; `chain_admin` stays the code name; "chain admin" avoided in prose.
- **Fitness manager** pairs with מנהל מקצועי (the usual title in Israeli gyms).
- **Appointment type** = an editable catalog entry; **appointment kind** and **package kind** = the fixed sets in code; English copy may keep "type" for users.
- Hebrew nouns: appointment = תור; trainer session = אימון, its credit אימון too; consultant meeting = פגישת ייעוץ.
- **Admission** = staff pre-registering a phone; **desk approval** = the in-person ID check for someone without WhatsApp (D378).
- **Calendar colour** (a person's own, per appointment type or trainee) and **theme** (the organization's look, D370); prose spells "colour".
- **Profile card** (staff) and **member card** (members); "client card" dropped.
- **Copy tickets** go into road-map slice 2 (hand check and close-out), before the hand check, as clients-builder tickets: "Active role" to "Acting role"; הוזז versus הועבר ל…; the appointment form's provider label to נותן שירות; the calendar filter סוגי פגישות to סוגי תורים; the desk queue's title to "Waiting at reception"; the "client card" message; and a check whether `package.kind.other` is unused, removing it if so.

## Grilling round 5 and the end of the grilling (2026-12-01)

The user's answers, each the lead's recommended option:
- **D-rows:** every product rule the user decides (what the app does, who may do what) still gets a D-row, cited by the spec issue; setup, process and implementation choices live only in the spec issue and this wiki. `docs/agents/domain.md` (95edb1d8) maps every "write an ADR" to a D-row, so the rollout spec narrows it to product decisions.
- **Build order:** a worker puts the road map and issue clean-up on GitHub right away; then the user types `/mattpocock-skills:to-spec` for the setup rebuild (roster, superpowers out, `CLAUDE.md`/`AGENTS.md` rewrite and trim, the freeze, guards, locks, CI's Android job, the SDK and emulator, the hook fixes, `domain.md`'s D-row scope), then `/to-tickets` and `/implement-spec` on `agent-rollout`; then setup-review's three rounds.
- **Lead's rulings, open to the user:** the missing-plugin warning (decided for the rollout spec on 2026-12-01, round 2 of PR #239) is attempted in the spec, though no documented hook detects it; `tools.md:28`'s rule and `CLAUDE.md:54`'s "Once per PC" line are rewritten with those files.
- **Shared understanding confirmed** by the user on 2026-12-01 ("Yes, go ahead"), ending the grilling.
- **`GLOSSARY.md`** written by `worker` from round 4's answers and the survey's concepts: Doofess/omnichannel-platform@ac85e675 on `agent-rollout` (64 terms, 133 cited D-rows checked to exist). Hebrew left out where the app shows none (member card, profile card, theme, organization, appointment kind, booking notice, lock, offered start, guest, admission).
- **Before slice 1:** the user pushes Q4's branch from the laptop.

## The road map on GitHub (2026-12-01)

Built by `worker` the same day; the lead checked the pin, the sub-issues, the "blocked by" edges and #85's state with `gh`.
- **#250 "Road map"**, pinned, with sub-issues #241 to #249 (label `slice`, created then): #241 slice 0 "Agent setup rollout"; #242 slice 1 "Slice-2 Android look (Q4–Q12)" (absorbs #238, #237, #236, #225); #243 slice 2 "Slice-2 hand check and close-out" (absorbs #198, #202, #205, #209, plus round 4's copy tickets); #244 slice 3 "Hygiene and security debt" (absorbs #172, #192, #194, #226, #228, #195, #189, #232); #245 slice 4 launch build items; #246 slice 5 outside parties; #247 slice 6 counsel and accessibility; #248 slice 7 cutover and release; #249 iOS app (SwiftUI), waiting for a Mac with no edge.
- **Edges:** every slice blocked by #241; #243 also by #242; #248 also by #245, #246 and #247.
- **Clean-up:** #85 closed (its two live checks moved to W3); #189 retitled to its retry item; #195 got a dated "Remaining" note above its original text (the worker's reading of PR #196's comment, not re-verified item by item).
- **Doc edits** Doofess/omnichannel-platform@ccb165b9 on `agent-rollout`: `LAUNCH_READINESS.md` W3 gains #85's two live checks; `DATA_MODEL_AND_API.md` §8's rows become OQ01-OQ19 with a dated note, and the references in `LAUNCH_READINESS.md`, `AUTHENTICATION.md` and `pilot/README.md` follow. The lead checked the diff: only the rename and the note. Left as they were: `STATUS.md` (frozen), dated specs and plans (history), and four code comments, listed for slice 3 in a comment on #244.
- **Pushed:** PR #240 holds 95edb1d8, ac85e675 and ccb165b9.

## Next session (set 2026-12-01)

In the `agent-rollout` worktree the user types `/mattpocock-skills:to-spec` for the setup rebuild (slice 0, #241), from rounds 1 to 5 above; then `/to-tickets` and `/implement-spec`, `worker` building until the new roster exists; then setup-review's three rounds; then #240 merges and everything is on main for the laptop. Before slice 1 the user pushes Q4's branch from the laptop.

## The setup spec (2026-12-01, `/mattpocock-skills:to-spec`)

- **Seams** (the user, recommended option, after the lead cited [sim 0018](../sim/0018-a-contract-test-pins-text-not-effect.md)): the hook suite (`pnpm test:hooks`) with allow and deny payloads and a lock contention test; live proof of each agent in a fresh session as the only check of roster shape; CI's own run for the Android job. No test pins agent-file, settings or instruction text, unlike marshell's spec #250 (A) and claude-setup's `test_roster.py`.
- **Published** as Doofess/omnichannel-platform#251 (label `ready-for-agent`), a sub-issue of slice 0 (#241). It synthesises rounds 1 to 5 and adds: agent names `clients`, `server`, `setup-writer`, `docs-writer`, `scout`, `live-checker`, `merger`, `test-runner`, `omni-reviewer`; the merger without Edit or Write (conflicts git can't settle go back to the builder); the gate's registration losing its trailing `; exit 0` ([sim 0009](../sim/0009-guard-reach-has-gaps.md) attempt 4; as of 95edb1d8 this repo's Bash and PowerShell gate commands end in `; exit 0`); the shell guard gaining Monitor; per-ticket scratch subfolders; builders acting only on owner, member or collaborator text; the bootstrap order (`worker` builds the roster ticket first; agent definitions load at session start, so the user restarts in the `agent-rollout` worktree before the rest go to the new agents).
- **SIM records it cites:** 0001, 0004, 0005, 0006, 0007, 0008, 0009, 0011, 0012, 0013, 0015, 0016, 0017, 0018, read for the spec by a Haiku Explore agent (all 19 files). No record covers shared databases or ports; the Supabase lock is new ground.
- **Next:** the user types `/mattpocock-skills:to-tickets` for #251.

## The setup tickets (2026-12-01, `/mattpocock-skills:to-tickets`)

- **Approved by the user** as drafted (recommended options for granularity, edges and publishing). Thirteen tickets, each in one builder's area, as `roster-routing.md` asks; edges between tickets that edit the same shared file are deliberate, because the merger can't settle conflicts by hand (settings.json orders #254 → #255 → #256 → #257 → #258; the session-start hook orders #258 → #260).
- **Published** by `worker` as #252 to #264, sub-issues of the spec #251, each labelled `ready-for-agent`; the lead checked the sub-issue order, labels and a sample of edges with `gh`:
  - #252 hook tests pass on this PC; #253 short-path migration guard (after #252); #254 the new roster (after #253);
  - #255 writers' ready worktrees; #256 every shell tool guarded (role git guard, Monitor, gate without `; exit 0`); #257 after-edit check; #258 superpowers gone (a chain after #254);
  - #259 the Supabase and Android locks (after #252); #260 Android in CI and on this desktop (after #258, #259);
  - #261 `CLAUDE.md` and the rules (after #255 to #260); #262 `AGENTS.md` (no blockers); #263 the freeze and agent docs (no blockers); #264 the lead's live proof (after all).
- **Bootstrap:** `worker` builds #252, #253 and #254 one after another in the `agent-rollout` worktree; after #254 merges, the user restarts there so the new agents load; then #255, #259, #262 and #263 can run at once.
- **Next:** the user types `/mattpocock-skills:implement-spec` for #251.

## implement-spec for #251, before the restart (2026-12-01)

- **Advisor** set to opus for this project (advisor-switch) at the run's start; switch it off when the run ends.
- **PR #240** retitled "Slice 0: agent setup rollout (spec #251)", made a draft, with "Closes" lines for #251 and #252 to #264 (GitHub linked all 14).
- **Built by `worker` in its own worktrees, merged by `worker` as merger** (the new roster didn't exist yet):
  - #263 freeze and agent docs (44496ca8, then 925810ed: minors go to the pull request's Known limits section, the lead's catch), merged 76423c17;
  - #252 hook tests quoted (75622896), merged 9ef733fd; `test:hooks` 298 pass, 0 fail on this PC;
  - #262 `AGENTS.md` 25,283 → 10,825 bytes (Opus; each removed passage mapped to its D-rows; five rules without a single D-row kept), merged 00626f19;
  - #259 machine-wide slot lock (Opus; `scripts/lock/slot.mjs`, lock files in `%LOCALAPPDATA%\omni\locks` or `~/.cache/omni/locks`, dead holder by pid check, reentrant), merged dfc66bf6;
  - #253 short paths (`realPathOf` in the shared hook library; then, at the lead's catch, the migration check fails closed when a dangling link can't be resolved, since a crashing PreToolUse hook doesn't block), merged 697e9d5f; `test:hooks` 309 pass;
  - #254 the nine-agent roster (Opus; e1ee2610): `clients`, `server`, `setup-writer`, `docs-writer`, `scout`, `live-checker`, `merger`, `test-runner`, `omni-reviewer`; `.mcp.json` keeps `whatsapp_biz` only; `server` may write only the Kotlin models `openapi:kotlin` generates in client folders; `test:hooks` 310 pass.
- **Carried to later tickets:** `tools.md` and `migrations.md` still name the retired agents (#261); `server` can no longer edit `packages/strings` error text, as decided, so `migrations.md` needs updating (#261); `live-checker` denies `select_page`, `new_page` and `close_page` (copied from marshell's webview), which the Windows app's live check may need (#264 will show).
- **#265 "The laptop reproduces the setup exactly"** filed by the lead at the user's choice ("A closing check ticket"), blocked by #264, not among #240's Closes lines: it closes after the laptop run, after #240 merges. The user, 2026-12-01: "when we finish this setup and Marshell's we will make sure the laptop will be able to clone this setup exactly before i continue working from there" (also on the shared rollout page).
- **OneDrive (claude-setup lead's heads-up, 2026-12-01):** the user is weighing OneDrive to sync parts of the setup between PCs; nothing decided; until the layout arrives, no Claude Code state, memory or repo moves into OneDrive. #265's list may change with it.

## implement-spec for #251, with the new roster (2026-12-01)

- **The new agents loaded without a restart:** after #254 merged, Claude Code announced the nine agent types live in the same session (Claude Code 2.1.333). The restart the spec planned for wasn't needed then.
- **Built by the new roster in hook-made worktrees, merged by `merger`:**
  - #255 (`setup-writer`, 55ef274d): a `WorktreeCreate` hook makes each worktree from the caller's HEAD, copies `.worktreeinclude` files, runs `pnpm install` and Electron's `install.js` (pnpm 12 here never runs Electron's postinstall); proven by a headless `docs-writer` spawn whose `pnpm test` passed 1,755 tests. Hook-made worktrees are never removed by Claude Code. Merged cb4a4396.
  - #256 (2fee8a7c): `git-guard.mjs`, an allowlist of git verbs per role on Bash, PowerShell and Monitor; the gate fail-closed (`onFailure: block`, no `; exit 0`), proven live with four settings variants. Merged 08201cda; `test-runner` on the merged tip: 484 pass, 0 fail.
  - #257 (697882d1): after-edit check (TypeScript via the nearest tsconfig's `tsc`, about 1.1 s; SQL syntax via the Postgres language server, 0.25 s; Kotlin a bracket and string balance scan only). Merged e65c0a26.
  - #258 (306307ec): superpowers removed (86 vendored files); session-start warnings for a missing gate script, a Python that won't run (it runs `python --version`, since the Store stub is on PATH) and an enabled plugin missing from Claude Code's undocumented `installed_plugins.json`. Merged 281ed12c.
  - #260 (86354c5e): `pnpm setup:android` installs the SDK, emulator (`omni_pixel`, boots in 21 s) and a Temurin 17 under `%LOCALAPPDATA%\omni\jdk\`; the gate passed 3,515 tests here after fixing a Robolectric bug (its jar path `C:\Users\Home%20Office\.m2\...` broke about 340 Compose tests; the gate now passes Robolectric the 8.3 path); an `android` CI job. Merged 1020f3da. Direct `./gradlew test` on this PC still hits the Robolectric bug: a leftover for `clients`.
  - #261 (58035fed): `CLAUDE.md` and the rules rewritten; always-loaded instructions 27,954 bytes (39.7 KB before the rollout). Merged ca3bd06a. Leftover for setup-review: `docs.md` says edit docs through a Python script, `CLAUDE.md` says Edit and Write (older than this work).
- **Lead's routings:** #256's fail-closed gate means a PC without the pre-merge-review skill or Python refuses every shell command, so a warning went into #258 (owner comment on #258); the follow-ups for #261 went on #261 as an owner comment.
- **CI:** the run on 281ed12c failed at CI's own `supabase start` with a Docker networking error on the runner ("driver failed programming external connectivity"), a runner flake; the run on 1020f3da passed that step.
- **Shared memory:** at the user's choice ("Add it, restart later"), the lead added `autoMemoryDirectory` (`C:\Users\Home Office\OneDrive\Claude\memory`, as `install.ps1 -Project` set in the main checkout) to the `agent-rollout` worktree's own `settings.local.json`; it loads at the restart before #264.
- **Next:** the user restarts with `claude --continue` in the `agent-rollout` worktree; the lead runs #264's live proof; then `/mattpocock-skills:code-review` and omni-reviewer on the spec branch, one fix pass, `test-runner`, #240 ready; then setup-review's three rounds. The worktrees stay until the fix pass is done.

## The 11-agent roster (2026-12-01, after the live proof)

- **The user, 2026-12-01:** "lets go with 11 in the roster and devide windows and android for example cause i don't want to load both typescript lsp and kotlin lsp at the same time which we should use both by the way". Then, each the lead's recommended option: the 11th agent comes from splitting `server` into `api` (TypeScript) and `database` (SQL, Postgres language server); `windows` owns `packages/strings` and runs `strings:kotlin`, and a D431 pair goes Windows first; `android` and `windows` Sonnet high, `api` and `database` Opus high. Shared understanding confirmed the same day.
- This supersedes grilling round 1's "clients + server" builders (above). Recorded as an amendment comment on #251; the user types `/mattpocock-skills:to-tickets` for it, and the running implement-spec builds it before the setup-review rounds.
- **Live proof results (#264, 2026-12-01):** recorded on PR #240 (comment of 2026-12-01): every agent's tools, refusals and allowed paths as designed; findings: the lead still loads context7 from the main checkout's `.mcp.json` (Claude Code reads parent folders' `.mcp.json`), MCP instructions reach every subagent without tools, subagents read the lead's `CLAUDE.md`, and the pre-commit hook judges a chained command before it runs.

- **2026-12-01, the user (recommended option):** keep the 11-agent split after the lead showed the language servers are shared by the whole session ([engine facts](../shared/claude-code-engine-facts.md)); the shared servers are a known limit. #269's per-builder "starts no other server" check was revised accordingly.

## After the 11-agent roster (2026-12-01 to 12-03)

- **The #251 tickets.** #267 merged as d1bad0f5 and #268 as eebfa21d. #269's live proof of the four new builders passed and is recorded on PR #240 (comment of 2026-12-01). Every ticket except #266 is merged into `agent-rollout` at eebfa21d.
- **#266, Android unit tests on Linux.**
  - The first builder was stopped by accident. A fresh `clients` agent continued from its commits on `t266-finish` (43b0da97..0c21f00e, on ca70cdd4), then hit the weekly usage limit with the work unverified.
  - 2026-12-03: `clients` no longer exists (the area hook refuses an unknown area), so the lead started a fresh `android` agent. It merges `t266-finish` into its own branch, then quotes Linux red and green (WSL, the `t260-ci` scripts) and the Windows gate. The lead raised it to Opus, which CLAUDE.md allows for a tricky test race.
  - The reason given at the time, that the limit had not yet reset, was a misread clock: Git Bash prints Jerusalem time as "JST", and the lead's `TZ=Asia/Jerusalem` call came back two hours off.
  - #266's `## Area` now reads `android`.
- **Leftovers:** #270 (needs-triage) lists the minor findings not fixed in the slice, by owning area. Its "reception approval" item was widened to every file still using the term (desktop, integration tests, five docs), with applied migrations and frozen docs left as history.
- **Engine, 2026-12-03:** Claude Code 2.1.335 restarted this session at 15:46 and serves artifacts as Claude Code's own `claude-artifacts` MCP server ([engine facts](../shared/claude-code-engine-facts.md)). `tools.md:18` says `whatsapp_biz` is "the lead's only MCP server", which is no longer true. The #264 and #269 proofs ran on 2.1.333.
- **The user's decisions, 2026-12-03 (each the lead's recommended option):**
  - Remove the #251 worktrees now, before #240 is ready. Kept: `agent-rollout`, both #266 worktrees, the running agent's worktree and the `t260-ci` scratch.
  - Accepted setup fixes are built in setup-review round 1's fix spec, and #240 doesn't grow.
  - The two-round resume cap applies here too ([sim 0017](../sim/0017-fix-rounds-respawn-builders-from-scratch.md) attempt 4).
  - `claude-artifacts` stays on, and `tools.md` is reworded to "the only project MCP server" with the round-1 fixes.
  - Friction offers, all accepted:
    - [sim 0003](../sim/0003-lead-spawns-too-few-agents.md) attempt 4: tickets that share a file run in parallel, and the builder settles the conflict;
    - [0007](../sim/0007-text-guards-refuse-ordinary-commands.md) attempt 9: commit in a call of its own;
    - [0019](../sim/0019-a-fresh-clone-lacks-per-clone-state.md) attempt 3: a gitleaks warning;
    - [0021](../sim/0021-hook-made-worktrees-outlive-their-tickets.md): a worktree removal script;
    - [0022](../sim/0022-hook-and-docs-rule-disagree-on-line-endings.md): the whitespace check ignores CR;
    - [0023](../sim/0023-windows-path-forms-break-tools.md): a path-form fixture in the hook tests.
  - [0015](../sim/0015-plan-chain-does-not-route-to-the-roster.md) attempt 3 records the 11-agent routing.
- **Not offered:** CI's one Docker networking flake, the hand-kept STATUS lag (removed by the freeze), and PR #239's repeated round finding (sim 0016). These have no change to the environment to offer. The candidates already on #270 were also left out.
- **Clean-up, 2026-12-03:**
  - `git worktree remove` deregistered all 30 worktrees. It removed only 3 folders and stopped on "Filename too long" for 27, because `core.longpaths` is unset ([sim 0021](../sim/0021-hook-made-worktrees-outlive-their-tickets.md)).
  - The leftover folders are scanned for links that point outside them, then deleted one literal path at a time.
  - Outcome: none of the 27 had a link pointing outside it. A generated script removed each one by literal path, after an assert that the path was a hook worktree under `.claude\worktrees\`, and all 27 were gone. About 58 branches went with them: 19 ticket and fix branches, 10 proof branches and about 29 hook `worktree-agent-*` branches. Left: `agent-rollout` and #266's three worktrees.
- **#266 handoff, 2026-12-03:**
  - The `android` agent (Opus) stopped at its 200-turn limit after about 2.7 h and 239k tokens. It merged `t266-finish` (91bb414b) and committed four test-wait fixes on `worktree-agent-aef68663a55f39d42`, ending at 0597bd19:
    - 670ebc70: the calendar tests wait for the people button before they press the view menu;
    - abdd5f88: the Home detail's member link;
    - 7ec6bfd2: the certificate card's edit button;
    - 0597bd19: undoes 670ebc70's wait in SideMenuTest's month test.
  - Its Linux runs (WSL, 2 cores, the CI-named filter):
    - 40 tests, 4 failed (the SourcesTest FileProvider cases) before the fixes;
    - 188 tests, 0 failed after the merge.
  - Full suite at 0597bd19, 3,520 tests: one run with 0 failed, one with 1 failed (SideMenuTest "each open reads the branch again"). A full run takes about 14 minutes.
  - Its context was well past [sim 0017](../sim/0017-fix-rounds-respawn-builders-from-scratch.md) attempt 4's cap, so the lead started a fresh `android` agent from 0597bd19 rather than resuming it. The fresh agent's brief: the SideMenuTest flake test first; the full suite twice at 0 failed; like-for-like red and green on the CI filter; the Windows gate; a `progress.md` handoff file as it goes.
  - The 239k tokens and the 14-minute 2-core full run are evidence for sim 0017's 150k prediction and [sim 0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md), to weigh at the next SIM read.
  - The product side of 670ebc70 went to its own issue, #271 (needs-triage): on Android, the calendar's view menu closes when the providers answer late, plus a D431 check of the Windows app.
- **The user's decisions, 2026-12-03, after asking why the setup work takes so long** (it was in its third day):
  - #240 waits for #266. The lead's recommendation, taking #266 off #240, was declined.
  - Setup review: one round after #240 merges, then decide on more from its important findings. This replaces the three rounds planned earlier (the lead's recommendation).
  - The lead's account of where the time went:
    - #251 grew to 18 tickets, mostly hooks, language servers, Android tooling and CI rather than agent files;
    - every ticket got the full product-code process;
    - three #266 agents stalled (an accidental stop, the weekly usage limit, the turn limit);
    - Windows path and line-ending friction;
    - serial wiki and SIM writes by the lead.
- **PR #240's pre-merge review, round 1 (2026-12-03, `/code-review high` at eebfa21d).** It ran early, while #266 finished, to save a review cycle. 7 findings came back: 4 important, 2 nits and 1 that predates the PR. Three setup-writers fixed them in parallel, each reproducing its finding with a failing test first, and `merger` merged them: ffb5604f, 8932f798, bea34ee4. The verdicts, one line per finding for the skill's `record` step, in the review's order:
  - fixed: `.claude/hooks/git-guard.mjs:160` (`analyze` in `lib.mjs`): a discard, or any role's git change, using `--git-dir`, `--work-tree`, `-c core.worktree` or a `GIT_DIR`/`GIT_WORK_TREE` variable is refused (91296ecd, merged ffb5604f).
  - fixed: `.claude/hooks/worktree-create.mjs:29`: the hook reopens only a listed, non-prunable entry whose folder holds `.git`; otherwise it prunes and recreates (a8f7a4d1, merged 8932f798).
  - fixed: `scripts/lock/slot.mjs:91`: recovery runs under a `wx` guard file named for the dead holder, and removes the lock only while it still names that holder. No move-aside window is left (ea3f1d37, merged bea34ee4).
  - fixed: `.claude/hooks/git-guard.mjs:171`: `git worktree remove --force` is refused wherever it runs; `checkout-index --force` and `read-tree -u --reset` are refused in protected checkouts (0c7fef90, merged ffb5604f).
  - fixed: `.claude/hooks/session-start.mjs:74`: the SessionStart timeout in `.claude/settings.json` went from 5 to 30 s, above the probes' own timeouts summed. The hook measured 0.3 to 0.6 s here. Probe timeouts are kept, so a cold JVM start doesn't warn falsely (94dd01f0, merged 8932f798).
  - fixed: `scripts/lock/slot.mjs:140`: the review's own example passed intact for an `.exe`, but words with `&` and `%VAR%` broke. Words are now escaped as cross-spawn 7.0.6 escapes them for cmd.exe (twice for `.cmd`/`.bat`) and single-quoted for sh (748921b3, merged bea34ee4).
  - fixed: `scripts/android-gate.sh:67` (pre-existing): the gate clears `testDebugUnitTest`'s results before Gradle runs, so a failed build prints no earlier counts (5e1a3ffb, merged bea34ee4).
- **CI at bea34ee4** (run 47166283839): `check` passed, so the new lock and gate tests pass on Linux. `android` failed 7 tests, because #266 was not merged yet.
- **#266, second `android` agent (Opus, 2026-12-03, about 3.7 h, 188k tokens).** Merged as 40a32a8d: 16 files, all under `apps/android`.
  - 3d70adf2 fixed the SideMenuTest flake. The test tapped once the fake had recorded the second branch read, before its answer reached the menu. The row now carries its link in a `MenuServiceUrl` semantics key.
  - a44f2c99 fixed a product race. `sweepMediaTemp` (MediaPrep.kt) called Kotlin's `deleteRecursively` on single files, which asserts when a file goes mid-walk. Plain files now get `delete()`.
  - bbfab662: AppRootTest's role-switch test waits for the first card read.
  - Like-for-like on CI's nine named failures: 4 of 9 failed at eebfa21d, 0 of 9 at bbfab662.
  - Full runs: full4 and full7 had 0 failed; full5 and full6 had 1 each, and each was fixed. Each full run found about one new latent race, so the lead stopped the hunt after full7 and left CI as the next full run.
  - The Windows gate did not finish: Claude Code stopped it when the PC ran critically low on memory. It needs a rerun.
  - Engine fact (2.1.335): the roster agent held only Context7's `mcp__` tools, so subagents don't get `claude-artifacts`.
  - Leftovers went to #270 (comment of 2026-12-03): `DiskImageCache.wipeFiles` uses the same pattern, the sweep outlives its test, and SideMenuTest has weak request-count waits.
- **#240's body was updated on 2026-12-03:** the Evidence table with #266's row, both reviews, CI, the Known limits, and a Blast Radius that names #266's Android product fixes. Its closing issues were checked: #251 to #264 and #266 to #269.
- **Routed to setup-review round 1, not #240:**
  - `CLAUDE.md` gives no next step when git refuses `git worktree remove` because the worktree has changes. This goes with sim 0021's removal script.
  - `git()` in `.claude/hooks/lib.mjs` has no timeout.
  - git-guard refused a setup-writer's `git init` for a scratch repo, which is evidence for [sim 0010](../sim/0010-scouts-cannot-build-probe-fixtures.md).
  - The 239k and 188k token runs are evidence for sim 0017's 150k prediction, and the 22-minute 2-core full runs for sim 0008.
- **Handoff to a new session (the user's decision, 2026-12-03).** Next steps, in order:
  1. CI at 40a32a8d (run 47195946446): `check` and `android` both passed (2026-12-03), the first green `android` job on this branch.
  2. The Windows gate at 40a32a8d by `test-runner`, when the PC has memory to spare.
  3. Fill #240's CI line.
  4. The pre-merge-review skill on #240's final head. Round 1's verdicts are above.
  5. `gh pr ready 240`, then the merge the skill prescribes.
  6. Add `android` to "Protect main"'s required checks.
  7. Remove the worktrees by literal path (sim 0021): the #266 ones (agent-a05f2624a30d3ac70, agent-ad54b05bcab43dbc5, agent-aef68663a55f39d42, agent-ae97531bd7b318972), the pm240 ones (agent-a0234c617270122df, agent-ad632739df84e2d43, agent-ac5f261bb04eb0109), their branches, and the `t260-ci\lx` scratch (2.2 GB).
  8. Advisor off.
  9. Setup-review round 1.
  10. #265, once marshell is done.

## The new session: #240's round 2 (2026-12-03)

- **Windows gate at 40a32a8d** (`test-runner`): 3,518 passed, 0 failed, 3 skipped; drift, Kotlin models, strings and calendar vectors ok. With CI run 47195946446 (`check` and `android` passed), it went into #240's CI line.
- **Pre-merge review, round 2** (`/code-review high` at 40a32a8d): 8 findings. Four important ones were in `scripts/lock/slot.mjs`; four nits were in `docs.md`, `git-guard.mjs` (two) and `MediaPrep.kt`.
  - Fixed, each test first in its own worktree, in parallel, then merged by `merger` (d163986e, 8ae535e3, e5dbf735; head e5dbf735):
    - `setup-writer`, raised to Opus, fixed slot findings 1 and 4 (9fcc1be5, 3462986e). A stop now reaches the command's POSIX process group, because forwarding to `sh` alone was proven not to be enough. EPERM, EBUSY and EACCES are waited out with a 30 s bound.
    - `setup-writer` fixed git-guard 6 and 7 (5456226a, e4c37528). It kept `--sort` out of tag list mode, because `git tag --sort=refname v9` creates a tag.
    - `android` fixed 8 (061008b5), removing folders children first. The gate passed with 3,520 tests; D431 has no Windows counterpart.
  - **The user's decisions (each the lead's recommended option):**
    - Finding 5 (`docs.md` against `CLAUDE.md`) goes to setup-review round 1's fix spec.
    - Findings 2 (an orphaned command after the helper is killed) and 3 (pid reuse) become known limits, with issue #272 for one liveness redesign.
  - Builders' notes, not fixed:
    - With group-kill, `close` can free the slot while the real process is still shutting down (next to #272).
    - On POSIX the slotted command loses the terminal, and none of the slotted scripts reads it.
    - The slot builder left a downloaded Linux Node in the session scratch (`slot-r2\node-dl`, 35 MB).
- **Kotlin language server expired** (found 2026-12-03 when `/plugin` reported it couldn't start). The pinned kotlin-lsp 271.2085.0 exits with "This build of kotlin-server has expired" (exit 7). Issue #273. The user decided a setup-writer bumps the pin in its own small PR right after #240 merges, ahead of setup-review round 1.
- **Friction** (evidence for [sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md)): git-guard refused a Bash `grep` whose pattern held `git tag --`, and the Bash worktree-isolation check refused a `node --test … > file` redirect it had passed once before.
- **Pre-merge review, round 3** (`/code-review high` at e5dbf735, 2026-12-03): 6 findings.
  - Four were real, each checked against the code:
    - (important) git-guard's `CD_COMMANDS` lacks `push-location`, and a `cd` after `then`/`do`/`{` is skipped;
    - the `--abort` forms pass in protected checkouts;
    - `scout.md:46` names a branch the guard won't switch to;
    - `git checkout --detach` is falsely refused.
  - One was round 2's orphaned-command finding on Windows, now on #272.
  - One was wrong: the WORKLOG entry, 95edb1d8, predates the freeze, 44496ca8.
  - That was the skill's third-round stop. **The user, 2026-12-03 (the lead's recommended option):** merge without a round 4. The real findings went to #274 (needs-triage), for setup-review round 1's fix spec with the guard-parser work. This is more evidence for [sim 0005](../sim/0005-text-guards-get-bypassed.md) and [0016](../sim/0016-prose-review-rounds-do-not-converge.md): every round on git-guard found new parser gaps.
- **Windows gate at e5dbf735:** 3,520 passed, 0 failed, 3 skipped. Lock tests passed 19 with 1 skipped on Windows.
- #240's body gained rounds 2 and 3 and Known limits for #272, #273 and #274. The review was recorded at e5dbf735 by `gate.py record`. `gh pr ready 240` ran, then auto-merge with `--match-head-commit e5dbf735…`, waiting on CI run 47207727935.
- **#240 merged** as 63c75f94 (2026-12-03, 21:53 UTC). CI run 47207727935 passed `check` and `android`. "Protect main" (ruleset 25596203) now requires `check` and `android`.
- **Clean-up after #240** (a Sonnet `general-purpose` agent, by literal paths):
  - All 10 worktrees hit "Filename too long". Each held about 2,211 links, none pointing outside its folder. Each was deleted with the `\?\` prefix, then `git worktree prune`. Their 15 branches went with `git branch -d`.
  - `t260-ci\lx` (2.3 GB) turned out to be in an earlier session's scratchpad, not WSL, and was deleted.
  - The agent first reported "not found" while its own search was still running: an early report.
- **#273, the Kotlin pin** (PR #275, merged 5772729d on 2026-12-04):
  - kotlin-lsp 271.3588.0 (published 2026-11-28); the LSP `initialize` round trip was proven.
  - Review round 1: one nit fixed (VENDOR.md's bump step now greps for the old version).
  - Review round 2, the user's decisions: the same-server SHA-256 goes to #277, with setup-review round 1; a dated research note is history and stays as written.
  - The builder guessed that the new build expires around 2026-12-23: 30 days, from build dates 2026-11-03 and 2026-11-23.
  - The lead's brief told the builder to push, and git-guard refused it, rightly. Pushing is the lead's or `merger`'s job.
- **#276, the expiry warning** (PR #278, the user's choice: its own ticket, before 2026-12-20):
  - Design: `launch.mjs` → `runServer`. stdin and stdout are inherited; stderr is scanned for "build of kotlin-server has expired". On that phrase and a non-zero exit it writes `omni-expired.txt`. A clean exit 0 clears the marker. `session-start.mjs` warns and names the marker's path.
  - Before review, the lead tightened the match from a bare `/has expired/`.
  - Three review rounds:
    - Round 1: exit 7 alone no longer counts (the lead recalls that IntelliJ launchers use 7 for licence errors), the clean run clears the marker, and an EPIPE handler was added.
    - Round 2: round 1's backpressure pause drew three findings. Removing it, and requiring a non-zero exit, fixed them. This is evidence for [sim 0016](../sim/0016-prose-review-rounds-do-not-converge.md): an added clause drew the next findings, and code, not just prose, behaved the same way.
    - Round 3: two nits, not changed.
  - Recorded at 338b5651, with auto-merge on.
- **Left for later:**
  - A `tools.md` line on the expiry warning, which waited for #275.
  - Scratch files: the `t276\lad` copy of the expired install (1.2 GB), `%TEMP%\idea-system…` folders, the `slot-r2\node-dl` Linux Node (35 MB), and `%LOCALAPPDATA%\omni\kotlin-lsp\271.2085.0`.
- **#278 merged** as 8b6388a6 (2026-12-04; CI run 47217375535 passed `check` and `android`). #273 and #276 are closed. The lead fast-forwarded `agent-rollout` to 8b6388a6, so the new pin is live in that session. The main checkout was still at dbe7ce5b; the user was told to pull it and reload plugins. The #273 and #276 worktrees and their branches were removed the same way (2,211 links each, none pointing outside).
- **The user's decisions, 2026-12-04:**
  - A retro on the #276 builder (the user types `/mattpocock-skills:retro`).
  - All four scratch items deleted by literal path: `t276\lad`, 14 `%TEMP%\idea-system…` folders, `slot-r2\node-dl`, and `%LOCALAPPDATA%\omni\kotlin-lsp\271.2085.0`.
  - Setup-review round 1 runs in the next session.
- **Declined offers** (2026-12-04, the SIM question left unanswered):
  - [sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md) attempt 10: git-guard reads `git merge-tree`, and stops refusing a `grep` whose pattern names git, inside #274's work.
  - [sim 0025](../sim/0025-a-pinned-preview-tool-expires-silently.md): a new record with #276's warning as attempt 1.
  - A `/schedule` cloud job about monthly, from 2026-12-16, to check for a newer kotlin-lsp release.

## Next session (set 2026-12-04)

1. Setup-review round 1 on omnichannel-platform (`/setup-review`, round 1). Its fix spec takes in:
   - its findings;
   - #272 (slot-lock liveness), #274 (git-guard's round-3 gaps) and #277 (the pinned SHA-256);
   - the accepted SIM attempts of 2026-12-03 (sim 0003 attempt 4, 0007 attempt 9, 0017 attempt 4's cap line, 0019 attempt 3, 0021, 0022, 0023);
   - `docs.md` against `CLAUDE.md` on the edit route (sim 0006 and 0022);
   - a `tools.md` line on the Kotlin expiry warning (#278).
2. The kotlin-lsp pin: 271.3588.0 may expire around 2026-12-23 (a guess). Bump it before then by VENDOR.md's steps. The SessionStart note warns from the session after it expires.
3. #265 (the laptop reproduces the setup), once marshell is done.
4. Retro on the #276 builder of 2026-12-04, if not yet run.

## Retro on the #276 builder (2026-12-04)

The user ran `/mattpocock-skills:retro` after `/clear`; the lead read the transcripts of session `63cf10c9` and its builder `a5c54e89c4dca0901`. The builder's reports matched its diffs. The friction came from the lead's briefs and the environment.

- **Accepted** (2026-12-04), both to be built with claude-setup#148 before setup-review round 1, so they apply in round 1:
  - [sim 0016](../sim/0016-prose-review-rounds-do-not-converge.md) attempt 3: a code finding counts as fixed only by a change a failing test shows. The pause and resume ordered in #278's round 1 never fired on Windows and drew round 2's findings.
  - [sim 0026](../sim/0026-a-review-reads-a-stale-checkout.md) attempt 1: the checkout sits at the PR's head before `/code-review`. #275 and #278 were reviewed against `agent-rollout` at e5dbf735.
- **Declined offers** (2026-12-04):
  - [sim 0027](../sim/0027-a-ticket-outside-a-spec-has-no-written-flow.md): one `CLAUDE.md` line on a ticket outside a spec, with sim 0017 attempt 4's cap moved ahead of the round-1 fix spec.
  - [sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md): git-guard allows `git merge-tree`, offered again; the 2026-12-04 decline stands.
- **Open question, not offered:** whether every Kotlin language server start leaves an `idea-system…` folder in `%TEMP%`, as the builder's runs did.
- **Next session, amended:** item 4 (this retro) is done. Before item 1, claude-setup#148 is built with the two accepted lines.

- correction (2026-12-04): the line above (`triage-labels.md` went CRLF to LF "because the commit hook flags CRLF") reports the worker's claim. No commit hook checked whitespace at 95edb1d8; the flag most likely came from `git diff --check`. See [sim 0022](../sim/0022-hook-and-docs-rule-disagree-on-line-endings.md).
