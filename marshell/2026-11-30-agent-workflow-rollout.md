# 2026-11-30 marshell agent workflow rollout

Step 2 of the [agent workflow rollout](../shared/agent-workflow-rollout.md). It started on 2026-11-30 in a fresh lead session in `C:\dev\Airport`, at Doofess/marshell@f3d163f2.

## Starting state (2026-11-30, at Doofess/marshell@f3d163f2)

- **The repo is public.** It already tracks a Claude Code setup from PR #232 (2026-11-28):
  - `CLAUDE.md`, which imports `AGENTS.md` and `SCOPE.md`;
  - `.claude/agents/`: `worker`, `marshell-reviewer`;
  - `.claude/hooks/`: the file and shell guards and a session-start note, with tests run by `pnpm test:claude`;
  - `.claude/rules/`, `.claude/skills/` (superpowers and frontend-design vendored, plus `agy-ask`, `marshell-live-check` and `marshell-ship`), and `.claude/settings.json`;
  - `.mcp.json` (webview, microsoft-learn, context7) and `.worktreeinclude`;
  - `docs/adr/0001-threat-model.md`.
- **Matt Pocock's plugin is not enabled.** The `enabledPlugins` in `.claude/settings.json` list only the `@skills-dir` plugins and three `@synced` ones turned off.
- **Main is already protected.** The ruleset `protect-main` covers the rollout's hard barrier (see the rollout page, "Guards and GitHub protection").
- **150 merged PRs** (`gh pr list --state merged`) to size the roster from.

## Decisions

