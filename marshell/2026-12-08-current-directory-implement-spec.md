# 2026-12-08 current directory: the implement-spec run of #400, session 1

Continues [2026-12-08 retro fixes, glossary terms, dogfood rulings](2026-12-08-glossary-and-dogfood-rulings.md). Source: the lead session of 2026-12-08 that started `/mattpocock-skills:implement-spec for #400` in the worktree `.claude/worktrees/current-directory-400`, and its handoff comment on Doofess/marshell#400 (2026-12-08).

## What landed (as of `Doofess/marshell@db054736`, integration branch `current-directory-400`, draft PR #419)
- The research branches and `diag-391`'s ignored repro, merged first (`99636454`).
- #402 docs (glossary words, ADRs 0007 and 0008, PLAN.md and SCOPE.md amendments): one round, no review (Markdown only).
- #404 WSL file guard: two review rounds. Round 1's Important: the distro name was compared with Unicode lowercasing, so the Kelvin sign matched `k` (fixed with an ASCII-only comparison). Merged `c7e5a0c7`.
- #403 shell reports (OSC 7 for PowerShell, strict decoding): three review rounds. Important finds: Marshell's PowerShell prompt wrapped itself after `Enter-PSSession` (call-depth overflow, and the shell looked "at its prompt" to the coming input guard); zsh and fish untested (they aren't installed on this PC); a 290 KB directory got through until a 32,767-unit cap. Merged `42f80d98`.
- #405 current directory: two rounds. Important: a failed Resume or Restart lost the saved current directory. Merged `8a048ec2`.
- #407 Files and Changes on one current directory: three rounds. Important: Git Bash's `/c/…` was never followed; an unopenable directory silently became the launch folder. The lead ruled from the spec: the core never passes off another place; it returns an unopenable answer with the reported path and one sentence; the launch fallback stays (story 21) only when the current directory is gone, and says so. Merged `db054736`.

## The owner's rulings during the run (2026-12-08)
- WSL distros work like Windows directories in every side-pane feature (Changes runs git, files open and save) through #404's exact match. Recorded on #407.
- A WSL distro's own hostname counts as this PC; a report holding bidi override or isolate characters is dropped (both carried by #409); a tab running an own agent shows the own agent's name (new ticket #420). Recorded on #400.
- #406: the row's harness is named only from what runs, never from the typed command line. Recorded on #406.

## #406, the dynamic row harness
At handoff it was in its fifth round. Rounds 1 and 2 (first core-builder) fixed stale harness status after `/exit`, outermost-wins and review/fill reading the current harness. Round 3 added naming from the typed command line (OSC 633;E) for npm harnesses running as `node`; rounds 3 and 4 of review each found a new way the typed text lies (`codex …; claude`, `pnpm test && claude`, `#` comments, a program printing a fake line). The lead stopped patching under CLAUDE.md's rule for text-reading code that keeps opening holes and took the design to the owner, who chose naming from the `node` process's own script path. A fresh core-builder took over after the first spent its two fix rounds. Its ruling round landed as `d3b6f37f` on `worktree-agent-a10daf40c95c71a88` (2026-12-08), unreviewed at handoff. It also names a `node` running a harness's npm-package script as that harness, recognised ones included, which the lead accepted as the ruling's mechanism applied equally.

## Lessons
- On 2026-12-08 a text parser of what the person typed kept opening holes; the cure was to read ground truth (the process) instead. CLAUDE.md's stop-and-take-it-to-the-owner rule fired as written.
- Builders' reports named their unnamed behaviour changes (#405, #406, #407), and reviewers graded them; [SIM 0043](../sim/0043-agents-cut-work-short.md)'s attempt 1 held through this session (observation partial; the spec is unfinished). [SIM 0033](../sim/0033-builders-change-files-by-script.md) was not checked against transcripts this session.
- A fresh reviewer for a late round gave a read not anchored on earlier rounds, and found the typed-line Important.

## Open at handoff
The handoff comment on #400 lists the frontier (#408, #409, #420 after #406), the notes for each later brief, the live-check list and the known-limits candidates. Dogfood #421 (Wispr Flow's dictation not inserted) was filed and linked with #354.
