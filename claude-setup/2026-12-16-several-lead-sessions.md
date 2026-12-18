# Several lead sessions at once (grilling, 2026-12-16)

The owner asked (2026-12-16) for two lead sessions to run a spec each, "in touch with each other and not interfering". Facts: `shared/claude-code-engine-facts.md` "Two sessions on one PC" (2.1.348); the repo map of 14 one-lead assumptions came from an Explore agent's report the same day (not filed; its points are in the decisions below).

## Decisions, round 1 (the owner: "yes to all")
- Q200: global (the lead launcher and chief-of-staff serve every project with a lead agent); claude-setup's own parts (merger, live check) adopt it first.
- Q201: every lead session starts in the main checkout, which stays on main and clean; each spec's integration branch lives in its own integration worktree, where its merger works; the launcher keeps its worktree refusal (C17); agents run main's setup.
- Q202: any number of lead sessions.
- Q203: lead settings set `crossSessionInbound: "accept"`; `lead <name>` passes `--name lead-<name>`.
- Q204: a lead messages every other running lead at fixed moments: spec start (spec, integration worktree, areas), before a merge to main and before install.ps1, before a live check that edits Terminal settings, before an advisor switch, at spec end.
- Q205: a new spec touching a builder area another running spec touches goes to the owner before it starts.
- Q206: a live-check scratch subfolder per lead session, `C:\dev\livecheck-scratch\<lead name>`; empty_scratch.py empties only that, literal paths only.
- Q207: the advisor goes off only when no other lead runs large work.
- Q208: wiki: stage by name (SIM 0011's #214 folded in); a SIM number is claimed by pushing the record at once, a rejected push takes the next; each lead files only its own scouts' notes.
- Q209: only the merging lead runs install.ps1, from the main checkout after a pull, telling the others first.
- Q210: never detach the shared main checkout for a review; a temporary worktree.
- Q211: glossary terms Lead session and Integration worktree (written on branch `multi-lead`).

## Decisions, round 2 (the owner: "yes to all")
- Q212: a bare `lead` names its session `lead-<4 random hex>`, `lead 353` names it `lead-353`; a lead messages every session whose name starts `lead-`.
- Q213: the lead creates the integration worktree at implement-spec's step 3, `.claude/worktrees/spec-<n>` on branch `spec-<n>`, and removes it with its branch once the PR merges or closes; running specs keep their names.
- Q214: a lead never commits in the main checkout; its git writes there are `git pull` on main and `git worktree add`/`remove`.
- Q215: another lead may answer an announced merge or install with "hold" while mid-merge or mid-install; the announcer waits for its "done", at most 10 minutes, then goes ahead and tells the owner; no reply within a minute: go ahead.
- Q216: a lead's messages are information to the other; only "hold"/"done" pause; a decision is relayed to the owner by the lead that receives it.
- Q217: one wiki history page per spec; each lead writes its own spec's page and shared pages, by name.
- Q218: one spec per lead session at a time (grilling and filing alongside are fine; implement-spec waits).
- Q219: ADR 0005, written on branch `multi-lead`.
- Q220: the spec's end-to-end check is two real lead sessions with a dummy spec each; parts tested at their seams (launcher, empty_scratch, roster) first.

## Case pass and round 3 (the owner: "yes to all")
A read-only case pass (2026-12-16) found 27 open cases; the answers:
- Q221 (revises Q215 and ADR 0005): a merge to main, an install.ps1 run and a Terminal settings edit each run under a machine-wide OS lock held by the running process (as tests/run.py's); install.ps1 takes it itself; messages are notices only, nobody waits on a reply.
- Q222 (revises Q212): names `<project>-lead-<name>`; spec notices to same-project leads, install notices to every lead on the PC.
- Q223: `lead @353` names the session (the `@` argument dropped before claude); else 4 random hex; a typed `--name`/`-n` refused (as C29).
- Q224: lead rules bind lead sessions; a project with no lead agent keeps one main session; every session in a lead project keeps the main checkout clean; every wiki writer follows the wiki rules.
- Q225: a demo keeps capture.ps1's own session name, never a lead name.
- Q226: live-checker briefs name their lead; scratch `C:\dev\livecheck-scratch\<lead name>\<project>`, outside.txt in the lead's folder; empty_scratch accepts only `C:/dev/livecheck-scratch/<[a-z0-9-]+>`.
- Q227: a lead files the notes its own scouts' reports name; notes unfiled after a day go to whoever runs the next retro or lint.
- Q228: a lead asks every other `<project>-lead-*` at its first wiki read for spec, areas and large work.
- Q229: the advisor is switched only with no other large work running or after asking every other lead; advisor.py only from the main checkout.
- Q230: each lead works in its own wiki worktree `C:\dev\agent-wiki-<lead name>`; after every pull --rebase a duplicated new SIM number is renumbered before the push.
- Q231: a main-checkout git write failing on index.lock retries after 2 s, up to 3 times.
- Q232: "merged, install pending" on the spec's wiki page, so a relaunched lead finishes.
- Q233: relaunch: `lead @<n>`, `implement-spec #<n>` again, resume by the Flow's rules; vanished names are forgotten.
- Q234: a dead lead's worktree and scratch go at relaunch or spec end; a leftover livecheck- Terminal profile is removed by the reporting lead after asking the other leads and the owner.
- Q235: a dropped spec without a PR: worktree and branch removed at once, announced as a spec end.
- Q236: a check failing after install: `spec-<n>-fix` under the same lead.
- Q237: a duplicate name is reported to the owner at the second lead's first ListAgents.
- Q238: the merger's brief names its integration worktree; it runs git there (`git -C`); one merger per spec at a time.
- Q239: setup-review reports a fast-forward of main during its run as information.
- Q240 (revises Q203): no `crossSessionInbound` setting; two bypass leads deliver by the engine's rule (read); the end-to-end check proves it, and only on failure does the launcher write a temporary settings copy with the key (two `--settings` flags do not merge, proven).
ADR 0005 revised on `multi-lead` for Q221.

## Spec (2026-12-16)
The owner said yes to Q241 (seams: the launcher tests, a new lock command line tested like the suite lock, empty_scratch's tests, test_advisor, test_workflows, roster and global-rules tests) and Q242 (the end-to-end check run with the owner at the PC: two bypass leads in Terminal tabs, the live checker watching). Spec filed as Doofess/claude-setup#361 (ready-for-agent). Manifest-only PR #362 (lead-machine-lock, lead-session-notices being built; #361 on twelve entries) in its review round.

## Tickets (2026-12-17)
The owner ran to-tickets and took every recommendation ("recommended on all"): ten tickets, sub-issues of #361 with native blocked-by edges, ready-for-agent: #372 lock command (skill-writer), #373 launcher naming (installer-dev), #374 installer takes the lock (installer-dev; by #372), #375 per-lead live-check scratch and capture under the lock (by #372), #376 merger and Flow in the integration worktree (by #372), #377 lead-sessions.md notices and recovery (by #373), #378 per-lead wiki worktree, folds #214 (by #377), #379 advisor switch (by #377), #380 setup-review fast-forward as information, #381 end-to-end check with the owner and the slice's end (by all). Budgets (as of `Doofess/claude-setup@cbda2e7`: global/CLAUDE.md 4,093/4,096, SKILL.md 7,120/7,168): the global rules make room by tightening their own section; SKILL.md's wiki-commit bullet moves into lead-sessions.md for the pointer. Integration: `spec-361` in `.claude/worktrees/spec-361` from multi-lead's 121a908, multi-lead removed, at implement-spec. #370's install.ps1 edit overlaps #374, no hold. #372, #373 and #380 run in parallel first.

## Implementation (2026-12-17)
The owner started `implement-spec #361`. Integration branch `spec-361` in `.claude/worktrees/spec-361`, cut from multi-lead's 121a908 with `origin/main` (1d7bc53) merged in (dda6969); multi-lead removed (never pushed). Frontier: #372 (skill-writer), #373 (installer-dev), #380 (skill-writer) building in parallel, beside #385 (mod-dev, outside the spec). Advisor on (Opus).
- 2026-12-17: #380 merged (5ee29b4), draft PR #386 opened; #372 merged (eb1318c: `plugins/lead/scripts/machine_lock.py <command> ...`, re-entrant for a command already under it, exit code passed through); #373 merged (fe7a1ee). Q245 (the owner, "yes to all"): a lead session's `<project>` is the lead agent's name (`claude-setup` here). #374, #375, #376, #377 building.
- 2026-12-17: #376 merged (18e448f), #374 and #377 (58fe1a5, 1656 OK), #375 (6f022ca, 1662 OK). #378 and #379 building on 58fe1a5.
- 2026-12-17: #379 merged (06a1d45), #378 merged (d173d98, 1670 OK); all eight build tickets in. Q247 (the owner, "yes to all"): (1) review, merge and install from `main` first, then the end-to-end check #381 with the owner, then the slice's end as a manifest-only PR; PR #386 closes #372, #373, #378, #379, #380, #214 and refs #361, #374–#377, #381, which close once the check passes; (2) #378's four wiki details accepted (a lead's own wiki branch pushing `HEAD:main`, the clone pulled after each push, a lead moving its own scouts' notes, a dead lead's wiki worktree removed only when clean); (3) the check's dummy specs are local-only `spec-e2e-a`/`spec-e2e-b` with a one-line ticket each, the merge queuing shown by a stand-in under the lock, all deleted after; (4) burst capture filed as #388, after #386. Review round on PR #386 at d173d98 started.

## Session handover (2026-12-17, the owner refreshing the session)
State at handover, `Doofess/claude-setup@e25e7d4` on main (better-tui 1.1.3 merged, installed, release check passed; #388 burst capture filed, starts after #386 merges).

PR #386 (spec-361, tip d173d98, draft; body closes #372, #373, #378, #379, #380, #214, refs #361, #374–#377, #381) had its one review round at d173d98: built-in high (4 important) and Matt's both axes. Every finding is checked; the verdicts are drafted in `%TEMP%\pre-merge-doofess.claude-setup-386.txt` (read it first). **Not yet recorded**: one line is OPEN to the owner, the glossary (recommended: add "Machine-wide lock", the one lock on this PC a merge to main, an install and a live-check capture each run under; and "Lead name", the name `lead @<name>` gives a lead session, `<project>-lead-<name>`, lowercase letters, digits and hyphens, also naming its scratch folder and wiki worktree). Once answered: set that line, `gate.py record <PR url> --head d173d982e3a1575151832685706c3cc94ffa8d27 --summary <file> --pending`.

Review fixes, each on its ticket's builder branch (worktree `.claude/worktrees/agent-<id>`, branch `worktree-agent-<id>`):
- #372 lock, `ad3f41ad0c7e3194d`: done, head 3f09650 (Job object; waiter gives up when its starter dies; HOLDER_BYTES), 1673 OK.
- #377 Recovery, `a0dc291a3155403b8`: done, head d85bf31, 1671 OK.
- #373 launcher names (`lead_u`/`lead_qu`), `aad8636f8da3ce641`: was running its suite.
- #374 install re-entry check + `installer-check` spec pointer, `a0cbb3ea3ea70171f`: was running its suite.
- #375 live-checker bullets, capture refusal reason, empty_scratch ROOT text, `empty_scratch.py --remove`, `skill-live-check-tool-demos` manifest, `a7a4f7c60041b7afd`: done, head 3177547, 1674 OK (`empty_scratch.py --remove C:/dev/livecheck-scratch/<lead name>`, `--remove` first).
- #376 CLAUDE.md:60 branch deletions, `a656796de6320a993`: done, head 809d2c5, 1670 OK.
- #379 advisor refuses only where the project has a lead agent, `a1bea198c902c3d7d`: done, head d35f95d, 1672 OK.
The new session cannot resume these agents: per the Flow, check `git worktree list` and each branch's `git log d173d98..` and `git status`; a finished commit goes to the merger; an unfinished one goes to a fresh builder of that area whose brief names its branch and the verdict line. Then one merger takes all seven into `spec-361` (worktree `.claude/worktrees/spec-361`) and pushes; write the fixes file, `gate.py record --head <new> --fixes-of d173d98...`, `gh pr ready`, merge with `--match-head-commit`, install from main, then the end-to-end check #381 with the owner (Q247: local-only `spec-e2e-a`/`spec-e2e-b`, a one-line ticket each, the merge queuing shown by a stand-in under the lock), then the slice's end as a manifest-only PR, close #361, #374–#377, #381, advisor off, #388.
Keep every builder worktree of #386 (also #378's `a1a51605c88403d0a`, #380's already removed) until #386 merges.

## Review fixes, new session (2026-12-17)
- The new lead found #372, #376, #377 and #379 committed; a merger took them into `spec-361` (7debdd1: 1676 OK, mod 327 pass, validate clean, not pushed).
- #373, #374 and #375 had uncommitted edits in their old worktrees. Fresh builders briefed to work there hit Claude Code's worktree isolation check, which refuses a subagent's git calls in another worktree. #375's earlier builder had committed (3177547); its fresh builder merged it (`worktree-agent-ae91d85eed1fcb35b`, 641d210, 1680 OK, plus a "could not emptie" message fix). #374's diff was saved as a patch and carried by a fresh builder onto its own branch (the answer on #374, 2026-12-17); #373's builder got the same route.
- Friction for a SIM offer: a replacement builder's brief cannot point it at another worktree; carry a stopped builder's uncommitted diff as a patch.
- 2026-12-17: the owner said yes to both glossary terms; the lead wrote "Lead name" and "Machine-wide lock" on `spec-361` (676ba5b), closed the verdict line and ran `gate.py record ... --head d173d98 --pending`. #373 (`worktree-agent-a9182831abe46f3ef`, 46f6b09) and #374 (`worktree-agent-a645515c0a30361e7`, f11fddd) done. A merger took #375, #373 and #374: `spec-361` at b356135, clean, 1682 OK, not pushed.
- 2026-12-17: the owner paused the work. To resume: the mod suite and the validate loop on b356135, push `spec-361`, write the fixes file, `gate.py record --head <tip> --fixes-of d173d982e3a1575151832685706c3cc94ffa8d27`, `gh pr ready`, merge, install from main, then #381 with the owner. Every builder worktree stays until #386 merges.
- 2026-12-17: resumed on the owner's word. Mod suite 334/334 and validate passed on b356135; the merger pushed `spec-361`. Fixes recorded (`gate.py record --head b356135 --fixes-of d173d98`), PR #386 ready and merged: `Doofess/claude-setup@7b2ff10`. No other lead session online; `install.ps1` from main: all checks passed. Nine builder worktrees and branches removed; #374's `agent-a0cbb3ea3ea70171f` and #373's `agent-aad8636f8da3ce641` kept, as each holds tracked edits (both diffs reverse-apply on main, so they are in it), until the owner says. Next: #381 with the owner after a restart, then the slice's end.
- 2026-12-17, beside the spec: the owner asked for better-tui 1.1.4 (#389: `Time :` for the words-mode session time, the agent row's dot in the text colour; the Nerd Font clock and bolt unchanged by the owner's answers). Built by mod-dev, live-checked dark and light, reviewed (PR #392: built-in no findings, six Standards and Spec fixes), merged as `Doofess/claude-setup@5750ee9` and installed (1.1.4 on this PC). SIM 0063's fix merged as #391 (89e8b4d). The owner's Marshell font question: Marshell sets no variable better-tui reads; a ticket draft for Marshell's lead (BETTER_TUI_NERD_FONT from its resolved font, beside COLORFGBG) went to the owner. Next: the owner restarts Claude Code and runs #381 from a new `lead` in a Windows Terminal tab.
- 2026-12-17, lead `claude-setup-lead-b53a`: the older lead (pre-naming, "Spec-361 merge progress") reported itself idle with nothing left and offered its scratch folder `C:\dev\livecheck-scratch\claude-setup-lead-main` for removal; no builder worktrees remain (`git worktree list`: main only, at `Doofess/claude-setup@5750ee9`). The #381 plan was put to the owner, who had to leave before answering:
  - a background live-checker records from files and git only (no screenshots, no focus), started before the tabs open: a ~10 s poll of the main checkout's `status --porcelain -b` and `git worktree list`; the two leads' transcripts for `cross-session-message` both ways and the lock's wait line;
  - the owner closes the old lead, opens `lead @e2e-a` and `lead @e2e-b` in two Terminal tabs and pastes a prompt each: local-only `spec-e2e-a`/`-b` integration worktree and a start notice, a docs-writer one-line change merged by its merger there (never pushed), one live-checker per lead making its scratch folder, no push, PR, GitHub write or wiki commit; e2e-a gives a before-merge notice and holds the lock with a 120 s stand-in while e2e-b gives an install notice and installs;
  - then the lead cleans up and opens the slice's end as a manifest-only PR: `lead-machine-lock` and `lead-session-notices` shipped, the 18 `spec = "#361"` lines dropped (`decided` keeps #361); if delivery fails, `lead-session-notices` stays and the `crossSessionInbound` installer ticket is filed.
  - Open to the owner: (1) e2e-b's install real (recommended; proves #374) or a stand-in as Q247 said; (2) remove `claude-setup-lead-main` (recommended) and the unexplained `C:\dev\livecheck-scratch\lc` (recommended: leave); (3) when the owner is at the PC.
- 2026-12-18, lead `claude-setup-lead-f202`: b53a had ended; its wiki worktree (clean) removed. The owner said yes to all four open points: e2e-b's install is real (proves #374); `claude-setup-lead-main` scratch removed (`empty_scratch.py --remove`), `lc` left; this lead observes (its live-checker polls the main checkout with `GIT_OPTIONAL_LOCKS=0` and reads both leads' transcripts) and does the slice's end; the owner is at the PC. The two leads' prompts: local-only `spec-e2e-a`/`-b`, docs-writer + merger (no suites, no push) + live-checker each, no wiki worktree, e2e-a's 120 s stand-in under the lock, e2e-b's install on its notice.
- 2026-12-18: #381's end-to-end check passed on Claude Code 2.1.352, all five points (the live checker's record, posted on #381): notices both ways between two bypass leads with no `crossSessionInbound` setting, so no installer ticket; each merger in its own integration worktree (e65fd58, 8605970); each lead's own scratch folder; the main checkout on `main` and clean in all 661 polls; e2e-b's install waited on e2e-a's 120 s stand-in under the lock, then passed (exit 0). Aside: e2e-b once called TaskStop with no task id (an error, no harm; its retry stopped its own 10-minute fallback timer). The e2e worktrees, branches and scratch folders removed. Slice's end: manifest-only PR #394 (both entries shipped, 18 pointers dropped), in its review round. Beside it the owner asked for darker greys on light backgrounds: #393, mod-dev building on integration branch `light-greys`, better-tui 1.1.5.
