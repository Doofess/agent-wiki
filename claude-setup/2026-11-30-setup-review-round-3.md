# 2026-11-30: setup-review round 3 (claude-setup)

The third of three planned `setup-review` rounds ([rollout](../shared/agent-workflow-rollout.md)), on Doofess/claude-setup@1a1111d. Earlier rounds: [round 1](2026-11-30-setup-review-round-1.md), [round 2](2026-11-30-setup-review-round-2.md).

## The run

- **The lead passed the slash command's text, `for round 3`, as the args.** The script's string parser took it as the project path and dropped the round, as the round-2 page had warned ([sim 0014](../sim/0014-a-workflow-guesses-at-its-args.md)).
  - Every reviewer and verifier was told the target was `for round 3`, that this was a first review, and that there was no spec (#75 unread).
  - The before and after snapshots failed (`git -C "for round 3"`), so integrity came out "not checked".
  - All 8 reviewers still reviewed C:\dev\claude-setup. Four of them (context focus, correctness, safety, drift) re-checked round 2's findings on their own, and found them fixed or partly fixed.
- **The lead's own check afterwards:** a clean tree and HEAD at 1a1111d. Ignored files were not checked. The drift reviewer disclosed running the Python suite, `install.ps1 -Check` and `-Check -Project` on the marshell clone in place.
- 19 agents, none failed, about 30 minutes, about 2.5M subagent tokens.
- 32 findings raised, 24 confirmed (7 important, 17 nit), 8 refuted. Some findings were raised more than once: the args parser by five factors, the manual's pnpm step by two. That leaves 19 distinct issues.
- The report was saved as `%TEMP%\setup-review\setup-review-for-round-3-round-1-20261130-173300.md`. The lead copied it to `setup-review-claude-setup-round-3-20261130-173300.md`, so the next round's reviewers find it. It is not durable: the tickets carry the evidence.

## The important findings

- **The args parser** (`workflows/setup-review.js:138`): free text becomes the project, and a path that isn't absolute is only logged. #110.
- **Builders build from anyone's comments.** Step 1 of the five builders lists "every item and acceptance criterion in its body and comments", with no author filter. The repo is public and builders run in bypass mode ([sim 0013](../sim/0013-outside-text-reads-as-the-owners.md), attempt 2). #111.
- **`-Project` fails on `@skills-dir` plugins.** On the marshell clone (a junction to C:\dev\Airport), `-Check -Project` gave three FAIL rows for its `.claude/skills` plugins, which the engine lists as enabled. marshell is the rollout's next step. #115.

## SIM predictions due at round 3

- [0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md) attempt 2 held: no per-cycle command reaches 120 s. A new gap: four whole suites at once take about 192 s each, past the 180 s cap the engine puts on background subagents (attempt 3).
- [0009](../sim/0009-guard-reach-has-gaps.md) attempt 2 held: no tool runs a shell command outside the gate's matcher. New reach gaps: the merger's edits are never linted, and probes and demos start sessions without the agent's guards (attempt 3).
- [0013](../sim/0013-outside-text-reads-as-the-owners.md) attempt 1 partly held: authors are kept and the rule exists, but the builders' more specific step 1 overrides it (attempt 2).
- [0005](../sim/0005-text-guards-get-bypassed.md) attempt 5: no locator-subshell spellings were reported, but #109 hadn't recorded the ruling yet. The round found a plain workaround, `npx kill-port` past demo_guard (attempt 6).

## Decisions (the user, 2026-11-30)

- "Yes on all three":
  - Count this run as round 3 and fix the findings first.
  - File all 19 as tickets by area, as in rounds 1 and 2. The double whole-suite run in the builders' loop and pre-merge-review's whole-PR re-review are deliberate designs, so their tickets fix only the wording.
  - Open a SIM record for the parser, and add attempt 2 to sim 0013.
- **The confirming round:** the lead had proposed it as `{project, spec: 75, round: 3}`. Since this run counts as round 3, the lead will run it as round 4 instead, after the merge and install, so it re-checks this round's report.
- The lead folded #109's six deferred items into the batch (#112, #115 item 5), as round 2 did with #98.

## Tickets

Integration branch `setup-review-r3`, cut from main at 1a1111d.

- #110 setup-review workflow: plain-word args, stop on a failed before snapshot, outside comments in the spec read, the arg forms in the docs (skill-writer; sims 0014, 0013).
- #111 builders' ticket loop: build only from the owner's comments, the 180 s cap in place of the 600000 advice, one line of reason for step 6 (skill-writer; sims 0013, 0008).
- #112 git_guard and gate: #109 items 1-4 and 6, and pre-merge-review's re-review cost wording (skill-writer; sims 0005, 0007).
- #113 demo_guard: port killers; probe and demo sessions without the agent's guards (skill-writer; sims 0005, 0009).
- #114 roster: `omitClaudeMd` on merger, live-checker and machine-checker; `Skill` dropped from statusbar-dev and installer-dev; merger.md:38's push text; check_edit on the merger; a real project folder name (Airport) out of advisor-switch and test_clean_slate, plus its hash in the deny-list test (skill-writer; sims 0006, 0009).
- #115 installer: `@skills-dir`, UTF-8 from the claude CLI, install.sh with spaces, ruff `py310`, #109 item 5 (installer-dev).
- #116 session-cards: the background pill's 2.1.332 labels (mod-dev).
- #117 docs: the manual's pnpm step, the README's counts (docs-writer).

Wave 1, started 2026-11-30: #110, #111, #115, #116; then #112, #113, #114, #117 as slots and files free up.

## Built, live-checked and reviewed (2026-11-30)

- **Built.**
  - Eight builder spawns, at most four at once. Each was landed by the merger on `setup-review-r3`, with no conflicts.
  - The Python suite went from 935 tests to 957.
  - The lead added one line itself (`workflows/setup-review.js:303`: the reviewers' `claude -p` probes run in `dontAsk`) and opened PR #118 at head 4974a7d.
- **Builder notes.**
  - #111 kept `timeout 600000`: the engine moves a run to the background at the lower of the timeout and 180 s, so dropping it would let the 120 s default move the run sooner. Step 1 reads the issue's own association through `gh api`, since `gh issue view` has no field for it.
  - #114 read in the 2.1.332 binary that `omitClaudeMd` also drops the auto-memory index (not probed live). CLAUDE.md now says a rule the merger or a verifier needs goes in the brief.
  - #116 filed the 2.1.332 label switch ([engine facts](../shared/claude-code-engine-facts.md)).
- **Live check, on the lead's checkout at 8a7bdb4.**
  - **A demo with no prompt** rendered as before.
  - **A demo with `-Prompt hello` under #113's `dontAsk` default** stopped on the "Claude in Chrome extension detected" startup dialog. The engine-scout found it shows in every mode but bypass while `claudeInChromeDefaultEnabled` is unset; `--no-chrome` suppresses it for one session ([engine facts](../shared/claude-code-engine-facts.md)).
  - **A demo's keystrokes most likely answered that dialog "Yes".** That wrote `claudeInChromeDefaultEnabled: true` into the user's `~/.claude.json`. The user had the lead remove the key; a backup is in the session scratchpad.
  - **A plan-mode demo with `-Prompt hello` acted as the lead in the real checkout.** It listed PRs, had its own question answered "Finish PR #118" by the keystrokes, and began PR #118's status and the pre-merge-review skill. It stayed read-only as far as the screenshot shows, and stopped about 17 s later with the demo.
  - **#116 is unconfirmed.** In 2.1.332, a running background agent keeps the turn open ("Waiting for 1 background agent to finish") and appears in a new agent list under the prompt. The idle state #116 targets never appeared, and the hint row showed the engine's `PR #118 · ↓ to manage`.
  - **One stop-demo call was rightly refused,** because it was chained with the next capture. It worked as a command of its own, and no demo was left running.
- **Decisions (the user, 2026-11-30).**
  - Prompted demos: `--no-chrome` on every demo, `dontAsk` kept for prompted demos, and an appended one-line demo system prompt.
  - Remove the Chrome key.
  - Keep #116, marked unconfirmed; round 4 re-checks it.
- **Review round 1** (`/code-review high`, head 4974a7d): 7 findings (2 important):
  - the builders' new `gh api repos/{owner}/{repo}` is unquoted, so it breaks in PowerShell;
  - a `~` project passes the check but aborts the snapshot;
  - git_guard's help flag exempts gh writes, and its xargs label ignores quotes;
  - the setup-review spec trusts an outsider's issue body;
  - capture.ps1's `dontAsk` label width;
  - check_edit's docstring.

  The lead found all seven hold, and four fix builders were sent out in parallel.
- **Review round 1 fixes** (four fix builders, each landed by the merger on `setup-review-r3`):
  - the five builders' step 1 reads `gh api 'repos/{owner}/{repo}/issues/<n>'`, quoted, which works in both shells. The roster test had also cut each agent file at `## Guards`, hiding the ticket loop; it no longer does;
  - check_edit's docstring names the merger;
  - prompted demos: `--no-chrome` on every demo, `dontAsk` with `--append-system-prompt` (a one-line answer, no tools) on prompted ones. Interactive support for `--append-system-prompt` is unproven until the live check;
  - setup-review refuses a `~` project (the script can't see the home folder) and reads the spec issue's own `author_association`;
  - git_guard: a help flag counts only in a verbless call, and only an unquoted xargs counts. Still refused, by an older rule (`git_guard.py:762`, before #112): prose such as `-m "Use xargs, not gh pr, for the batch"`, which reads `pr,` and `for` as group and verb. Changing that rule is a separate decision, not taken.

- **Live check of the fixed demos** (on the lead's checkout at fab70ee or later, 2.1.332). Both passed.
  - **The plain demo** rendered as before: bypass label, no dialog.
  - **`-Prompt hello`** showed no Chrome dialog and the "don't ask on" label. It answered in one line ("Hello! What would you like to work on in claude-setup today?") and ended with no tool, skill, git or gh call and no question. `--append-system-prompt` therefore works in an interactive session.
  - `claudeInChromeDefaultEnabled` stayed absent from `~/.claude.json`.
  - A side effect, not confirmed: the status bar's second row wrapped differently under the shorter dontAsk label.

## Paused for a PC restart (2026-11-30)

The user restarted the PC mid-flow. To resume:
1. **Integration branch:** `setup-review-r3` at 3c4c370, holding all four fixes and pushed (PR #118's head). Suite 962 OK, 3 skipped; mod 93/93; `validate --strict` passes. A flake was seen once, under load during a live check: `test_install.NewPcTest_pwsh.test_a_settings_file_reads_as_ok` raised a TypeError on a `None` subprocess result, and two reruns passed. The cause is unconfirmed; watch for it.
2. **Live check:** done and passed (above); rerun only if the demo files change again. The two commands are `capture.ps1 -Out <png>` (it should render as before, in bypass) and `capture.ps1 -Out <png> -Prompt hello` (no Chrome dialog, the "don't ask" label, a one-line answer, no tools). Then confirm `claudeInChromeDefaultEnabled` is still absent from `~/.claude.json`.
3. **Pre-merge review round 2** on PR #118's new head: the pre-merge-review skill, from step 1. Round 1's verdicts, for the record file: all 7 fixed, as listed above.
4. Then record, merge, install from main, and run setup-review round 4: `/setup-review round 4 spec 75`, which re-checks `%TEMP%\setup-review\setup-review-claude-setup-round-3-20261130-173300.md`.

## Resumed after the restart (2026-11-30)

- **No round 4.** The user decided to skip the confirming setup-review round 4 the lead had planned ("Skip it, go to Marshell"): after PR #118 merges and installs, claude-setup's rollout step ends, and the next session opens in the marshell folder. The reason given: the user's three-round cap is reached, and marshell's own setup-review covers the global layer again. claude-setup's own roster and guards are not re-checked. #116 stays unconfirmed.
- **Pre-merge review round 2** (`/code-review high`, head 3c4c370): 9 findings (3 important). The lead found all nine hold.
  - git_guard: a verbless `gh pr` passes when xargs runs inside a quoted `bash -c` script, after a quoted separator (`xargs -d ';'`), or as GNU `parallel`. All three come from #112 item 3's contextual reading ([sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md), attempt 6).
  - capture.ps1: an explicit `-Mode` beat the prompted demo's dontAsk default.
  - Nits: a scout's quoted verbless gh phrase now passes, against CLAUDE.md's scout row; a double space in a refusal message; setup-review accepts any spec string; the gate misreads PowerShell's doubled quotes in a GraphQL query (a false refusal); CLAUDE.md's skill-name check lacked dontAsk.
- **Decisions (the user, 2026-11-30):** git_guard refuses a gh call with no verb when the command names a runner anywhere, quoted or not, and passes it otherwise ([sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md), attempt 7). The docs follow that rule for every profile, scouts included.
- **Fixes:** four skill-writer builders in parallel (capture.ps1; setup-review's spec check; the gate's quotes with CLAUDE.md:13; git_guard with its docs), landed by the merger on `setup-review-r3`.
- **Omnichannel-platform's desktop clone,** seen 2026-11-30: 930 commits behind origin/main, with uncommitted edits to `AGENTS.md` and `CLAUDE.md`. Sort it out before that project's session.
- **Pre-merge review round 3** (head ae63151, after the four fixes, pushed by the merger): 8 findings (4 important). The lead found all eight hold.
  - git_guard: six spellings past the runner rule ([sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md), attempt 7 failed).
  - install.ps1: the marketplace check (#115 item 5) compares only pins, never the source's repo or url, and skips a project that pins nothing.
  - Nits: case-insensitive pin compare; an unreadable `round` is only logged; the setup-review probe lists no tools under dontAsk; the five builders' step overstates what the merger skips.
- **Decisions (the user, 2026-11-30), asked after the third round as pre-merge-review requires:**
  - git_guard goes back to main's strict rule for gh calls with no verb ([sim 0007](../sim/0007-text-guards-refuse-ordinary-commands.md), attempt 8).
  - Fix all eight, run one last review, and merge. That review's findings go to a ticket, as PR #108's round 3 went to #109. The exception: anything that lets a write past a guard main refuses goes back to the user.
- **Last review** (round 4, head f91f195): 5 findings, none a write past a guard main refuses. Filed as #119 (`needs-triage`), with three items found along the way:
  - a false FAIL on a local marketplace path's case, from PR #118's own fix;
  - `gh api` fed its method or endpoint by a runner, pre-existing on main and still seen by the pre-merge gate, which needs the user's ruling;
  - three setup-review arg edge cases;
  - the three found along the way: engine-scout.md's dontAsk line, the gate's backtick-escaped pin, and #116's live check.
- **Merged and installed** (2026-11-30). PR #118 was squash-merged as Doofess/claude-setup@16a95f3, closing #109 to #117. The review record covers four rounds: 24 fixed, 5 deferred to #119. `install.ps1` ran from main with every check ok. The suite at the merged head: 977 OK, 3 skipped; the mod's tests 93/93; `validate --strict` passed.
- **SIM predictions that were due at round 4** move to claude-setup's next setup-review, whenever one runs: [0005](../sim/0005-text-guards-get-bypassed.md) attempt 6, [0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md) attempt 3, [0009](../sim/0009-guard-reach-has-gaps.md) attempt 3, [0013](../sim/0013-outside-text-reads-as-the-owners.md) attempt 2, [0014](../sim/0014-a-workflow-guesses-at-its-args.md). Marshell's setup-review covers the global layer's share of them.