- **2026-11-30, the user:** the "not on GitHub" rule covers the public claude-setup repo, not marshell. Marshell keeps its own setup committed, specs and tickets go to GitHub Issues on Doofess/marshell, and the wiki's marshell pages are pushed as usual. See the rollout page, "claude-setup stays generic".
- **2026-11-30, the user:** 6aa-2 waits. "I want to rewrite the future plans for Marshell to be more suited the new setup": the roadmap (6aa-2 to 6aa-4, 8b to 8h, #221 and the rest of `docs/PLAN.md` §9) gets reworked for Matt's flow as part of this step's grilling. The same day, the 6aa-1 leftovers were cleared from the main checkout: the worktree was already unregistered, the branch was gone locally and on origin, and the stray `node_modules` folder was removed.
- **2026-11-30, the user, later the same day:** "its very important to me that we redo the future plans for Marshell to suite the new setup the best we can". The roadmap rework is the step's main goal, grilled together with the roster's builder areas, so that each future ticket fits one area. Two Explore agents were briefed the same day to catalogue the future slices in PLAN §9 and IDEAS.md, and marshell's 41 open issues.
- **2026-11-30, the user:** marshell's closing `/setup-review` gets 3 rounds ("3 should be enough"). It stops after round 3 and files the remaining findings as issues for later sessions. A fourth round runs only if round 3's findings are too important to leave.

## The setup against the global layer (as of Doofess/marshell@f3d163f2; read 2026-11-30 by an Explore agent)

This is the grilling agenda. Each item is a place where marshell's PR #232 setup and the global layer or the rollout rules disagree. Line numbers are in marshell's files at that commit.

- **Parallel cap.** `CLAUDE.md:97` and `:117` say two or three subagents at once, never more than three, and one writer. The global rules say three to four in the background. `/setup-review` runs about 16 agents.
- **Planning method.** `CLAUDE.md:26-52` runs a superpowers slice: brainstorming, the decisions in PLAN §9, writing-plans into `docs/superpowers/plans/`, two Plan reviewers, then subagent-driven-development with a ledger. The rollout's method is grill-with-docs, to-spec, to-tickets and implement-spec. The vendored superpowers SessionStart hook loads `using-superpowers` in every session.
- **Workflows.** `CLAUDE.md:124` bans the Workflow tool unless the user asks in the session. The closing `/setup-review` is user-typed, so it fits that exception.
- **MCP servers.** `.mcp.json` gives `webview`, `microsoft-learn` and `context7` to the lead and every subagent, and `settings.json:23` approves all three. The rollout puts each server in the frontmatter of the one agent that needs it. `AGENTS.md:80` says Copilot CLI and Qwen Code also read `.mcp.json`.
- **Memory.** `CLAUDE.md:165-167` keeps session state in auto-memory and the gitignored ledger. The global rules keep only preferences in auto-memory and put project history in the wiki, and marshell's files never mention the wiki.
- **Who builds.** Marshell lets the lead build in several places:
  - a quick change, `:83`;
  - the one-commit path, `:20`;
  - executing-plans with no worker, `:42`;
  - live checks in the lead, `:161`.

  The global rules delegate all building.
- **Gates.**
  - The pre-merge gate's matcher is `Bash|PowerShell`, without claude-setup's `Monitor` (`settings.json:52`).
  - It has `onFailure: block`, where claude-setup's gate stays fail-open.
  - `CLAUDE.md:134` says "/code-review included", which becomes ambiguous once Matt's plugin brings its own `code-review` (see engine facts, Skills).
- **Isolation ban.** `CLAUDE.md:117-120` gives two reasons. The first, a worktree cut from origin/main, is fixed by `worktree.baseRef: "head"`, which marshell lacks. The second, cargo running out of memory past four jobs, still holds.

Next to claude-setup's roster (11 agents, as of Doofess/claude-setup@16a95f3), marshell has two agents.
- **`worker`:** Sonnet at medium. It has no tools list, so it inherits every tool and all three MCP servers. Its rules are text only: it can push, and `checkout` and `restore` are unguarded.
- **`marshell-reviewer`:** Opus at xhigh, Read/Grep/Glob/Bash. It has no git guard and no LSP.
- **Missing everywhere:**
  - per-agent guard hooks;
  - check hooks after an edit;
  - preloaded skills;
  - `omitClaudeMd` and `maxTurns`;
  - a merger;
  - scouts;
  - a test runner.

Every subagent loads about 27.7 KB of instruction files (`CLAUDE.md`, `AGENTS.md`, `SCOPE.md`).

## Merged-PR history for sizing the roster (#1 to #232, 2026-10-09 to 11-29; read 2026-11-30 by an Explore agent)

Areas come from the merge diffs in the main checkout, and work kinds from PR titles. The three frontend groups, the parser counts and the concurrency counts are the agent's own approximations.

- **Mix:** of 150 PRs, 93 are build slices, 19 fix/maintenance, 15 docs/plan only, 11 release/CI, 7 Claude Code setup, 3 removal sweeps and 2 design batches.
- **Slices are full-stack.** 90 of the 150 PRs touch both the frontend and `crates/core`, and 77 of those also touch `crates/protocol`. Builders split by layer (frontend vs Rust) would cut almost every slice in two. Builders split by product area need reach across all three.
- **Trends by third** (#1-55, #56-125, #126-232):
  - side pane: 3, 9, 20 (rising fast);
  - frontend shell: 38, 33, 25 (falling, still the largest);
  - config writes: 3, 10, 11 (rising);
  - pty/ConPTY: 14, 8, 2 (dying out);
  - adapters: 12, 24, 12 (peaked with the CLI wave);
  - releases: 1, 1, 9 (real releases came last).
- **Recurring jobs** (count, then evidence PRs):
  - side-pane builder: 32 (116, 140, 175, 181, 187);
  - shell/window builder: about 29 dedicated, 96 touching (105, 149, 151, 228);
  - adapter builder for the five CLIs: 48 PRs. Claude 31, Codex 18, Antigravity 15, Qwen 12, Copilot 8. Each CLI ran research, then an adapter slice, then surfaces, then Doctor (64, 69, 84, 101, 153, 190);
  - config/Doctor/instructions builder, high-risk: 24 config-write PRs plus 8 Doctor PRs (30, 95, 196, 200, 220);
  - core runtime (pty, sessions, API guard), high-risk: pty 24 and falling (5, 21, 81, 103, 211);
  - installer/release: 11 PRs plus 2 tags (125, 129, 134, 213, 217, 218);
  - live checker: 80 PRs added a live-check or exit-check doc. Of the 77 live-check docs, 57 cover forced colours and 7 screen readers, so accessibility fits inside the live checker rather than its own agent;
  - scout: 33 research docs and 10 spikes (64, 84, 101, 110, 125, 196, 213);
  - reviewer and fix loop: 54 PRs carry a pre-merge review record, and 34 of them needed two or more rounds (226 took 9, 220 took 8, 228 took 6);
  - docs/plan writer: 15 docs-only PRs (9, 104, 222, 226, 227), and nearly every build ships a plan;
  - test runner: 121 PRs change tests. Flake work is small: PRs 10, 12 and 138, plus timing-fix commits;
  - merger / Claude-setup writer: all 150 PRs merge through the gate, and 7 were setup PRs (54, 96, 102, 108, 224, 229, 232).
- **Too small for an agent:** maintenance batches (45, 83, 87, 119, 172, 211) belong with the area builders. Removal sweeps (103, 106, 223, 228) don't recur enough.
- **High-risk reach** (by `CLAUDE.md:95`'s list): 61 PRs touch at least one high-risk area.
  - pty/ConPTY: 24;
  - API guard/token: 6;
  - config and instruction writes: 24;
  - parsers: 22;
  - concurrent code: 31.

  The router, `server/mod.rs`, is touched by 76 PRs.

## Input from the claude-setup lead (2026-11-30)

A message from the claude-setup lead session on 2026-11-30 points at Doofess/claude-setup#120 (open, by the owner) and [sim 0015](../sim/0015-plan-chain-does-not-route-to-the-roster.md). Its argument: Matt's to-tickets cuts slices through every layer and names no builder, and implement-spec sends every review finding to one implementer. A roster of builders split by area therefore has no single owner for a ticket that crosses areas.
- **#120's global parts reach marshell through `install.ps1` once it merges:**
  - chief-of-staff's Large work: the lead holds to-tickets to the project's routing rule and splits review fixes per area;
  - a Plans line: name the agent for each step and mark the parallel steps.
- **Marshell's own part:** a `### Ticket routing` subsection in the `## Agent skills` block, keyed to its own roster table. It goes in after Matt's per-repo setup lands.
- **Weighed against the history above (the lead, not yet put to the user):** 90 of 150 PRs cross the frontend, the core and the protocol. Builder areas drawn by product area (side pane, shell, adapters, config/Doctor, core runtime) keep most vertical slices inside one area. Areas drawn by layer would split almost every slice into tickets per layer. The reworked roadmap would be written as per-area tickets with blocking edges.
- **Update, 2026-11-30 (second message from the claude-setup lead):** #120 merged as Doofess/claude-setup PR #121, main at `64d5464`, with follow-up #122 open. What it changed:
  - The global Plans rule gained "Name the agent for each step, and mark which steps run in parallel."
  - chief-of-staff's Large work now points at `roster-routing.md`. It holds to-tickets to the project's routing rule: the rule in the `## Agent skills` block, or one builder area per ticket where there is none. It gives each implement-spec ticket to its area's builder, and splits review fixes per area.
  - claude-setup's own `### Ticket routing` subsection is the model for marshell's:
    - one area per ticket, with the area in the title, pointing at the roster table rather than copying it;
    - a crossing slice becomes one ticket per area, joined by "Blocked by", and the end-to-end check is the last ticket's acceptance criterion;
    - a code ticket's doc lines stay with its builder;
    - unowned files follow the roster's own list;
    - an HTML comment keeps the subsection alive when Matt's setup re-runs.
  - Pitfalls #122 names, for marshell's version to avoid:
    - route a live look through an acceptance criterion reported as "needs a live check";
    - keep codebase exploration with the lead (Explore), and give scouts only Claude Code and platform facts.

## Matt's plugin (2026-11-30)

- **Built:** PR #235, one line in `.claude/settings.json`, built by a worker. All local checks passed: cargo test 4946, pnpm test 8521, `test:claude` 388, both builds.
- **Pre-merge review** (`/code-review high`, head 20cd2eef): 6 findings, none changed; the verdicts are in the PR's gate comment.
  - The two important ones were answered from evidence: one project-scope install covers every checkout of the repo, and implement-spec has `disable-model-invocation: true`.
  - Four nits went to the PR's Known limits for the toolset grilling: the overlap of the plugin's `pr`, `tdd`, `diagnosing-bugs` and `code-review` skills with marshell-ship and superpowers; the plugin's pin; where `/setup-matt-pocock-skills` writes its block (`CLAUDE.md` or `AGENTS.md`); and how Copilot treats the key.
  - Auto-merge is off for this repo, so the merge waits for CI by hand.
- **Merged** as Doofess/marshell@fa753c9b. `install.ps1 -Project C:\dev\Airport` (claude-setup@64d5464) installed the plugin and left main clean. `claude plugin list` showed it enabled in the main checkout and in a worktree.
- **Next session's worktree:** `C:\dev\Airport\.claude\worktrees\agent-rollout`, branch `agent-rollout` from fa753c9b, with `settings.local.json` copied, `pnpm install` run and ConPTY fetched. The next session starts there and runs, in order:
  1. `/mattpocock-skills:setup-matt-pocock-skills`;
  2. `/mattpocock-skills:grill-with-docs` on the agenda above. The roadmap rework is the main goal, decided together with the builder areas and the `CLAUDE.md` reconciliation.

## Future plans catalogue (as of Doofess/marshell@fa753c9b; read 2026-11-30 by an Explore agent)

Line numbers are in `docs/PLAN.md` unless another file is named.

- **Planning state.** No slice after 6aa-1 has a plan file. Only phase 10 has its own decisions list; the 6aa slices share one block, and 8b to 8h have only phase 8's one-line scopes (2788-98). #221 isn't mentioned anywhere in `docs/`.
- **Slices** (size, product areas, dependency):
  - **6aa-2** (2490): done-unseen per terminal, Next unread, Mark unread. Size M; sidebar, core, protocol, all 5 adapters, palette. Open: how `UiView` reports what is on screen (2533).
  - **6aa-2b** (2491, 2494-2502): remove the approve cards, permission modes, the permission hook and the Guard rail. Size L; 5 adapters, config cleanup through preview, backup and undo, lane, pages. Open: which CLIs get a report-only wait hook (2534). Needs per-CLI research and many amendments to PLAN and BRIEF (lines 37, 44, 71). Must land before 6aa-3.
  - **6aa-3** (2492): the Projects and Terminals lists, the rail, Ctrl+Shift+1-9 per project, the lane removed. Size L, the largest; about 15 unjudged rulings (2504-20). Open: auto-close (2535), Next/Previous project keys (2531), the fold rule (2532). Needs a key-clash audit, the accessibility matrix and the screen-reader script.
  - **6aa-4** (2493): the side pane and the shell panel per project. Size M; pane, sidebar, `layout.json` migration.
  - **8b** (2791): what loads here, templates, profiles, snapshot history. Size M; pages, config, adapters.
  - **8c** (2792): editors for each CLI's own files. Size L. Overlaps the Doctor's 7d.
  - **8d** (2793): settings editors with schema checks. Size L. Needs a new dependency (your approval) with offline schemas. The permission builder overlaps 6aa-2b's removals.
  - **8e** (2794): MCP, skills and plugins across the CLIs. Size L. Overlaps 8c.
  - **8f** (2795): opt-in model features. Size M. Spends tokens and needs consent.
  - **8g** (2796): turn view with a step timeline. Size L. Needs transcript parsing for all 5 CLIs.
  - **8h** (2797): saved prompts and broadcast. Size M. Broadcast clashes with "never presses Enter" (~897): your decision.
  - **#221**: the dev build and the installed app share an identifier. Size S?, release and core.
  - **Phase 9, the rest** (2861-67): signing, MSI, updater, arm64, macOS, Linux, audits, notices, settings export. Size L. Has costs and steps that are yours.
  - **Phase 10** (2942-3014): optional accounts, sync and iroh. Size L+. Starts with a spike, and its slices are rewritten when the phase starts.
- **Other unbuilt items:**
  - 6r-1c, a local HTML file as a page (1972);
  - the Mac/Linux rows (779, 2593);
  - about 9 items deferred to "a later slice" (783, 838, 1104, 1289, 1291, 1492, 1680, 2705, 2504);
  - #208 and #210;
  - two announce modes (3025);
  - cross-cutting items with no recorded status (3046, 3048, 3050);
  - a stale v2 list (3054).
- **`docs/IDEAS.md`:** only the accessibility safety net is marked as chosen.
- **Open research items** these slices need:
  - 6aa-2b: Qwen, Copilot, Codex and Antigravity wait and prompt behaviour;
  - 6aa-3: live-check leftovers;
  - 8b and 8c: about 13 instruction-loading unknowns;
  - 8e: MCP;
  - phase 9: the signing route;
  - phase 10: everything.

## Open issues catalogue (41 open; read 2026-11-30 by an Explore agent, main at fa753c9b)

- **Malware bait on #234.** The account `1loganregistry4120` (association NONE) commented on 2026-11-29T07:45Z, 16 minutes after the issue was filed. The comment links a Dropbox `fix.zip` labelled "TerminalIdsCheck" and asks the reader to run it. Nobody opened it.
  - Every other issue and comment is the owner's.
  - Agenda item for the roster: agents read only the owner's comments on tickets, as claude-setup's builders do since its round 3 (#110 to #117).
- **Mix:** 16 leftovers lists, 11 bugs, 5 feature requests, 3 flakes (#141, #144, #191), 1 CI hang (#137), 5 other.
- **Busiest areas:** side pane 15 (Changes/GitHub 7), pages 15 (Doctor 10), core 15, tests/CI 12, adapters 11.
- **Issues that fit a future slice:**
  - 6aa-2b: #188, #194, #210 (part), #80 (part), #94 (weak);
  - 6aa-3: #234, #201, #210 items 5-6;
  - 6aa-4: #203, #205, #208, #173, #163 (part). 6aa-4 may make parts of these moot, so doing them first risks wasted work;
  - 8b/8c: #219, #197, #199. #219 items 3/14 and 25 should come before 8b, and #197's three unconfirmed Claude limits need the user's sign-in before 8b's token counts;
  - 8d: #188, #189, #192, #194;
  - 8e: #193, #195;
  - phase 9: #127 (+ duplicate #174), #215, #178, part of #80, #201's smoke items, and the screen-reader checks in #184 and #186.
- **Stand alone:**
  - agent setup: #230, #231, #233. These belong to this rollout;
  - flakes and CI: #137, #141, #144, #191;
  - the Changes/GitHub cluster: #179, #182, #183, #185, #186;
  - others: #94, #147, #157, #164, #165.
- **Stale or partly fixed** (checked with `git log -S` and code reads): #234's "Session" item (`461fc6f2`), #219 item 6, one item of #205, 6 of #215's items (9d). #94's only to-do shipped in PR #95. #137 was mitigated by #138. #174 duplicates #127.
- **The agent's note:** if builders or live checks run inside an installed Marshell, #221 blocks that and should move earlier.

## Draft roster (the lead's, 2026-11-30; not grilled, nothing decided)

On 2026-11-30 the user asked which tools each agent gets. The lead's draft follows; the user moved the grilling to the next session, together with the roadmap.
- **Builders by product area.** Each has Read, Edit, Write, Glob, Grep, Bash, PowerShell and LSP, plus a builder guard: no push, and no checkout, restore or reset of others' files. The edit check is `rustfmt --check` on `.rs` files; there is no JS linter.
  - Sonnet at high, with `tdd` and `frontend-design`: `shell-builder`, `pane-builder`.
  - Opus at high, with `tdd`: `adapter-builder`, `config-builder` (also `frontend-design`), `core-builder`.
  - `release-builder` (Opus at high), on user-approved tickets only, since CI and release are on SCOPE's ask-first list.
  - `setup-writer` (Opus at high).
  - `docs-writer` (Sonnet at medium).
- **Scout** (Sonnet at medium): web tools, the `context7` and `microsoft-learn` servers, notes-only Write and a read-only git guard.
- **Verifiers:**
  - `live-checker` (Sonnet at medium): `marshell-live-check` and the `webview` server, with `new_page`, `close_page` and `select_page` disallowed;
  - `test-runner` (Haiku at low): Bash and Read, running marshell-ship's 9 checks;
  - `marshell-reviewer` (Opus at xhigh): adds LSP and a read-only git guard.
- **`merger`** (Sonnet at medium): a merger git guard that never touches main.
- **The lead:** Matt's plugin, `agy-ask`, marshell-ship, the gate, no MCP servers. Explore, Plan and general-purpose stay.
- **Open questions:**
  - cargo running out of memory with parallel builders: a shared target folder, targeted tests only, or one at a time;
  - a live-checker agent, against `CLAUDE.md:161`, which keeps live checks in the lead;
  - `.mcp.json`: keep it for Copilot and Qwen, and stop approving it for Claude;
  - which skill wins: Matt's `tdd`, `diagnosing-bugs` and `pr` against superpowers and marshell-ship;
  - where the scout's notes go;
  - (from the issues catalogue) owner-only ticket comments.

## Same-day housekeeping

- **The #234 bait comment was deleted** on 2026-11-30, at the user's call. Blocking the account failed: `gh` lacks the `user` scope.
- **PR #235's leftovers were removed** at the user's OK: the `setup-matt-plugin` worktree, its branch, the leftover `node_modules` (642 junctions, all pointing inside it) and the worker's scratch folder.

## Third message from the claude-setup lead (2026-11-30)

- **Merged:** Doofess/claude-setup PR #123, main at `557b7f6`. Two global changes reach marshell on the next install:
  - the Plans agent line now sits above the end-of-plan line;
  - roster-routing.md: a finding in a file the roster doesn't cover goes to the lead, and a glossary or licence change always goes to the user.
- **claude-setup's own Ticket routing, a model for marshell's:**
  - the live-check sentence was dropped by the user's decision;
  - research is no ticket: the lead has it done (a scout for engine or Windows facts, Explore for the codebase, web tools for the web) and files what lasts in the wiki.
- **The user's live-check decisions for claude-setup** (#124, being built), to raise in marshell's grilling:
  1. A live check runs on the builder's worktree before the merger when the worktree can show it; otherwise after the merge and the install from main.
  2. A PR whose check is still pending says "Refs #N", and the lead closes the ticket after the check passes.
  3. A failed check goes to a fresh builder of that area on the same ticket.
  4. Builders mark such criteria "needs a live check" and name their worktree.

  Marshell differs: its live checks share the user's desktop, and `CLAUDE.md:161` keeps them in the lead.
- **Their lesson from three review rounds per PR:** in a fix round on prose rules, point at existing material or remove text rather than adding clauses, because each added clause drew new findings.

## Matt's per-repo setup (2026-11-30)

- `/mattpocock-skills:setup-matt-pocock-skills` ran in the `agent-rollout` worktree, following the rollout's 2026-11-29 decision (GitHub Issues, the default triage labels, single-context). A worker wrote `docs/agents/{issue-tracker,triage-labels,domain}.md` and an `## Agent skills` block in `CLAUDE.md` above `## Tools`: Doofess/marshell@0ed4eb0c on branch `agent-rollout`, pushed, no PR yet (shipping it alone would remove the rollout's worktree). `pnpm test:claude`: 388 pass.
- The tracker doc's issue reads keep the author and each comment's `authorAssociation`, as claude-setup's do ([sim 0012](../sim/0012-gh-prints-less-in-an-agent-shell.md), [sim 0013](../sim/0013-outside-text-reads-as-the-owners.md)). "How work closes" and `### Ticket routing` were left for the grilling.
- Labels `needs-triage`, `needs-info`, `ready-for-agent` and `ready-for-human` were created on Doofess/marshell with claude-setup's colours; `wontfix` already existed.
- The lead's ruling: the block goes in `CLAUDE.md`, because Matt's skill edits `CLAUDE.md` where it exists and `AGENTS.md` keeps Claude-only matter out of itself. This settles the Known limit PR #235 left for the toolset grilling.

## Grilling round 1 (2026-11-30, `/mattpocock-skills:grill-with-docs`)

The user's answers, each the lead's recommended option:
- **Road map:** a pinned "Road map" issue as the index, one GitHub issue per future slice (scope, open questions, the open issues it absorbs), ordered by native "blocked by" edges. Each slice runs `/grill-with-docs`, `/to-spec`, `/to-tickets` and `/implement-spec` when its turn comes. PLAN.md §9's future-phase text becomes a pointer.
- **Decisions:** a slice's decisions live in its spec issue. PLAN.md stays the binding product reference; a slice that changes a binding rule amends PLAN.md in its own tickets. §9 gets no more per-slice lists; the old ones stay as history.
- **Builder areas, by product area:** shell; side pane; adapters (the five CLIs); config/Doctor/instructions (high risk); core runtime (pty/ConPTY, sessions, local API guard; high risk); release/installer (on tickets the user approves only). Plus a setup writer and a docs writer. Each reaches the frontend, core and protocol for its area.
- **The switch moves earlier:** after 6aa-2..4 and #221. Phase 8 follows, built from inside Marshell. This supersedes the 2026-11-28 order (switch after phase 8).
- **Superpowers is removed:** the vendored folder, its SessionStart hook and every `CLAUDE.md` step that names it. Matt's `tdd`, `diagnosing-bugs` and `code-review` take over; frontend-design and marshell-ship stay.
- **The lead builds nothing:** even a one-commit fix goes to its area's builder (the path stays: branch, failing test first, marshell-ship). The lead keeps lookups and one-line doc fixes. This supersedes `CLAUDE.md:20`, `:42` and `:83` as of fa753c9b.
- **A live-checker agent** (Sonnet) runs the live checks, with `marshell-live-check` and the `webview` server in its frontmatter; `select_page`, `new_page` and `close_page` are off. It never brings the window to the front and stops only its own PIDs. When it needs the user it stops and reports, and the lead asks and resumes it. Checks that need real mouse or keyboard input stay with the lead and run with the user. This supersedes `CLAUDE.md:161`.
- **Memory follows the global rule:** `CLAUDE.md`'s Sessions section points at the wiki. A docs agent files the durable parts of marshell's slice memories (unjudged rulings, open leftovers) into wiki pages; the project memories are then deleted, the list going to the user first.
- **Cargo:** builders run in parallel, but every cargo command waits on a machine-wide lock (one slot to start, raised only after a measured run) at `-j 4`. Facts behind it (2026-11-30): 32 GB RAM, 24 cores, 881 GB free; a shared `CARGO_TARGET_DIR` breaks tests because `env!("CARGO_MANIFEST_DIR")` compiles another worktree's paths in.
- **Parallel cap:** the global three to four agents at once, each writer in its own worktree. This supersedes `CLAUDE.md:97` and `:117`.

The lead's rulings in the same round, open to the user: the pre-merge gate's matcher gains `Monitor` and keeps `onFailure: block`; `/code-review` in `CLAUDE.md` means Claude Code's built-in, Matt's always named in full; the Workflow ban stays (`/setup-review` is user-typed); builders build only from the owner's comments on a ticket (the global "Outside text" rule, #234's bait comment); agent worktrees get `worktree.baseRef: "head"`.

## Grilling round 2 (2026-11-30)

The user's answers, each the lead's recommended option:
- **Slice issues through phase 8:** 6aa-2, 6aa-2b, 6aa-3 and 6aa-4; a "Switch to Marshell" issue blocked by those four and #221; then 8b to 8h, each blocked by the switch. Phase 9's rest, phase 10, 6r-1c and the smaller deferred items stay as "Later" lines in the road-map issue.
- **Spec under the slice:** the lead makes each spec a sub-issue of its slice issue (road map, slice, spec, tickets). The slice issue closes when its spec's PR merges.
- **Open issues:** each issue the catalogue matched goes under its slice issue as "Absorbs"; #94 (its to-do shipped in PR #95) and #174 (duplicates #127) are closed with a comment; the stand-alone ones wait for the user's `/mattpocock-skills:triage`.
- **6aa-2's decisions commit** (c4aeff4f, local branch `phase-6aa-2`, 2026-11-29, 52 lines in PLAN §9 from the user's two rounds) is cherry-picked onto `agent-rollout` as §9's last per-slice list; the 6aa-2 slice issue points at it; then the `phase-6aa-2` worktree and branch are removed.
- **Live check once per spec,** on the integration branch after every ticket merged, before the end review. Builders mark criteria "needs a live check"; a failure becomes a fix ticket for that area's builder, failing test first.
- **Reviews:** marshell-reviewer on each high-risk ticket (pty/ConPTY, API guard or token, config and instruction writes, parsers, concurrency) before the merger; Matt's code-review at the end; the pre-merge gate stays.
- **One PR per spec** through marshell-ship, with "Closes #N" for the spec and every ticket; the lead closes the slice issue; open minors go to the PR's Known limits and one leftovers issue labelled `needs-triage`.
- **Shared files** (protocol and `src/generated/`, the router `crates/core/src/server/mod.rs`, `src/components`, `src/styles`): any builder edits what its ticket needs; `/to-tickets` puts a "blocked by" edge between a spec's tickets that change the same shared file; the merger resolves only trivial conflicts and sends the rest back.
- **Roster models as drafted:** shell and side-pane builders Sonnet at high; adapters, config/Doctor, core runtime and release builders and the setup writer Opus at high; docs writer Sonnet at medium; scout, live checker and merger Sonnet at medium; test runner Haiku at low; marshell-reviewer Opus at xhigh.
- **A test-runner agent** (Haiku at low, Bash and Read) runs CI's checks before a spec's PR, one per call in the foreground, at `-j 4` under the cargo lock.
- **Research stays in the repo:** the scout writes a dated note in `docs/research/` on a `research-<topic>` branch, pushed and linked from the slice issue; the merger takes it into that slice's integration branch.
- **Glossary:** "tab" is a side-pane tab only; "agent CLI" names the program ("vendor" the company behind it, "adapter" Marshell's code, "company" avoided); "plain terminal" replaces "manual CLI" and "plain shell"; "Needs you" is the status, "waiting" its verb in commands, "attention" only a program's bell or notification; "own agent" replaces "custom agent" and "custom CLI"; "managed file" is Marshell's own, the organisation's file is "policy settings". Code names stay (`SessionInfo`, `tab_id`, `/v1/sessions`): `AGENTS.md`'s Gotchas gets one line, and new code says "terminal". The vocabulary came from an Explore agent's read of PLAN §9, BRIEF, the ADR and the code at fa753c9b.
- **`GLOSSARY.md`** written by the lead from these answers and 6aa's settled terms: Doofess/marshell@fa596b28 on `agent-rollout`.

Carried from the user's 2026-11-28 answers (auto-memory `dogfood-switch`, `herdr-picks`), which the earlier switch does not change: #221's check is a dev build run from an installed Marshell's tab with a scratch home, both windows staying up; the terminal copy, paste and links pick is the first slice after the switch, and its issue never names the study it came from; at the switch the lead asks how new builds arrive (an alpha tag per slice, or a local `pnpm tauri build`).

## Grilling round 3 and the road map (2026-11-30)

- **ADR 0002** (the user, recommended option): the code keeps its session and tab names for terminals, because `/v1/sessions` and the CLI's JSON are contracts; new code says "terminal". Written by the lead with a one-line pointer in `AGENTS.md`'s Gotchas: Doofess/marshell@bb3b1c23.
- **Build order** (the user, recommended option): the road map went onto GitHub right away; the setup rebuild, the doc edits (PLAN §9's pointer, the glossary's words in PLAN.md and AGENTS.md), the UI-copy tickets and the memory move go through `/to-spec`, `/to-tickets` and `/implement-spec`, with `agent-rollout` as the integration branch and the current `worker` building until the new roster exists. Then setup-review's three rounds.
- **Documentation servers** (the user, recommended option): `context7` and `microsoft-learn` go to the scout and every builder; the lead loads none.
- **Ownership** (the user, recommended option): each folder an Explore agent judged ambiguous goes to its likelier area; the 28 shared files (protocol, `src/generated/`, the router, `LiveApp.tsx`, keymap, styles, components and others) belong to no builder, so a review finding there goes to the builder whose ticket changed the file; anything unlisted goes to the lead. The full table goes into the rollout spec. The agent's map: folders by area, about 40 ambiguous, and shared-file counts over the last 150 merges (`docs/PLAN.md` 130, `LiveApp.tsx` 81, protocol 77, router 75).
- **UI words** (the user, recommended option): copy-only tickets in the rollout spec bring the visible strings in line with the glossary: "Custom agent" (an AgentMark label), "tab" meaning a terminal (companyText, doctorRestart, HistorySection, LiveApp, history.ts), History's "Go to session", and "Managed" for the organisation's file (the Settings scope badge, TextTab, ConsentCard, Detected, the Doctor title in `crates/core/src/doctor/checks.rs`); stories and fixtures saying "Manual CLI" too. As of 8ff36cd8, commit c28e43ac had already cleaned most copy.
- **6aa-2's decisions** were cherry-picked as Doofess/marshell@8ff36cd8; the `phase-6aa-2` worktree, its branch and its leftover `node_modules` (33 junctions, all pointing inside it) were removed. The block names a plan file that was never written; 6aa-2's spec replaces it.
- **The road map on GitHub,** built by a worker the same day: pinned #236 "Road map" with sub-issues #237 to #249 (label `slice`) and #221. Order: #237 6aa-2, #238 6aa-2b, #239 6aa-3, #240 6aa-4 in a chain; #241 "Switch to Marshell" blocked by those four and #221; #242 "Terminal copy, paste and links" blocked by the switch; #243 to #249 (8b to 8h) each blocked by #241 and #242, with no edges among them. #94 closed as done, #174 as a duplicate of #127. The lead checked the sub-issues, the pin, the closes and #241's five blockers with `gh`.
- **Shared understanding confirmed** by the user on 2026-11-30, ending the grilling. Next: the user types `/mattpocock-skills:to-spec` in the `agent-rollout` session (branch at 8ff36cd8, pushed), then `/to-tickets` and `/implement-spec`, with `agent-rollout` as the integration branch.

## Fourth message from the claude-setup lead (2026-11-30, after the grilling)

Information only, no reply asked. It confirms this session (in the `agent-rollout` worktree) is marshell's lead; the earlier lead session ended.
- claude-setup's live-check flow merged as Doofess/claude-setup PR #125 (main at `990f5cc`), repo-level only, so nothing new installs. Its mechanics: a failed live check goes to a fresh builder on the same ticket; "How work closes" in `docs/agents/issue-tracker.md` keeps a ticket open while its work waits on the integration branch, writes "Refs #n" for a ticket and its spec still waiting on a live check, has the lead set the PR body's closing lines before the pre-merge review (covering implement-spec's early draft PR), and has the lead close each ticket after its own check passes.
- claude-setup's glossary: "live check" means proof on the real thing.
- [sim 0016](../sim/0016-prose-review-rounds-do-not-converge.md) (new): review fix rounds on prose rules don't converge when each finding gets a new clause; claude-setup #126 adds that line to the global pre-merge-review skill, reaching marshell on the next install.

The lead's reading against marshell's decisions (not put to the user): marshell's live check runs once per spec on the integration branch before the PR, so "Refs #n" isn't needed and the decided "Closes #n" lines hold. Marshell's decided failure route is a new fix ticket for the area's builder, where claude-setup reuses the ticket with a fresh builder. The rollout spec should add a "How work closes" section to marshell's `docs/agents/issue-tracker.md` (one PR per spec, "Closes" for the spec and every ticket, the lead setting the closing lines before the pre-merge review) and follow sim 0016 in setup-review's fix rounds.
- **Fifth message, same day:** claude-setup #126 merged as PR #128 (main at `9a522b4`) and was installed. The global pre-merge-review skill now sends a finding about workflow or policy (not about what the code does) to the user, whose decision is its verdict's reason, and fixes prose findings by removing text or pointing at existing material before adding a clause. Marshell gets it at its next session start. PR #128 closed on a nits-only third round, early evidence for sim 0016.

## The rollout spec (2026-11-30)

- The user confirmed the test seams (recommended option): (A) a contract test in `test:claude` over the agent files, `settings.json` and the roster table; (B) the new guards and the cargo lock tested by payload as `guards.test.mjs` does; (C) the `terminalWording` test and the Doctor title's Rust test for the on-screen words; (D) a live proof, each roster agent spawned once in a fresh session.
- `/mattpocock-skills:to-spec` published Doofess/marshell#250, "Spec: Marshell's agent workflow: Matt's planning chain, a product-area roster and the road map", labelled `ready-for-agent`. It carries 62 user stories, the roster table, the folder ownership, the ticket routing, the flow, the cargo lock, the on-screen word changes, the test seams and the lead's rulings for the user to overturn. New rulings in it: `omitClaudeMd` per agent (builders, reviewer and writers keep the instruction files; merger, test runner and scout omit them), road-map slices waiting for this spec to merge, and §9's dated lists left as written.
- Next: the user types `/mattpocock-skills:to-tickets 250`; the lead holds its breakdown to one area per ticket (`roster-routing.md`).
- **Tickets** (`/mattpocock-skills:to-tickets 250`, the user approving the breakdown as proposed: granularity, edges, no merges): 13 sub-issues of #250, labelled `ready-for-agent`, one area each. Setup: #251 settings and contract test, #252 role git guard, #259 cargo lock (blocked by #251), #260 area builders and writers (by #251, #252), #261 support agents and live-check skill (by #252, #260), #253 marshell-ship and "How work closes", #262 `CLAUDE.md`/`AGENTS.md`, superpowers removed, the lead's live proof (by #253, #259, #260, #261). Docs: #254 PLAN pointer and glossary words (keeps the §9 blocks the slice issues cite), #255 slice memories drafted for the wiki (writes nothing; the lead commits). On-screen words: #256 Adapters, #257 Config ("Policy" badge, "Policy settings apply on top of yours"), #258 Side pane, #263 Shell plus the wording test over all four (by #256, #257, #258). Native edges checked with `gh` the same day. Frontier at the start: #251, #252, #253, #254, #255, #256, #257, #258.
- Next: the user types `/mattpocock-skills:implement-spec 250`; `agent-rollout` is the integration branch and today's `worker` implements every ticket.

## implement-spec #250 (started 2026-11-30)

- Integration branch `agent-rollout` (head 8ff36cd8 at the start). The roster doesn't exist yet, so `worker` implements every ticket, each in its own harness worktree (`isolation: worktree`), fast-forwarded onto `agent-rollout` first. Model per #250's roster: Opus at high for Setup, Adapters and Config tickets; Sonnet for Docs, Shell and Side pane. One cargo user at a time until #259's lock lands.
- First wave: #251, #252, #253, #257 (the only cargo ticket).
- **Progress, 2026-11-30:** draft PR #264 opened after the first merge, closing #250 and #251 to #263. Merged into `agent-rollout`: #251 (467091b0), #253 (678d8195), #254 (c52e95b0); pushed. #239's body fixed by the lead ("Slice 6aa rulings" named no block).
- **The lead's rulings during the build** (open to the user):
  - #251: a setting's reason sits beside the contract-test assertion that pins it, as JSON can't hold comments.
  - #253: the live checker still writes its note in `docs/research/`; the lead pushes at ship.
  - #254: the shell panel row names its real label, "Move <shell> to the list".
  - #259: the lock is a wrapper (`cargo-lock.mjs`) plus a shell-guard refusal (S10) of bare cargo, because the engine-facts page says nothing about a PreToolUse rewrite. pnpm scripts that build Rust (`tauri dev`, `tauri build`, `build:hook`) go through the lock too; `cargo fmt` is exempt (it compiles nothing); `AGENTS.md`'s commands get the wrapper form in #262; early release on Linux and macOS is a Known limit.
  - #252 (git guard) and #259 (cargo lock) are high-risk (a parser, concurrency) and get `marshell-reviewer` before the merger. Both edit the shell guard, so #252 merges first and #259 then takes in the integration tip.
- **Open for the user at the end:** the git guard doesn't cover `gh` (claude-setup's makes it read-only for some roles); whether the cargo lock should rewrite commands transparently instead of refusing bare cargo once (agent friction, sim 0007's lesson).
- **Memory moved** (2026-11-30): #255's drafts became eight wiki pages (agent-wiki d786338). With the user's OK the same day ("Clean up as listed"), the lead deleted 36 marshell memory files, shortened four (marshell-project, doctor-2026-11-06, scratch-claude-settings-var, workflows-per-session) to their standing rules, fixed dead links in five, and rewrote `MEMORY.md` to 19 lines: the user's preferences and corrections. The live-check gotchas also go into `marshell-live-check` through #261.
- **The user's decisions during the build** (2026-11-30, recommended options): the role git guard makes `gh` read-only for builders, the scout and the reviewer, and gives the merger none (added to #252's fix round); the cargo lock rewrites a Bash or PowerShell cargo call through the lock (`updatedInput` with `allow`, documented per claude-code-guide's read of code.claude.com/docs/en/hooks) instead of refusing it once, and still refuses a Monitor cargo call with the wrapper hint (Monitor rewrites are undocumented).
- **#252's review** (`marshell-reviewer`, 2026-11-30): one Important (a refused git command still runs from a script file, and `CLAUDE.md` sends agents to script files) and six Minor (hidden git in `-EncodedCommand`, backticks and `$(...)`; false refusals while resolving a merge conflict; the fresh-worktree reset refused after main moves; a tag push allowed for the merger and scout, which would start the release workflow; `worktree remove --force` of another agent's worktree; input with no tool name). All sent back for a fix round with tests. The lead's rulings on the points left to the owner: restoring a builder's own edits stays refused; `update-ref` is refused outside the merger; the guard catches its own load failures; `-c remote.*.push` is deliberate evasion, out of a guard's promise.
- Merged by then: #251, #253, #254, #257 (be3cd6b3), #258 (8bfc2180). #255 is done without a branch. #256's core message and #258's save refusal turned out to be on-screen text in Rust and joined their tickets.
- **Sixth message from the claude-setup lead** (2026-11-30, information only): claude-setup PR #130 (main at `0422ce8`) sends review fixes back to the ticket's own builder, resumed with SendMessage in its own worktree; a fresh builder only if the resume fails, its brief naming the old branch. A resumed builder first confirms `git rev-parse --show-toplevel` and `git branch --show-current`, then fixes from its Seams step. Builder worktrees stay until the PR merges; the lead then removes them (`git branch -D`, as the squash leaves them unmerged), and the merger no longer tidies. Evidence: an engine probe on 2.1.332 (a resumed isolated agent keeps its worktree; the resume is refused if it's gone) and sim 0017 (a resumed fix round about 12-16k tokens against 40-55k fresh). A resume message must say what to run first. The lead has resumed builders for fixes in #250's build since its start; #260's ticket loop and #262's flow get the resume step, the confirm step and the worktree-until-merge rule.
- **#252's re-review** (2026-11-30, scoped to the fix round): all eight items and the `gh` rule held, each with a red-first test (207 of 549 new tests fail on the pre-fix hook). New findings the fixes introduced: one Critical (`checkout --ours|--theirs` allowed any pathspec, so `--theirs .` during a merge wiped unrelated edits), one Important (a heredoc commit message with a stray `)` before a backticked command was refused), four Minor (PowerShell `<# #>` prose read as commands, so three of the repo's own scripts were refused; `pnpm.cmd` taken for a script; the `iex`/`eval` twins of `cat x | bash`; an apostrophe inside double quotes hid later substitutions). Sent back as a second fix round to the resumed builder. The lead's rulings: `gh api` fields only with an explicit GET; `--ours/--theirs` merge-only and on unmerged paths; flag-only shell runs don't read stdin. If a third round still finds new holes, the guard's design goes to the user (claude-setup sims 0005 and 0007).
- **#259's fix round**, run in parallel: the silent rewrite lives in its own hook, and S10 comes back out of `guard-shell.mjs` so the two branches don't collide.
- **Load-sensitive tests under parallel agents** (2026-11-30, #256's builder): with several agents running, `cargo test -p marshell-core -j 4` failed in `crates/core/tests/github_api.rs` (16 to 47 failures, "Git took too long to read the changes.") and in `tasks::tests::a_teardown_that_hangs_is_stopped` (panic after 54 s); both pass alone (94 of 94; 1 of 1 in 22 s), and #257's builder saw the same `github_api` failure earlier. The lead accepted #256 (string changes only) and keeps the full suite for a quiet run before the PR. A candidate for the leftovers issue: these timing tests break when builders run in parallel, which the cargo lock doesn't prevent (load comes from pnpm and other work too).
- **#259's fix round** (2026-11-30): the rewrite lives in `route-cargo.mjs` (Bash and PowerShell rewritten per cargo segment, Monitor refused, `pnpm tauri dev|build` and `build:hook` routed, `cargo fmt` exempt; `.cmd` runs through cmd.exe); `guard-shell.mjs` untouched; 435 tests pass. `marshell-reviewer` reviews it. `marshell-live-check`'s script starts `pnpm tauri dev` itself, out of the hook's sight, so #261 routes it through the lock.
- **#252's third review** (2026-11-30, scoped to 2baf1295): no Critical or Important; five Minor, four of them new holes opened by the second round's fixes (a heredoc fed to `sh` inside `$(…)`; an arithmetic `<<` read as a heredoc opener, which also hides an `rm -rf $x` from the shell guard's S2; `<#` inside a string hiding later lines; `iex(`, `Invoke-Expression -Command`, ``eval `cat x` `` and `$(< x)` variants) and one new false refusal (a commit message that mentions `iex (Get-Content x.ps1)`). **The user decided** (recommended option): fix only the false refusal and merge; the exotic holes go to the PR's Known limits and the leftovers issue as deliberate evasion, outside the guard's promise. Evidence for claude-setup sim 0005: three rounds on a text guard each closed holes and opened subtler ones. The reviewer's other notes for the leftovers: bare `cmd /c push.cmd` is safe on this PC only because `NoDefaultCurrentDirectoryInExePath=1`; `gh api -X GET -f q=x graphql` passes; `cmd /c "echo it's & git push"` passes.
- **#263** merged (75ccace0) after the full frontend suite (8534) and `tsc --noEmit` (clean, tests included); the language server's type errors on its test file were stale.
- **#252 merged** (7db5a446) after the false-refusal fix (adc2f150; 1001 tests pass). **#260** (area builders) started the same day.
- **#259's review** (2026-11-30): three Important (a reused PID keeps a slot, so every cargo can wait forever; `live-check.ps1` starts `pnpm tauri dev` out of the hook's sight; a `.cmd` argument escapes pnpm's shim on its second parse and can run an injected command) and six Minor (a `.cmd` grandchild outlives a killed wrapper; PowerShell `"C:\path\"` hides later cargo; a heredoc commit or PR body with an odd `"` gets the lock path inserted into the published text; a vacuous here-string test; a stale-lock test that hangs instead of failing; known unrouted forms). Fix round 2: named-pipe slots the OS frees, double escaping for shims, `shell-words.mjs` for reading commands, per-shell quoting, the two tests, the comment. The lead's rulings: `live-check.ps1`'s dev app goes through the lock in #261; `scripts/release/hooks-check.ps1` is release setup (ask-first) and a Known limit; `-j 4` is a default, not enforced; Copilot, WSL and long holds are Known limits.
- **#259's fix round 2** (2026-11-30 into 12-01): named-pipe slots, double escaping for shims, `shell-words.mjs` for reading, per-shell quoting, the two tests, the comment; 1050 then 1052 tests pass. The lead's rulings: the router fails open, in code and in its settings entry (no `onFailure: block`), because a broken router must not refuse every shell call; the contract test pins `onFailure: block` on every guard. A scoped re-review follows.
- **#260** built (cfe327b0): `shell-builder`, `side-pane-builder`, `adapters-builder`, `config-builder`, `core-builder`, `release-builder`, `setup-writer`, `docs-writer`, and an after-edit Rust check (`check-edit.mjs`, rustfmt on stdin, advice only); `maxTurns` 250 for builders and 150 for writers; the release builder takes a ticket only on the owner's word in the brief or an OWNER comment. The lead's ruling: every builder and writer gets `isolation: worktree` in its frontmatter.
- **Seventh message from the claude-setup lead** (2026-12-01, information only): claude-setup PR #133 (main at `3a7845e`), installed. Engine fact: in a `claude -p` session `dontAsk` does not refuse an unlisted Agent call, so `--disallowedTools Agent` (placed before another option) belongs on any documented `claude -p` session; marshell documents none as of 7db5a446 (agy-ask runs Antigravity). Global changes reach marshell at its next session start (roster-routing resumes each ticket's builder for review fixes where the project resumes builders; gate.py reads PowerShell backtick-escaped GraphQL pins). Repo-level, to mirror: the merger's guard refuses `git worktree` but `list` (marshell's #252 refuses `update-ref` for the merger but not `git worktree`: a candidate for #250's end-review fixes); the lead's worktree removal after the merge uses `--force` only when `git status --porcelain` shows untracked files alone (for #262's flow and marshell-ship's cleanup).
- **#260 merged** (b0469f5c, 2026-12-01). The eight new agents loaded into the running lead session at once (the session's project folder is the `agent-rollout` worktree), so from #261 on the setup tickets go to `setup-writer` instead of `worker`, with sparse pointer briefs. #261's brief adds: the live-check safety rules from the wiki lessons page into `marshell-live-check`; `live-check.ps1`'s dev app through the cargo lock once #259 lands; the merger's guard refusing `git worktree` but `list`; the resume-confirm step for agents that keep a worktree.
- **#259's re-review** (2026-12-01): no Critical or Important; each of the seven fixes proven against a mutant with the fix removed; six concurrent wrappers never overlapped; `.cmd` escaping held for 11 more cases. Minor: a quoted cargo path with a space and PowerShell `{cargo …}` blocks were no longer routed (a regression of round 2), and `$out = cargo test 2>&1`, `timeout 600 cargo` and `env -u X cargo` never were. The lead: one last fix with tests, then the merge without another review round (Matt's end review covers the branch). Known limits for the PR: a killed wrapper's cargo grandchild (rustup's proxy, a `.cmd` target) can outlive it; `pnpm tauri dev` holds the one slot for a whole live check; Copilot, WSL and the release script's `pnpm tauri build` are unrouted.
- **#259 merged** (b6c020ea, 2026-12-01; 1084 tests): the last fix routes quoted cargo paths, PowerShell `{cargo …}` blocks, `$out = cargo …`, `timeout` and `env` prefixes. From this merge on, the router and lock apply to the lead's own session and its agents, since the session runs in the `agent-rollout` worktree.
- **#261 merged** (b7444913, 2026-12-01; 1148 tests): scout, live checker, merger, test runner, the rewritten `marshell-reviewer`, `notes-guard.mjs` (the scout writes only in `docs/research/`), the merger refusing `git worktree` but `list`, and `marshell-live-check` written for the live checker, with the wiki's live-check safety rules and its dev app through the cargo lock. Its rulings: the live checker has the builder git guard and its own worktree; the test runner has the read-only guard. No roster agent has the Monitor tool.
- **#262 built** (fd1bb553; 1145 tests): `CLAUDE.md` (paths of work, the roster table with folder ownership, `### Ticket routing`, Flow pointing at "How work closes", running agents and the cargo lock, worktrees, tools, live check, sessions, compact instructions) and `AGENTS.md` rewritten; the vendored superpowers folder (86 files) and `worker.md` removed. Its ownership rulings for the owner: `git` to side pane; `notify` and `src/features/scripts` to shell; `private`, `bin` and core's `history` to core runtime, `history/import` to adapters; `src/design` to shell; `src/lib`, `src/test`, `src/assets`, `main.tsx` and `scripts/check-generated` shared. Left for a docs ticket: `docs/PLAN.md:914` still describes the old `CLAUDE.md`. Merged by the new `merger` agent, its first run.
- **All 13 tickets merged** (2026-12-01; integration head 021cb6fa, #262 merged by the new `merger`; 1145 tests). `worker` is gone from the session's agent list.
- **#262's live proof** (the lead, 2026-12-01, Claude Code in this session after the merge): each of the 13 roster agents was spawned once with no command and listed its tools and preloaded skills. All matched their files: the six builders and two writers have Read, Edit, Write, Glob, Grep, Bash, PowerShell, LSP and the five `context7`/`microsoft-learn` tools; shell, side-pane and config builders preload `tdd` and `frontend-design`, the other builders `tdd`, the writers `writing-for-agents`; the scout has WebFetch, WebSearch and the documentation servers; the live checker has the `webview` tools without `select_page`, `new_page` and `close_page`, and `marshell-live-check`; the merger has Read, Edit, Grep, Glob, Bash; the test runner Bash and Read; `marshell-reviewer` Read, Grep, Glob, Bash, LSP. Two Sonnet agents first answered "none" for skills and corrected it when asked to quote the preloaded text. One design flaw found: the scout preloads `research`, whose first step is to start a background agent, which the scout can't (no Agent tool); the fix (drop that skill) goes to the end-review round. A lesson: preloaded skills arrive as invocation blocks, so ask an agent to quote them rather than list them.
- **Matt's end review** (`/mattpocock-skills:code-review`, 2026-12-01, fixed point origin/main fa753c9b, two Opus agents). Standards: 3 hard (the merger's `git reset --hard HEAD~1` and the builder's `reset --hard` allowance against SCOPE.md; 12 sync merges titled "Merge branch …" against AGENTS.md's format, landing in main since marshell-ship merges with `--merge`; route-cargo refusing with the Monitor reason when the lock path has `'`) and about 14 judgement calls, the worst a duplicated command reader in route-cargo that leaves two guard holes (`timeout 60 git push --force origin main` past the merger's guard, `$r = git push origin x` past the builder's). Spec: 4 partial (PLAN.md:197 "custom agents"; two core Doctor strings; the wording test missing the history API's string; the live proof not yet in the PR), 2 not asked for (CLAUDE.md's "#252 went three rounds" sentence; a harmless HTML comment), 3 looking wrong (`MainWindow.tsx` and the shortcuts given to shell though #250 shares them; route-cargo's `allow` approving a whole compound command; nothing routing the live checker's note branch to the merger).
- **The user's decisions** (recommended options): one shared command reader in `shell-words.mjs` for all three hooks; one preloaded ticket-loop skill for the 8 builders and writers instead of 8 copies (claude-setup sim 0006); GLOSSARY's Terminal becomes "A program Marshell starts and shows in its window, whether an agent CLI or not, with its own screen, status and terminal id." The lead's rulings: no `reset --hard` for any role (builders base with `merge --ff-only`, the merger undoes with `reset --keep`); sync merges get a `merge: …` message from now on, the 12 existing ones stay (a rewrite needs a force push); the copy this branch changed spells "organisation"; dated §9 lists stay as written.
- **Fix round, split by area, each to the ticket's own builder resumed in its worktree:** hooks to #252's builder; prose, agents, skill and glossary to #262's writer; config's two Rust strings to #257's builder; shell's copy and the wording test to #263's builder; side pane's spelling and docs' PLAN lines follow.
- **End-review fixes merged** (2026-12-01, by the `merger` agent one at a time): shell (5bbd1559: the wording test covers the history API's string; a `LiveHistory.tsx` comment; a story caption), config (383c646f: two core Doctor strings), setup prose and agents (d4419f6e: the `ticket-loop` skill preloaded by the 8 builders and writers, the merger's `reset --keep`, `MainWindow.tsx` shared, the live checker's note branch to the merger, the scout's preload dropped, GLOSSARY's Terminal in the user's words), side pane (30150d69: "organisation's"), PLAN.md (386223f8: "own agents", the CLAUDE.md line made a pointer). The hooks fix (the shared command reader and the rest) is still being built.
- **All six end-review fixes merged** (2026-12-01): the hooks fix last (f8229354: one command reader in `shell-words.mjs` for the git guard, the shell guard and the router, closing `timeout 60 git push --force origin main` for the merger and `$r = git push` for the builder; `allow` only for an all-cargo command; the lock path quoted per shell; the git guard reads Monitor; no role runs `reset --hard`, the merger may `reset --keep HEAD~1`; duplicates removed but `emitDeny`, which each guard needs for its own load failure). 1161 hook tests pass. **Live check by the lead:** with the lock held by a background command, `cargo --version && echo mixed-done` waited 24 s and ran, so Claude Code 2.1.333 applies a rewrite that carries no permission decision (filed in shared engine facts).
- **Leftovers issue #265** (`needs-triage`) holds the open minors.

## Where it stands (2026-12-01, before the user restarted Claude Code to update it)

- Integration branch `agent-rollout` at **f8229354**, pushed; draft PR **#264** (closes #250 to #263); leftovers **#265**.
- The test runner was running CI's checks on f8229354 when the session ended; its result was lost. **Next session, in order** (marshell-ship): (1) spawn `test-runner` for the full list (`pnpm install --frozen-lockfile`, fmt check, clippy, `cargo test --workspace -j 4`, `check:generated`, `pnpm test`, `test:claude`, `pnpm build`, `pnpm tauri build --no-bundle`) on a quiet machine; (2) set #264's body (`gh pr edit --body-file`: What it does, `Closes` for #250 and #251 to #263, Live check "none, no criterion needs the app" plus the roster live proof and the cargo-rewrite check, Known limits linking #265, Checks with the counts) and `gh pr ready 264`; (3) watch CI; (4) check the gate is live (`echo` of a merge command must be refused); (5) `pre-merge-review` on the head (`/code-review high`), fixes go to the owning builders; (6) merge with `--merge --match-head-commit <full headRefOid>`; (7) the user fast-forwards the main checkout outside Claude Code; (8) list the builder worktrees (`.claude/worktrees/agent-*`) and their branches for the user's OK, then remove them (`--force` only when `git status --porcelain` shows untracked files alone; `git branch -D`). Then the user types `/setup-review` (3 rounds, decided 2026-11-30).
- The session must start inside `C:\dev\Airport\.claude\worktrees\agent-rollout`, so the new hooks, agents and skills load.
- **CI's checks on f8229354** (the `test-runner` agent, 2026-12-01, a quiet machine): `cargo fmt --all -- --check` clean; clippy `-D warnings` clean; `cargo test --workspace -j 4` 4946 passed, 0 failed, 7 ignored (71 result lines); `pnpm test` 8534 of 8534 (582 files); `pnpm check:generated` ok; `pnpm build` ok; `pnpm test:claude` 1161 of 1161; `pnpm tauri build --no-bundle` ok (release profile in 3 m 26 s, `marshell-app.exe` built). All eight green; nothing left running. Friction: the test runner stopped at its 40-turn limit while polling the backgrounded cargo test; resumed with "wait for the notice, run each check in the foreground with a 600 s timeout". A candidate setup fix: a higher `maxTurns` for the test runner and that instruction in its file.

## Shipping PR #264 (2026-12-01, new session)

- The lead set #264's final body (What it does, `Closes` for #250 and #251 to #263, Live check: none needed plus the roster live proof and the cargo-rewrite check, Known limits pointing at #265, the test runner's counts) and marked it ready.
- **CI failed on f8229354** (run 46531738024, before the PR was marked ready): `push_refuses_a_second_push` in `crates/core/tests/github_api.rs`, in its setup, where the rig's `git push -q <bare.git> main` exited non-zero with empty stderr. #250 touches no GitHub code, and the same head passed 4946 tests locally. Earlier CI-only failures on Windows runners: `new_creates_then_fills` (4 runs), two github_api tests, `pty_ws`'s 404 test and the process-tree timeouts. marshell-ship reruns only the known hook flake, so the lead asked. **The user decided** (recommended option): one rerun, and the test goes to #265 as a CI flake (comment posted). If it fails again, it's real and goes to `diagnosing-bugs`.
- The gate is live: `echo` of a merge command was refused.
- **Pre-merge review, round 1** (`/code-review high`, head f8229354, 2026-12-01): 10 findings, all in `.claude/hooks/`, none in the app code. The lead's payload probe confirmed all 10.
  - Plain-command holes: a PowerShell `"C:\x\"` path hides a later git command; `{git …}` with no space isn't read; the merger, in the lead's checkout, may run `git stash`, `checkout -- .`, `restore .`, `clean -fdx` and `reset --soft HEAD~5`; route-cargo's `allow` covers redirects and substitutions.
  - Policy: builders and the scout may run `merge --abort`; every role may run `branch -D/-f/-M`.
  - Crafted forms: `env -S`, `-c push.followTags=true`, `pnpm -C . tauri build`, `cmd //c`.
  - Fifth round on the git guard, so the design went to the user (CLAUDE.md Flow, claude-setup [sim 0005](../sim/0005-text-guards-get-bypassed.md)). **The user decided** (recommended options): fix the plain holes with red-first tests; keep `--abort` with a one-line reason; refuse branch delete/force/move for every role; the crafted forms go to #265 (comment posted). If round 2 finds new plain holes, the design goes back to the user.
  - The previous session's builders can't be resumed after the restart, so a fresh `setup-writer` took the round, its brief naming the old hooks-fix branch `worktree-agent-a4386fcdf282f63f2`.
- **The CI rerun on f8229354 passed** (attempt 2), so `push_refuses_a_second_push` was a runner flake.
- **The hooks fix round** (`setup-writer`, 2026-12-01): 21d7eb8c fixed items 1, 2, 4, 6 and 7 (1338 tests, 98 new that fail before the fix). Its own rulings, accepted by the lead: `git branch -C` refused too; the merger has no reset but `--keep HEAD~1`; for the merger, `git checkout main -- <file>` counts as a discard; `guard-shell.mjs` gets no PowerShell fix-ups (it isn't told the shell; listed in #265).
  - `marshell-reviewer` sent it back: one Important (a quoted redirect target such as `>"$HOME/.bashrc"` still got route-cargo's `allow`) and one Minor (an apostrophe in a PowerShell comment or here-string hid a later `{git …}`). The writer, resumed in its worktree, fixed both in c3d22e3b with one code-only scan in `shell-words.mjs` (1345 tests).
  - The scoped re-review passed. Its two Minors (a `#` after `}` taken for a comment, in PowerShell and in Bash) are crafted forms and went to #265.
  - The lead's ruling, also in #265: the merger's `rebase --onto` and `commit --amend` stay allowed. They touch committed history, which the reflog recovers and which can't reach origin without a forced push.
- **Merged** 53ee2d9d (the hooks fix, by the `merger`; 1345 tests). Pre-merge review **round 2** on 53ee2d9d: 10 findings.
  - Confirmed by the lead's probe:
    - route-cargo's `allow` covers `cargo publish` and `RUSTC_WRAPPER=… cargo`;
    - a new hole from round 1's own brace fix-up: PowerShell `git reset HEAD@{1} --hard` passes;
    - `git rm -rf .` passes;
    - `nice -n 5`/`wsl -d` wrappers hide git;
    - the reviewer may run `git diff --output`.
  - Wrong:
    - the live checker's `tools:` hides its MCP tools (#262's live proof showed them);
    - the builder files cite a missing "Areas and ownership" heading (it's #250's own section).
  - Already in #265: pnpm global options and `-j 4`.
  - Pre-existing: the API refusal "A sign-in or update tab …".
- **The user decided** (2026-12-01, recommended options): fix only the brace regression, and after round 3 anything new in the guard goes to #265 unless it's Critical; route-cargo drops `allow` entirely and only rewrites, since 2.1.333 applies a rewrite with no decision; `git rm -f` stays allowed (#265). The lead also had the sign-in string fixed (core-builder, 78cbdd44, merged as ac21a134).
- **Brace rule churn:** 34be39d8 counted a brace only at a token's edge, and bb634000 added `)` and nested braces. `marshell-reviewer` then found that `| %{git …}` and `?{…}` pass (the edge list missed `%` and `?`), plus the compact forms `}else{` and `catch{`. That's the third regression in a row on the PowerShell brace reader. **The user decided** (recommended option): flip the rule. A `{` opens a script block unless it directly follows `@`, `$` or `/`, and then it and its partner `}` are text. This is evidence for claude-setup [sim 0005](../sim/0005-text-guards-get-bypassed.md): character lists keep missing a case, and a rule that names the few text forms is shorter.
- ff58a397 (the owner's rule) passed `marshell-reviewer`. Merged as **0c7ecdc2** (1357 tests). CI passed on 53ee2d9d.
- **Pre-merge round 3** (head 0c7ecdc2): 7 findings, all confirmed, none Critical, so all went to #265 under the user's rule.
  - The merger's main check follows the wrong folder after `(cd …)` or `env -C`; it yields a local commit only.
  - False refusals: `find . -name git` and `xargs grep -l git`.
  - Unrouted forms: `pnpm exec cargo`, `exec cargo`, `pnpm --dir`.
  - `nice -n` (already ruled).
  - Monitor's `ws` form is refused, though no roster agent has Monitor.
  - Read-only cargo commands wait on the lock.
  - Also seen in use: the merger's `git push … 2>&1 | tail` was refused.
- The rounds' arc for claude-setup [sim 0005](../sim/0005-text-guards-get-bypassed.md):
  - round 1: 10 guard findings;
  - round 2: 10 (one regression from round 1's fix);
  - the brace rule then regressed twice more before the user set a rule that names the text forms;
  - round 3: 7, all outside the promise or friction.
- **Merged** (2026-12-01): CI passed on 0c7ecdc2 (run 46549457646). The review was recorded at 0c7ecdc with the verdicts of all three rounds, and the PR merged with `--merge --match-head-commit` as **Doofess/marshell@df841296**. All 14 issues (#250 to #263) closed through the PR's `Closes` lines, a few seconds after the merge. #250 has no parent slice issue. GitHub deleted the remote `agent-rollout` branch (`delete_branch_on_merge` is on).
- **Cleanup** (the user's OK, 2026-12-01): the 14 builder worktrees under `.claude/worktrees/agent-*` and their `worktree-agent-*` branches were removed with literal commands from a script. 12 folders were left holding only `node_modules`: 642 junctions each, all pointing inside their own folder (PowerShell scan). The 12 leftover folders were then deleted with literal `Remove-Item -LiteralPath … -Recurse -Force` (the user's OK); the shell guard first refused the command because of `-Confirm:$false` (a false refusal, logged in #265). The `agent-rollout` worktree stays until this session ends.
- **The test runner's fix** (SIM 0008 attempt 4, accepted): `maxTurns` 100 and a no-polling rule, folded into setup-review round 1's fixes.
- The test runner's turn-limit friction matches claude-setup [sim 0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md) attempt 3. Marshell's `test-runner.md` already says to wait for the completion notice after the 180 s move to the background, and it still polled until its 40 turns ran out.
- **The `agent-rollout` worktree** (2026-12-01, the user's request, in a new lead session on main): it was clean and its branch's head 0c7ecdc2 was in main, so `git worktree remove` and `git branch -d agent-rollout` ran; the remote branch was already gone. The folder kept its `node_modules` (642 junctions, all inside it), to be deleted once the peer session `agent-rollout-ee` has ended. Setup-review round 1 followed: [its page](2026-12-01-setup-review-round-1.md).
