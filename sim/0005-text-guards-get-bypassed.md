---
id: 0005
name: text guards that parse arbitrary shell commands get bypassed round after round
opened: 2026-11-29
---

## Declined offers
- [marshell/2026-12-04-slice-6aa-2-unread.md](../marshell/2026-12-04-slice-6aa-2-unread.md), "Retro": rewrite marshell `scout.md`'s "never route around it" as the step to take, stop that step and report the command and the refusal (offered 2026-12-04).

## Attempt 1 (2026-11-29)
- what: the guards' promise is written in CLAUDE.md's Guards section. They catch honest mistakes and plausible wrong commands, including the obvious workaround after a refusal; they are not a security boundary. GitHub branch protection on main is the hard barrier (PRs only, no force-push, no deletion, admins included).
- why: pre-merge review rounds 1 and 2 on claude-setup#80 each found new ways past `demo_guard.py` and `git_guard.py` (4 important each). A guard that reads command text can always be phrased around.
- predicted: reviews stop reporting crafted bypasses, and main can't be changed outside a PR whatever an agent types.
- accepted: yes, by the user, 2026-11-29 ("Mistakes + GitHub protection").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@8511a48. Branch protection set through the API.
- observed (2026-11-29, round 3): partly. 5 of round 3's 6 important findings were still inside the promise, plausible mistakes such as a `$token` that is empty in a new shell, or stopping the demo's parent Windows Terminal. One (regex alternation) fell outside it. demo_guard still tries to understand arbitrary PowerShell pipelines.
- status: revised

## Attempt 2 (2026-11-29)
- what: structural allowlists instead of parsing.
  - demo_guard: demos are stopped only through `.claude/skills/live-check/stop-demo.ps1 -Token <literal>`, which selects the one demo by its exact token and never touches Windows Terminal. Every other process-stop verb is refused, for every agent that preloads live-check.
  - the repo guard: builders and the merger may run only read verbs on gh. The merger's main-moving cases (rebase onto main, checkout of the previous branch, filter-branch) are refused.
- why: attempt 1's observed result. Parsing arbitrary pipelines leaves an open-ended surface; an allowlist of one safe command doesn't.
- predicted: round 4 finds no in-scope bypass of demo_guard. Any remaining repo-guard findings are narrow spellings, not new classes.
- accepted: yes, by the user, 2026-11-29 ("Structural fix, then round 4").
- provenance: claude-setup, lead, claude-opus-5-5; the fixers on PR #80, round-3 fixes.
- observed (2026-11-29, round 4 on head 827058b): held. No demo_guard bypass was found. Its one finding was usability: the stop script was refused by absolute path. The repo guard got two narrow findings, as predicted: an argument ending in `/gh` hid a gh write, and `symbolic-ref HEAD refs/heads/main` reached local main. Round 4's important findings were otherwise ordinary bugs: stderr warnings misread as wiki changes, and stop-demo throwing when the demo had already exited.
- observed (2026-11-30, setup-review round 1 on Doofess/claude-setup@3d1d8a5): broke once. One in-scope bypass was found: `% Terminate` and `% CloseMainWindow`, PowerShell's member-name form, pass, because the stop-word list matches those two only as `.Terminate(` and `.CloseMainWindow(`, while `kill` is a bare word. One false refusal (`-Encoding` read as an encoded command) is #81 item 5's class. The allowlisted stop command itself held.
- status: revised

