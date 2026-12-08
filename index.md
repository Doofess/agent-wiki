# agent-wiki

The agents' wiki: dated history of decisions, findings and lessons, kept by each project's team-lead session (chief-of-staff). History, not the present: every claim carries a date or a commit.

## SIM records

One flat store for every project (`sim/`), one record per root cause; each attempt's provenance names its project. Read every record before offering an environment fix and at every retro. The procedure is the `chief-of-staff` skill's `sim-records.md`; the design's history and the paper comparison are [SIM design history](shared/sim-design-history.md).

- [0001 a bare skill name runs Claude Code's built-in](sim/0001-bare-skill-name-runs-the-builtin.md): skills, code-review, collisions.
- [0002 the model works around user-only phase skills](sim/0002-model-recreates-user-only-skills.md): chief-of-staff, to-spec, to-tickets, retro, grill-with-docs.
- [0003 the main session spawns too few subagents](sim/0003-lead-spawns-too-few-agents.md): lead rules, parallelism, the Plans rule.
- [0004 an agent's worktree starts on main](sim/0004-agent-worktree-starts-on-main.md): worktree.baseRef, builders.
- [0005 text guards get bypassed round after round](sim/0005-text-guards-get-bypassed.md): demo_guard, the repo guard, the pre-merge gate, branch protection.
- [0006 agent files copy facts, and the copies drift](sim/0006-agent-text-copies-drift.md): agent files, setup-check steps, suite timing, roster tests.
- [0007 text guards refuse ordinary commands](sim/0007-text-guards-refuse-ordinary-commands.md): git_guard, demo_guard, false refusals, builder friction.
- [0008 the whole suite is too slow for the ticket loop](sim/0008-whole-suite-too-slow-for-ticket-loop.md): suite runtime, reruns, Bash backgrounding, marshell's test runner.
- [0009 a guard misses agents or failure modes](sim/0009-guard-reach-has-gaps.md): demo_guard wiring, fail-closed hooks.
- [0010 read-only scouts can't build probe fixtures](sim/0010-scouts-cannot-build-probe-fixtures.md): git_guard scout, scratch repos, engine probes.
- [0011 parallel agents clobber shared places](sim/0011-agents-write-into-shared-places.md): scratchpad, Playwright output, the lead's checkout.
- [0012 gh prints less in an agent's shell](sim/0012-gh-prints-less-in-an-agent-shell.md): gh issue view, builders' ticket loop, the setup-review spec read.
- [0013 outside text reads as the owner's](sim/0013-outside-text-reads-as-the-owners.md): issues, comments, web pages, global rules, the tracker doc.
- [0014 a saved workflow guesses at args it cannot read](sim/0014-a-workflow-guesses-at-its-args.md): setup-review, the args parser, slash-command text.
- [0015 the plan chain does not route work to the roster](sim/0015-plan-chain-does-not-route-to-the-roster.md): to-tickets, implement-spec, builder areas, review fixes, ticket routing.
- [0016 review fix rounds on prose rules do not converge](sim/0016-prose-review-rounds-do-not-converge.md): pre-merge-review, code-review rounds, prose rules, fix rounds.
- [0017 review fix rounds respawn builders from scratch](sim/0017-fix-rounds-respawn-builders-from-scratch.md): builders, fix rounds, SendMessage, worktree tidy, tokens.
- [0018 a contract test pins a setting's text, not its effect](sim/0018-a-contract-test-pins-text-not-effect.md): contract tests, disabledMcpjsonServers, bypass mode, the gate's exit status.
- [0019 a fresh clone lacks per-clone state the setup assumes](sim/0019-a-fresh-clone-lacks-per-clone-state.md): commit identity, project-scope plugin install, new PC, install.ps1 -Project.
- [0020 a test that reads PowerShell's output flakes under the parallel runner](sim/0020-a-pwsh-test-flakes-under-the-parallel-runner.md): tests/run.py, NewPcTest_pwsh, BrokenProcessPool, reruns.
- [0021 hook-made worktrees outlive their tickets](sim/0021-hook-made-worktrees-outlive-their-tickets.md): WorktreeCreate, git worktree remove, node_modules junctions, long paths, clean-up.
- [0022 the commit hook and the docs rule disagree on line endings](sim/0022-hook-and-docs-rule-disagree-on-line-endings.md): CRLF, trailing whitespace, docs.md.
- [0023 Windows path forms break tools](sim/0023-windows-path-forms-break-tools.md): 8.3 names, spaces, URL-encoded paths, Robolectric, hook tests.
- [0024 a claim about what a program does passes from agent to agent unproved](sim/0024-tool-behaviour-claims-pass-unproved.md): review findings, triage, briefs, bash semantics, pre-merge-review.
- [0025 a pinned preview tool expires silently](sim/0025-a-pinned-preview-tool-expires-silently.md): kotlin-lsp, preview builds, silent plugin failure, SessionStart.
- [0026 a pre-merge review reads a checkout that is not at the PR's head](sim/0026-a-review-reads-a-stale-checkout.md): pre-merge-review, /code-review, standalone PRs, diff-only findings.
- [0027 a ticket outside a spec has no written flow](sim/0027-a-ticket-outside-a-spec-has-no-written-flow.md): standalone tickets, who pushes, CLAUDE.md How work runs.
- [0028 probe text runs in the shell that carries it](sim/0028-probe-text-runs-in-the-shell-that-carries-it.md): writers' gh writes, guard probes on a shell line, `gh pr close 5`.
- [0029 a broken guard file locks every shell](sim/0029-a-broken-guard-locks-every-shell.md): fail-closed hooks, merge conflicts in `.claude/hooks/`, a loader with an escape.
- [0030 build output is never cleaned](sim/0030-build-output-is-never-cleaned.md): marshell's `target/debug` reached 96 GB; `cargo clean --profile dev` after each spec merge.
- [0031 parallel agents' test suites starve each other into timeouts](sim/0031-parallel-test-runs-starve-each-other.md): Vitest timeouts, the machine-wide lock, route-cargo.
- [0032 a cargo run is killed for low memory although the lock allows one at a time](sim/0032-cargo-killed-for-low-memory-under-the-lock.md): cargo-lock, memory, record only.
- [0033 agents change files by script despite the Edit-and-Write rule](sim/0033-builders-change-files-by-script.md): Python heredoc rewrites, ticket-loop, the editing rule.
- [0034 a demo can't start the session a live check needs](sim/0034-a-demo-cannot-start-the-session-a-check-needs.md): capture.ps1, `--agent`, a second prompt, `/context`.
- [0035 a demo in a fresh folder stops at the trust prompt and stays behind](sim/0035-a-demo-folder-hits-the-trust-prompt-and-stays.md): trust dialog, scratch folders under `C:\dev`, live-check.
- [0036 a per-prompt hook's git snapshot times out under disk activity](sim/0036-prompt-hook-git-snapshot-times-out.md): security-guidance UserPromptSubmit, omnichannel-platform #314.
- [0037 a test of a guard aims at the real data it protects](sim/0037-a-guard-test-aims-at-the-real-data.md): marshell's dev-marker live check pointed a dev build at the real ~/.marshell; live-check rule, 2026-12-06.
- [0038 parallel builders' language servers exhaust memory](sim/0038-parallel-builders-language-servers-exhaust-memory.md): marshell caps builders at two, never Rust beside TypeScript; a new ticket changes one language, 2026-12-06.
- [0039 a live check loads a worktree its builder is still editing](sim/0039-a-live-check-loads-a-worktree-still-being-edited.md): live checks load a frozen copy of the reported commit, 2026-12-06.
- [0040 a test fakes an engine event in a shape the engine never sends](sim/0040-a-test-fakes-an-engine-event-in-a-shape-the-engine-never-sends.md): mod-dev's event-faking tests cite d.ts or binary evidence, 2026-12-06.
- [0041 a stray PowerShell module cache lands in a worktree root](sim/0041-a-stray-powershell-cache-lands-in-a-worktree.md): cause under investigation by platform-scout, 2026-12-07.
- [0042 a ticket outgrows one builder's context and turn budget](sim/0042-a-ticket-outgrows-one-builder.md): marshell's lead splits a ticket over about 40 files by sequence, 2026-12-08.
- [0043 agents cut work short](sim/0043-agents-cut-work-short.md): marshell's review grades unnamed behaviour drops; chief-of-staff asks every brief for the cleanest solution, 2026-12-08.

## Shared

- [SIM design history](shared/sim-design-history.md): the paper (arXiv 2611.18856) against our implementation, and the user's 2026-12-01 decisions: one flat `sim/`, read all, accepted attempts only, observed at the predicted event.
- [Syncing the setup through OneDrive](shared/onedrive-sync.md): what syncs between the PCs through OneDrive\Claude (this setup's shared auto-memory, keybindings) and what stays on git, with the 2026-12-01 facts and decisions.
- [Agent workflow rollout](shared/agent-workflow-rollout.md): the order projects get the new setup, and why (2026-11-29).
- [Claude Code engine facts](shared/claude-code-engine-facts.md): engine behaviour proven by probes, with version and date (subagents, skills, project config, mod surfaces, the auto-compact window).
- [agy image generation on Google AI Plus](shared/agy-image-generation.md): whether the Antigravity CLI can make images for the designer, with research and a one-image probe that failed with HTTP 500 on 2026-12-04.
- [Desktop health baseline](shared/desktop-health-2026-10.md): the desktop PC's 2026-10-09 health pass, its open items and what was changed.

## marshell

- [2026-12-01 setup-review round 1](marshell/2026-12-01-setup-review-round-1.md): 43 confirmed findings on df841296 (11 important problems: MCP servers in the lead, the gate failing open, guard reach, the test runner, new-PC state), the facts gathered, the user's 18 grilling decisions and the SIM attempts; claude-setup#136. Then the build: spec #266 with tickets #267 to #273, the owner's rulings during it (S6 split by runner, and S10 asks on unreadable git), the live proof, five pre-merge rounds, and PR #274 merged as d39a398b; the leftovers are on #265 and #275. After it: the cleanup, and the user's order (#265's heredoc hole first, then #276 with a fixture helper). Then #276 (PR #279, 558475f3) and #277, the fix-round cap (PR #281, f81229f3, three pre-merge rounds; leftovers #283, CI flake #282).
- [2026-12-04 slice 6aa-2: unread terminals](marshell/2026-12-04-slice-6aa-2-unread.md): the road map's first slice (#237, spec #284, tickets #285 to #289, PR #290): the code map, the grilling, the implement-spec run, the owner's rulings on Copilot and the live check, the live-check fixes, the waived real-input checks, the end review, pre-merge rounds 1 to 3, the owner's glossary, the leftovers on #291 and the handoff to a fresh session.
- [2026-12-06 four fix PRs shipped, agent colours](marshell/2026-12-06-four-prs-shipped.md): #327 (Doctor), #328 (critter), #329 (Peek), #330 (UI batch) and #335 (agent colours) merged; leftovers in #336 and #337; lessons on non-converging review rounds and leftover worktree folders.
- [2026-12-06 grilling: supported and recognised harnesses](marshell/2026-12-06-harness-grilling.md): the owner's decisions for #350 (Claude Code, Codex CLI, Antigravity supported; Copilot CLI, Qwen Code and seven others recognised; "harness" replaces "agent CLI"; ADRs 0003 and 0004 drafted), the scouts' facts, #351 (DeepSeek `dsh`), #352 (recognised info) and the 6aa-2b notes on #238.
- [2026-12-07 harnesses: the implement-spec run of #353](marshell/2026-12-07-harnesses-implement-spec.md): #376 (launched harness's exit via a private end mark, three review rounds), #357, #381, #359 and #360 (Copilot CLI and Qwen Code adapters deleted) merged; PR #380 shipped; the owner's rulings (dsh dropped and the official-install rule, ADR 0005; drop cmd as #384; the SCOPE.md test-script exception; left-click into #370); lessons on crate-only test runs and big deletions; issues #381 to #385. Shipped as PR #367 (merge `9cb10a36`): the live check, the end-review fixes, three pre-merge rounds, and follow-ups #386 to #389.
- [2026-12-08 retro fixes, glossary terms, dogfood rulings](marshell/2026-12-08-glossary-and-dogfood-rulings.md): PR #390 and PR #398 (ADR 0006: Marshell is a terminal, its items are tabs) merged; the owner's rulings on #392, #395, #396 and #397; issues #391 to #397; unmerged research branches at the power cut. Then: #391 diagnosed, the #391/#393 grilling, spec #400 with tickets #402 to #416, PR #417 merged.
- [2026-12-08 current directory: implement-spec of #400, session 1](marshell/2026-12-08-current-directory-implement-spec.md): #402, #403, #404, #405 and #407 merged on `current-directory-400` (draft PR #419); the owner's rulings (WSL distros in every side-pane feature, a distro's own hostname, bidi characters, own agents' names as #420, #406 naming from what runs); #406's typed-line holes and the stop-and-ask; handoff on #400.
- [2026-12-05 moving in, and three fix branches](marshell/2026-12-05-moving-in-and-fixes.md): Marshell installed and onboarded on the owner's PC; #221 (dev identifier and home), #305 (`pnpm build:installer`) and #306 (Claude Code's critter mark) in flight, with the handoff state.
- [2026-12-04 CLI support direction](marshell/2026-12-04-cli-support-direction.md): the owner intends to drop Copilot CLI and keep four CLIs (Claude Code, Codex CLI, Antigravity, DeepSeek); not yet a slice; open questions.
- [2026-11-30 agent workflow rollout](marshell/2026-11-30-agent-workflow-rollout.md): step 2 of the rollout. The starting state at f3d163f2, the user's ruling that marshell keeps its setup committed, Matt's per-repo setup (0ed4eb0c) and the grilling's decisions: road map as GitHub issues, product-area builders, superpowers removed, a live-checker agent, the switch before phase 8.
- [2026-10 phases 1 to 5](marshell/2026-10-phases-1-to-5.md): the rename (2026-10-09), CI and branch protection, the 2026-10-16 roadmap decisions, slices 2a to 5d with their PRs and open leftovers.
- [2026-11 slices 6m to 7d](marshell/2026-11-slices-6m-to-7d.md): the Doctor (7a to 7d), Copilot CLI (6n1 to 6n3), the launcher and menu (6o, 6p), the History copy guard (6s); unjudged rulings and open leftovers.
- [2026-11 side pane 6q to 6x](marshell/2026-11-side-pane-6q-to-6x.md): the tabbed pane, resize and window polish, the Browser, Files and Changes panels (6r), 6t, 6u, and the pane without a session (6v to 6x).
- [2026-11 release and installer 9a to 9d](marshell/2026-11-release-and-installer-9a-to-9d.md): the unsigned alpha and winget (PR 482096, WINGET_HOLD), the uninstaller and installer waits, and maintenance slice 6y.
- [2026-11 slices 8a, 6z and 6aa-1](marshell/2026-11-slices-8a-6z-6aa.md): the instruction library (eight review rounds, #219), the accent picker's removal, Projects + Terminals decisions and 6aa-1.
- [2026-11-28 road map, herdr research and phase 10](marshell/2026-11-28-road-map-research-and-phase-10.md): the user's road to the switch (superseded 2026-11-30), the research studies and pick 1, the phase 10 accounts redesign.
- [2026-11-28 Claude Code setup rebuild (PR #232)](marshell/2026-11-28-claude-code-setup-pr-232.md): what was built, the user's token-cost stance, open items, and the per-session Workflow-tool rule.
- [Live-check, worktree and build lessons](marshell/live-check-and-worktree-lessons.md): findings about real CLI homes, WSL checks, cargo and worktrees, the worktree guard, and review tooling, each dated.

## omnichannel-platform

- [2026-12-01 agent workflow rollout](omnichannel-platform/2026-12-01-agent-workflow-rollout.md): step 3 of the rollout. The starting state at 85977d78, the surveys, Matt's plugin (PR #239) and per-repo setup (95edb1d8, PR #240), the five grilling rounds of 2026-12-01 (clients + server builders, superpowers out, tracking docs frozen, road map, glossary), the findings (hook tests, the short-path migration gap, no Android SDK) and GLOSSARY.md (ac85e675). Then #240's three review rounds and merge (63c75f94, 2026-12-03), the expired Kotlin pin (#275, 5772729d) and its warning (#278, 8b6388a6), and the next-session list of 2026-12-04.
- [2026-12-04 setup-review round 1](omnichannel-platform/2026-12-04-setup-review-round-1.md): round 1 at 8b6388a6 (48 confirmed, 9 important), the user's decisions on WhatsApp tools, shell writes, the reading list, base checks, delete and gh guards, and what the fix spec takes in.

## claude-setup

- [2026-11-29 agent workflow overhaul](claude-setup/2026-11-29-agent-workflow-overhaul.md): the clean slate, then the grilling decisions behind spec #75 and its four tickets.
- [2026-11-30 setup-review round 1](claude-setup/2026-11-30-setup-review-round-1.md): 41 confirmed findings, the 5 important problems as #82 to #86, the plugin-install decision, merged as PR #87 and installed; then the 33 nits and #81 triaged with the user and merged as PR #96.
- [2026-11-30 setup-review round 2](claude-setup/2026-11-30-setup-review-round-2.md): 24 confirmed findings (the gate misses Monitor, builders miss ticket comments), the user's decisions, the wiki ruleset, tickets #99 to #107 with #98 folded in; built, three review rounds on PR #108 (round 3 deferred to #109 by the user), merged as 1a1111d, installed, the gate live-checked on Monitor.
- [2026-11-30 setup-review round 3](claude-setup/2026-11-30-setup-review-round-3.md): the args misread as the target (no round, spec or integrity check), 24 confirmed findings (the parser, builders building anyone's comments, `-Project` on `@skills-dir`), SIM predictions checked, tickets #110 to #117 with #109 folded in; PR #118's four review rounds (git_guard back to strict, sim 0007 attempt 8), merged as 16a95f3 and installed, no round 4 by the user's decision, #119 for the rest.
- [2026-11-30 plans and the roster](claude-setup/2026-11-30-plans-and-the-roster.md): whether plans fit the roster; #120 (PR #121, 64d5464), #122 (PR #123, 557b7f6), the user's live-check decisions in #124, and the lesson that fix-round clauses draw new findings.
- [2026-12-04 issues #165 to #168](claude-setup/2026-12-04-issues-165-to-168.md): the owner's decisions (round count from PR comments, the #168 split, modelSettings key matching), PRs #169 to #171 merged, PR #172 finished in a second session (5 rounds, merged as c89fb28, round 5 leftovers in #176) and install.ps1 run from main.
- [2026-12-04 follow-ups #173 to #176](claude-setup/2026-12-04-follow-ups-173-to-176.md): PRs #181, #183, #184 and #185 merged (4 to 5 rounds each), the owner's round-cap decisions, leftovers in #186 to #189, install.ps1 run from main at 8a61fb5.
- [2026-12-04 designer implement-spec run](claude-setup/2026-12-04-designer-implement-spec.md): spec #182's run, the handoff state: integration branch `spec-182-designer`, draft PR #204, #190, #197 and #198 merged, #203 (the global rules' Scope line), the frontier and next steps.
- [2026-12-04 #202 settings room](claude-setup/2026-12-04-issue-202-settings-room.md): keeping another app's `statusLine` and hooks (Marshell's onboarding): the user's decisions, tickets #209 and #210, integration branch `issue-202-settings-room`.
- [2026-12-04 designer agent](claude-setup/2026-12-04-designer-agent.md): the user's decisions for the `claude --agent designer` build (source in claude-setup, a designer-only plugin launcher, no Figma, Recraft free, flat Apple icons for now), what the probes proved on 2.1.336: `skills` and `effort` ignored in `--agent` mode, the `--settings` plugin route, Photoshop 2026 COM working and 2027 crashing, the local tools installed; then spec #182 and tickets #190 to #201.
- [2026-12-05 follow-ups #221 to #224](claude-setup/2026-12-05-followups-221-to-224.md): the owner's answers to the designer run's last offers (designer-photoshop's exit 3, SIM 0008's counts-line rule with a retro, capture.ps1's `--agent`, a standing trusted scratch folder), integration branch `followups-2026-12-05`.
- [2026-12-06 light mode, and the status bar as a mod](claude-setup/2026-12-06-light-mode-and-mod-status-bar.md): the audits (statusbar.py 44 ms + 33 ms bash; session-cards' unbounded prompt store past the 4 MiB cap), the engine facts (a mod's `StatusLine` hook replaces the statusLine; plugin themes), and the user's 8 decisions: port the bar into session-cards, retire statusbar.py, theme-key colours, the clear/clear-light pair, cards fixes first.
- [2026-12-07 grilling back in Matt's chat format](claude-setup/2026-12-07-grilling-in-chat.md): the user's decision (all grilling in chat, the designer too), PR #241 (with #239) in three review rounds, follow-up #243, the stray PowerShell module cache, the queued Fable-flashing fix.
- [Demo window captures](claude-setup/demo-window-captures.md): how a real Claude Code window gets screenshotted, from hand captures (2026-10) to the live-check skill and stop-demo.ps1.
- [session-cards mod](claude-setup/session-cards-mod.md): how the mod is loaded and live-checked, and the changes the engine's surfaces forced (2026-10).