## Attempt 3 (2026-11-30)
- what: match `terminate` and `closemainwindow` as bare words, as `kill` already is, with tests for the member-name forms (#85). This widens the word list inside attempt 2's design and adds no parsing.
- why: attempt 2's observed result at setup-review round 1. `% CloseMainWindow` is a plausible next try after a Stop-Process refusal, and it closes the Windows Terminal window that hosts the user's own session.
- predicted: setup-review round 2 finds no member-name or other in-scope way to stop a process past demo_guard. Any demo_guard finding is a false refusal (usability), not a bypass.
- accepted: yes, by the user, 2026-11-30 ("file the 5 problems as issues through gh and send them to builders in parallel").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@3d1d8a5. Builder: skill-writer on #85, integration branch `setup-review-r1`. Merged in Doofess/claude-setup@2011798 (PR #87). The PR's round-2 review added `pskill`, `pskill64` and `gkill` to the word list. Round 3 raised `TerminateProcess` through Add-Type P/Invoke, which was judged a crafted bypass outside the promise and left as is.
- observed: 2026-11-30, setup-review round 2 confirmed no demo_guard bypass (its Safety factor's two confirmed findings were outside the guards). PR #96 review round 4 had found one pre-existing spelling, `--EncodedCommand` and `/enc` (#98 item 10, filed in #100).
- status: current

## Attempt 4 (2026-11-30)
- what: the pre-merge gate also refuses a PR merge made through `gh api`: the REST `.../pulls/<n>/merge` call and a GraphQL `mergePullRequest`, until a review of the head is recorded. Builders and the merger already lose every `gh api graphql` call through #81 item 1. One ticket for skill-writer on integration branch `setup-review-r1-nits`.
- why: setup-review round 1 (2026-11-30) found that the gate catches only the `gh pr` spelling. The guards' promise names `gh api` instead of `gh pr` as the obvious workaround a guard must catch, and branch protection allows an unreviewed PR merge.
- predicted: setup-review round 2 finds no plain `gh api` spelling that merges a PR past the gate. Crafted spellings (a query built at run time) stay outside the promise.
- accepted: yes, by the user, 2026-11-30 ("Catch both gh api forms").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798.
- observed: 2026-11-30, setup-review round 2 found no plain `gh api` spelling past the gate. PR #96 review rounds 3 and 5 found two pin-check gaps (a `sha=` taken from another call, a GraphQL id from another mutation: #98 items 2 and 17, filed in #99), and round 2 found the gate misses Monitor ([sim 0009](0009-guard-reach-has-gaps.md), attempt 2).
- status: current

## Attempt 5 (2026-11-30)
- what: a ruling, not a parser change: running git or gh through a locator subshell or a property of one (`$(which git) push`, `$(command -v gh) pr merge`, `& (Get-Command git).Source push`) is a crafted spelling, outside the guards' promise. #109 records it in CLAUDE.md's Guards section and the pre-merge-review skill's "not covered" line, beside four deferred nits.
- why: PR #108's review rounds 2 and 3 (2026-11-30) each found new spellings past git_guard or the gate, in the same parsing the earlier attempts kept widening ([sim 0007](0007-text-guards-refuse-ordinary-commands.md), attempt 4's whack-a-mole). An honest agent that is refused reports it; GitHub's protected main is the hard barrier.
- predicted: later reviews stop reporting locator-subshell spellings as bypasses once CLAUDE.md names them; a plain or obvious-retry spelling found later is still fixed.
- accepted: yes, by the user, 2026-11-30 ("Merge, defer to a ticket").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@1a1111d (PR #108).
- observed: 2026-11-30, setup-review round 3 ([the round's page](../claude-setup/2026-11-30-setup-review-round-3.md)): not yet testable. #109 had not recorded the ruling; it lands with #112. No factor reported a locator-subshell spelling anyway. The round found one plain workaround: `npx kill-port` and `npx fkill-cli` pass demo_guard, the usual retry after a refused Stop-Process (attempt 6).
- status: current


## Attempt 6 (2026-11-30)
- what: demo_guard refuses the port and pattern killers by full name (`kill-port`, `fkill`, `fkill-cli`, `killport`), and keeps hyphenated prose such as kill-switch passing. #113, skill-writer.
- why: setup-review round 3's Safety factor: an obvious workaround, inside the guards' promise.
- predicted: the confirming round finds no common process killer past demo_guard.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 3's findings).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@1a1111d.
- observed: due at the next setup-review of claude-setup. The confirming round 4 did not run (the user's decision, 2026-11-30).
- status: current

## Attempt 7 (2026-12-01, marshell)
- what: marshell's shell guard rule S6 (no dev app outside scratch homes) reads through the cargo-lock wrapper (`node <path>/cargo-lock.mjs pnpm tauri dev`), and route-cargo's refusal for a `tauri dev` command points at `live-check.ps1` instead of the bare wrapper. Payload tests for the wrapped form in Bash, PowerShell and Monitor. Kept inside the guards' promise: the user's 2026-12-01 rulings on #264 stand (crafted forms go to #265; the PowerShell brace rule; no new parsing beyond the wrapper). In the fix spec of marshell's setup-review round 1.
- why: marshell setup-review round 1 (Correctness, Safety; [the round's page](../marshell/2026-12-01-setup-review-round-1.md)). The wrapper is the form `AGENTS.md:40` gives other CLIs and the hint route-cargo prints, so it is the obvious next command after a refusal, and it started the dev app with no S6 check.
- predicted: marshell's setup-review round 2 finds no plain or obvious-retry form that starts the dev app past S6. Any S6 finding is a crafted form (to #265) or a false refusal.
- accepted: yes, by the user, 2026-12-01 ("Patch inside the promise").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@df841296.
- observed: due at marshell's setup-review round 2.
- status: current

## Attempt 8 (2026-12-01, omnichannel-platform)
- what: in omnichannel-platform's JS git guard (`.claude/hooks/git-guard.mjs`, #256) and the shared parser in `lib.mjs`: `(` and `)` become command boundaries, so `(cd <dir> && git ...)` is judged in its real folder; `$(...)` and backticks are written down as crafted spellings outside the promise (attempt 5's ruling, extended); the unwrapping of `bash -c`, `pwsh -c`, `cmd /c`, `eval` and `xargs` stays, as the obvious workaround after a refusal. Fix-pass group A on #251.
- why: omni-reviewer's whole-branch review of #251 (2026-12-01) verified a writer's `(cd <main> && git commit -am x)` committing on main and the merger's `(cd <main> && git merge ...)` merging into local main, while the unparenthesised forms were refused; the spec review flagged the unwrapping as wider parsing than "allowlists, not wider command parsing". Matched here because the root cause is the same: a parsing guard's coverage of shell spellings.
- predicted: omnichannel-platform's setup-review round 1 finds no parenthesised git call past the guard and no new false refusal from the boundary change; a `$(...)` spelling, if reported, is answered by the ruling, not a parser change.
- accepted: the user, 2026-12-01 ("Parentheses only (Recommended)", "Keep the unwrapping (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, spec #251's review fix pass (comment on #251, 2026-12-01), integration branch agent-rollout at ca3bd06a.
- observed: 2026-12-04, held by absence only: round 1 raised no parenthesised git call past the guard and no false refusal from the `(`/`)` boundary change (the round-1 report (OS temp, as [the round's page](../omnichannel-platform/2026-12-04-setup-review-round-1.md) cites it); its one paren finding, L329, is guard-bash's `.env)`, not git-guard). No direct probe of the form, so a weak confirm.
- status: current

## Attempt 9 (2026-12-01, marshell)
- what: a round budget for PRs that change a guard's parser (marshell's `.claude/hooks/` guard-shell, git-guard, git-calls, shell-words, route-cargo). The pre-merge review fixes everything for two fix rounds. After that it fixes only regressions and Important findings, files the rest on the known-limits issue (#265), and the next round only records. The rule goes in one place (`marshell-ship` step 3, or `CLAUDE.md` Flow), with a pointer from the other. Built in Doofess/marshell#276. Linked: [0016](0016-prose-review-rounds-do-not-converge.md), the same shape for prose.
- why: spec #266's PR #274 ran five `/code-review high` rounds (6, 8, 10, 7 and 9 findings), each finding new edge forms in `git-calls.mjs` and S6. Round 3's heredoc fix alone opened three regressions, which `marshell-reviewer` caught. The owner set this rule by hand after round 3, and set "round 5 only records" after round 4 ([the round's page](../marshell/2026-12-01-setup-review-round-1.md)).
- predicted: the next guard-parser PR in marshell merges after at most four review rounds, two of them fixing everything. No round after the second fixes a Minor or a nit, and each such finding has a #265 comment.
- accepted: yes, by the user, 2026-12-01 (friction offer after spec #266, "Guard-PR round budget").
- provenance: marshell, lead, claude-opus-5-5, PR #274 merged as Doofess/marshell@d39a398b.
- observed: 2026-12-03, PR #278 (#265 item 1), merged as Doofess/marshell@2379d4fb. **The prediction held.**
  - **Rounds:** #278 merged after two pre-merge rounds. Before the PR, `marshell-reviewer` ran six rounds on its branch.
  - **Round 1:** 5 findings. One fix: a wrong code comment. The nit "fix" in it proved wrong in Git Bash, reopened a bypass, and was reverted with pin tests.
  - **Round 2:** 5 findings, recorded only. All of them pass on `main` the same way.
  - **The owner narrowed "fix everything":** after round 1, the owner ruled that the PR fixes only what it adds itself. Holes that `main` already has go to #265.
  - **Every unfixed finding is on #265:** comment 7386426173.
  - No round after the second ran.
- status: current

## Attempt 10 (2026-12-01, marshell)
- what: in marshell's git reader (`.claude/hooks/git-calls.mjs`, with `shell-words.mjs`), the guards fail closed when the heredoc stripper (`stripBodies`) and the tokenizer disagree about a `<<`. That covers a `<<` the stripper opens that the tokenizer doesn't read as a redirect word of a command: one in a comment, inside an open `${…}`, in a quoted word outside `$(…)`, or in a blanked PowerShell `<# #>`. Such a command gets a can't-read problem, so the roles refuse and S10 does what it does with a readGit problem. A `<<` inside `$(…)` or backticks stays with the substitution's reading. Built by `setup-writer` on #265 item 1's branch, on top of the tie-each-body-to-its-segment fix. Matched here, as attempts 5 and 8 of [0007](0007-text-guards-refuse-ordinary-commands.md) were, because it trades one more contextual reading for a refusal.
- why: #265 item 1 (comment 7317616813), a regression of PR #274's heredoc queue. Its fix (`403d9bfe`, then `cfb2780a`) drew two `marshell-reviewer` rounds, and each found a narrow new path that `main` refused: round 1 `| bash;#<<A` and `bash -s"$(true <<A…)"`, round 2 `| bash -s${x:+<<A}` and PowerShell `| bash <# <<A #>`. Every one came from the two readers disagreeing. The lead took the design to the owner under `CLAUDE.md`'s Flow rule, and the ruling is recorded on #265 (comment 7320257918).
- predicted: `marshell-reviewer`'s next review of the heredoc reading, and the fix PR's pre-merge review, find no `<<` form where the two readers disagree that passes a role or S10 while `main` refuses it. The known cost is a false ask or refusal on odd honest text, such as an arithmetic `<<`. Claude Code's `git commit -m "$(cat <<'EOF' …)"` form is unchanged.
- accepted: yes, by the user, 2026-12-01 ("Fail closed (Recommended)").
- provenance: marshell, lead, claude-opus-5-5. The branch `fix-heredoc-wrapped-shell` off Doofess/marshell@d39a398b, with the builder's branch at `cfb2780a`.
- observed: 2026-12-03, PR #278, merged as Doofess/marshell@2379d4fb. **It held for the fail-closed build itself** (`3bacbed2`).
  - **Nothing that `main` refuses passes:** the sweeps by `marshell-reviewer` (over 300 payloads) and both pre-merge rounds found no form that passes a role or S10 while `main` refuses it.
  - **Every relaxation on top of it failed review with such a form,** and each was dropped or reverted:
    - `7d544718` (skip comments in `substitutions()`);
    - `62337bda` (a narrower comment-span rule);
    - `76ea0e12` (read a `'` in a double-quoted `${…}` as text).
  - **The check is incomplete:** `echo ${x:-$(echo })<<A}` is a form where the readers disagree, and the check misses it. `main` passes it too.
  - **The cost was larger than predicted.** Honest commit heredocs after a `#` comment holding an apostrophe, a backtick or an unclosed `$(` are refused or asked. Four other honest forms and posix-mode text are refused too (#265 comment 7386426173).
  - **Claude Code's commit form** is unchanged when no such comment comes before it.
  - **The fix this points to** is a `tokenize` that matches bash, suggested on #265 as a guard-parser slice.
- status: current

## Attempt 11 (2026-12-03, marshell)
- what: a bash cross-check in marshell's hook tests (`.claude/hooks/`). Each guard test command that a guard lets through is also run in Git Bash, with git swapped for a stub that prints `RAN`; the test fails when bash runs the stub, so the guard passed a command that runs git. It builds on #276 item 2's shared fixture helper and is #276's item 4, its own small `setup-writer` task ([#276 comment 7387327158](https://github.com/Doofess/marshell/issues/276#issuecomment-7387327158)).
- why: on PR #278 every relaxation of attempt 10's fail-closed reading regressed (`7d544718`, `62337bda`, `76ea0e12`). `76ea0e12` changed the reading on a review finding's claim about how bash reads `'` in `"${…}"`, taken on trust. Each regression was caught only by a reviewer who checked bash itself in Git Bash, with `echo RAN` in place of git ([the round's page](../marshell/2026-12-01-setup-review-round-1.md), "PR #278").
- predicted: the next guard-parser change that loosens a reading gets a failing test from the cross-check before any reviewer round. Checkable at the next guard-parser PR after #276 merges: no reviewer or pre-merge round reports a form that bash runs and the guard passes while the cross-check passed it.
- accepted: yes, by the user, 2026-12-03 ("Yes, own spawn").
- provenance: marshell, lead, claude-opus-5-5, branch `setup-276` off Doofess/marshell@2379d4fb.
- observed: 2026-12-04, not tested (found by the 2026-12-08 sweep). The next guard-parser PR was #300 (#296, `route-cargo.mjs`), merged as Doofess/marshell@746f46a7. The `bash -n` cross-check covers the git guard's and guard-shell's test commands only (`.claude/hooks/test-kit.mjs:157`, `git-guard.test.mjs:1109`, `guards.test.mjs:1812`), and #300 changed `route-cargo.mjs`, whose tests it doesn't read. None of #300's four review rounds reported an honest test case bash can't parse. Due again at the next PR that changes git-guard's or guard-shell's reading.
- status: current
- revised 2026-12-03 (the retro on `76ea0e12`, before the build): the check runs **both directions** ([#276 comment 7388733496](https://github.com/Doofess/marshell/issues/276#issuecomment-7388733496)). Besides the hidden-`RAN` bypass check, each command a test calls honest also runs through `bash -n` and a plain run, and a bash syntax error fails it. The bypass direction alone would not have caught `76ea0e12`, whose payload holds no git. Added prediction: on `76ea0e12`'s tests the wrong-reading direction goes red.
- revised again 2026-12-03, during the build: **parse-only** ([#276 comment 7393239226](https://github.com/Doofess/marshell/issues/276#issuecomment-7393239226)). The bypass half, which ran each command in a sandboxed Git Bash, drew new sandbox escapes in both `marshell-reviewer` rounds, so the lead took the design to the user by `CLAUDE.md`'s Flow rule.
  - **Round 1, at `d6b5f8c0`:** `SHELLOPTS`/`PS4`, `bash -l`, blindness after `&&`, and process leftovers.
  - **Round 2, at `5e21ec37`:** `bash -O extglob -p` re-enabled `kill` and stopped the reviewer's own process, `-O … -i` ran a `.bashrc`, and blindness after `||`.
  - **The user chose "Parse-only now":** only `bash -n` on the commands a test calls honest ships. The bypass half moves to #265's suggested guard-parser slice ([comment 7393239741](https://github.com/Doofess/marshell/issues/265#issuecomment-7393239741)).
  - **What this leaves of the prediction:** only the wrong-reading part. The next guard-parser change that makes an honest test case invalid bash goes red before a review.

## Attempt 12 (2026-12-04, omnichannel-platform)
- what: two parts.
  - (1) Pre-merge triage and the guard reviewers apply the guards' promise: they catch honest mistakes and the obvious retry after a refusal, and crafted spellings stay outside it. omnichannel's hook headers already say this (git-guard.mjs:10-12, gh-reads.mjs:4, lib.mjs:240), but reviews and triage didn't apply it. A crafted spelling (cmd `for` loop variables, a PowerShell `try { }` block, quoting tricks, an `if exist` prefix) is now "not changed: outside the promise". It is not fixed, and not filed as a gap. The promise moves to one place reviewers read (CLAUDE.md, with pointers from omni-reviewer.md and the hook headers), as a Spec B ticket. The lead applies it from PR #290 round 4.
  - (2) Hard barriers instead of more parsing where an outcome matters, like the whatsapp_biz `permissions.deny` rules of 2026-12-04. Candidates to research and then offer the user: Claude Code's sandbox (OS-level write and delete limits on Bash and PowerShell, per session or per agent, on Windows), a read-only GitHub token for the five read-only roles, and deny rules.
- why: PR #290 (Spec A, #279) took most of 2026-12-04. Review rounds 1-3 found 15 findings, most of them new spellings past text guards that already promised only honest mistakes (round 3: cmd `if exist … rd`, `for /d %d … rd`, `try { git commit }`, `.cmd` scripts). Each fix added parser code that drew the next round's findings.
- predicted: PR #290 round 4 and Spec B's pre-merge reviews converge within two rounds with no fix round spent on a crafted spelling, and #289's crafted items close as outside the promise. Part 2's check: once a hard barrier ships, the reviews stop reporting bypasses in the area it covers.
- accepted: yes, by the user, 2026-12-04 ("lets do 1 and 2").
- provenance: omnichannel-platform, lead, claude-opus-5-5, s279-guards at Doofess/omnichannel-platform@d728552c.
- observed (2026-12-04, PR #290 round 4 at d728552c): held for part 1. No fix round: one finding (`--help --help=false`) was ruled outside the promise, and four uncovered cases went to #289. The review itself still reported crafted spellings, since `/code-review high` doesn't read the promise yet. Still due at Spec B's pre-merge review, after the promise is in CLAUDE.md.
- observed (2026-12-04, part 2's research): Claude Code 2.1.336 has no sandbox on native Windows, and none is planned (anthropics/claude-code#46740 was closed as not planned). Subagents share the lead's process, settings and environment, so a per-role GitHub token reaches only separately launched sessions, and it is a default rather than a barrier (gh's stored login and Git Credential Manager stay reachable). The hard barriers in reach: per-agent tool removal, `permissions.deny` (session-wide; PowerShell rules parse the AST), and branch protection. Note: [shared/notes/claude-code/2026-12-04-hard-barriers-native-windows-2.1.336.md](../shared/notes/claude-code/2026-12-04-hard-barriers-native-windows-2.1.336.md). The offer to the user follows.
- revised (2026-12-04, the user's choice "Deny list + promise"): part 2 becomes a Spec B ticket. A session-wide `permissions.deny` list in `.claude/settings.json` covers GitHub and git actions no session here takes (for example `gh repo delete`, `gh release delete`, `gh pr close`, a force-push to `main`), as a backstop beside the hooks. No host change. Prediction for part 2: Spec B's reviews report no bypass of a denied action through the PowerShell tool. Bash spellings past a deny rule fall outside the promise.
- observed (2026-12-05, Spec B's pre-merge review, PR #309; found by the 2026-12-08 sweep): partly held. Part 1: no fix round went to a crafted spelling, but the review took four `/code-review high` rounds, not two. Rounds 1 and 2 fixed ordinary defects, round 3's fix was an owner policy ruling (#312 item 1), and round 4's two guard findings were answered "outside the guards' promise". #289 is still open. Part 2 failed once: #301's round-2 review (`7640f950` subagent `agent-a68927a22cd7b03eb`) ran `git push origin --delete t301 main` and three force forms of a `main` push through the PowerShell tool past the deny list. 013688ca closed them in Bash only, and bc0eada3 pins the PowerShell side as a known limit; GitHub's "Protect main" ruleset still stood.
- status: current
