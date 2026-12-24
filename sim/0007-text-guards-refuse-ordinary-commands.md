---
id: 0007
name: text guards refuse ordinary commands that only mention a guarded word
opened: 2026-11-30
---

## Declined offers
- [setup-review round 1](../claude-setup/2026-11-30-setup-review-round-1.md), "Declined offers": builders and the merger get the scout's gh rule (offered 2026-11-30).
- [omnichannel-platform/2026-12-01-agent-workflow-rollout.md](../omnichannel-platform/2026-12-01-agent-workflow-rollout.md), "Declined offers": git-guard reads `git merge-tree` and stops refusing a `grep` whose pattern names git, inside #274 (offered 2026-12-04).
- [marshell/2026-12-04-slice-6aa-2-unread.md](../marshell/2026-12-04-slice-6aa-2-unread.md), "Retro": a marshell scout pitfall line on GitHub paths beside a `$VAR` or `$(...)` tripping Claude Code's isolation check (offered 2026-12-04).

## Attempt 1 (2026-11-30)
- what: #81 item 9, added to skill-writer's #81 ticket on integration branch `setup-review-r1-nits`. `git_guard.py builder` stops refusing `cd <sub> && git ...`, a heredoc whose body mentions `git checkout`, and `git clone` to an 8.3 short path (`HOMEOF~1`), with a hook-JSON test for each, keeping the push and gh-write refusals beside them. Same class as #81 item 2 (scout: `grep -c git README.md`) and item 5 (demo_guard: `-Encoding` read as `-EncodedCommand`).
- why: in the PR #87 batch (2026-11-30), five of seven builders hit one of these refusals and worked around it (see [round 1](../claude-setup/2026-11-30-setup-review-round-1.md), "Friction the builders reported"). Distinct from [sim 0005](0005-text-guards-get-bypassed.md): that one is commands that slip past a guard; this one is honest commands a guard stops.
- predicted: in the next builder batch after this merges, no builder reports a false refusal by git_guard or demo_guard for these shapes, and the guards' refusal tests all still pass. setup-review round 2 may still find other spellings of the class, as narrow nits.
- accepted: yes, by the user, 2026-11-30 ("Add to #81 now").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798. Builder: skill-writer on #81.
- observed: 2026-11-30, the lead's own session: the pre-merge gate (project hook) refused a wiki heredoc whose text described a PR merge. That is documented gate behaviour ("write such text with the file tool"), noted here as the same class, not part of this attempt.
- observed: 2026-11-30, the same day: the #88 and #89 builders reported the "chained git" refusal again, and engine-scout traced that shape to Claude Code's own worktree-isolation shell check (2.1.332), not to git_guard. So part of this attempt's "why" was misattributed. The #81 builder was told to reproduce each case against git_guard first and to leave git_guard alone for any case it allows.
- status: revised

## Attempt 2 (2026-11-30)
- what: #94 item 12. Each worktree builder's file says: one plain git call per shell call, run from the worktree root, and how to tell the engine's refusal ("This agent is isolated in the worktree") from git_guard's ("Refused by git_guard").
- why: attempt 1's observed result. The engine's isolation check refuses a command that names git twice, and no setting changes it ([engine facts](../shared/claude-code-engine-facts.md), round 1 triage facts).
- predicted: in the next builder batch after #94 merges, no builder reports a chained-git refusal or a workaround for one.
- accepted: under the user's 2026-11-30 acceptance of attempt 1 ("Add to #81 now"), which asked for the false refusals to be fixed; the lead moved the fix to the cause and told the user at the next relay.
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798. Source: engine-scout, `shared/notes/claude-code/2026-11-30-isolated-worktree-shell-check-2.1.332.md`.
- observed: missed (2026-11-30): in the round-2 builder batch, the first after #94 merged, builders reported chained-git refusals, from the engine's worktree-isolation check rather than git_guard ([setup-review round 2](../claude-setup/2026-11-30-setup-review-round-2.md), "Friction the builders reported"). Filled 2026-12-01.
- status: current

Attempt 1 observed (2026-11-30, #81 done at worktree head ad0e497): `git_guard.py builder` already allowed all three item 9 shapes. The refusals were the engine's isolation check ("too complex to verify"), so item 9 only pins them as passing. Attempt 1's guard-side change was not needed.

## Attempt 3 (2026-11-30)
- moved (2026-12-01): a declined offer, not an attempt; now under Declined offers above.

## Attempt 4 (2026-11-30)
- what: the scout profile's fix for #81 item 2 (`grep -c git README.md` refused) is turned around. #81 had made git count only where a command starts. Now every `git` word counts as a call again, except as plain data to a known reader (grep, rg, findstr, Select-String, echo, cat, Get-Content and the like). Unknown heads fail closed. Built by skill-writer as PR #96's review round-2 fix.
- why: the "only where a command starts" reading opened bypasses that the old reading refused. PR #96 review round 1 found git after `do`, `then`, `!` and `eval`. Round 2, after those were added, found `$x = git stash`, `find -exec git`, `VAR=x nohup git` and `parallel git`. That is the same whack-a-mole as [sim 0005](0005-text-guards-get-bypassed.md) attempt 1, and the same cure: an allowlist (of readers), not a parser of command heads.
- predicted: PR #96's review round 3 finds no git write that passes the scout profile with an honest command, and `grep -c git README.md` still passes. Any new finding is a reader missing from the allowlist (a false refusal), not a bypass.
- accepted: the lead's call inside PR #96's review loop (2026-11-30), as the fix of a confirmed regression in an accepted change; reported to the user with the round-2 verdicts.
- provenance: claude-setup, lead, claude-opus-5-5; PR #96 head 0b27de7, integration branch `setup-review-r1-nits`.
- observed: 2026-11-30, PR #96 review rounds 3 and 4. Failed. Round 3 found a git word ending a command never counted (`... | xargs git`), and its fix, an end-of-text match, made round 4 find builders refused `git commit -m "... gh"` and scouts refused `git log --grep git`, both allowed on main. Round 4 also found `rg -n "Git Bash"` refused, because a runner word anywhere turned off the reader exception. Four review rounds each found new bypasses or new false refusals in the reading of git and gh words.
- status: revised

## Attempt 5 (2026-11-30)
- what: git_guard's reading of git and gh words goes back to main's for every profile: a git or gh word anywhere counts as a call. Scouts search for such text as `g[i]t` / `g[h]`, as builders do. This removes #81 item 2's fix and every later reading change; the PR's other guard work stays (graphql refusals, fail-closed hooks, demo_guard everywhere, the gate on gh api, the demo_guard fixes). The scouts' scratch-repo exception ([sim 0010](0010-scouts-cannot-build-probe-fixtures.md)) stays, with `-c` options and `core.worktree`/`core.hooksPath` config writes refused there.
- why: attempt 4's observed result. The strict reading is the one PR #80's five review rounds and setup-review round 1 already examined; its false refusals have a known, cheap workaround, and the user had already chosen it for builders (attempt 3).
- predicted: PR #96's review round 5 finds no bypass or false refusal in the reading of git and gh words that main didn't already have. Scouts meet the false refusal for a literal git word in a search, and use `g[i]t`.
- accepted: yes, by the user, 2026-11-30 ("Back to main's strict reading"; "Keep it, refuse core.worktree").
- provenance: claude-setup, lead, claude-opus-5-5; PR #96 head 548d371.
- observed: 2026-11-30, held. PR #96 review round 5's four items lay outside the reading of git and gh words (#98 items 15 to 18), and setup-review round 2 found none in it either. The scouts' literal-word false refusals (#98 items 5 and 14) are the expected cost; #100 decides between dropping gh words at a data position and documenting `g[h]`.
- status: current

## Attempt 6 (2026-11-30)
- what: #112 item 3 (from #109, first raised in #100 item 4): git_guard refuses a verbless gh group only where the gh word starts an unquoted statement or xargs runs it (`gh_runners` in `.claude/hooks/git_guard.py`); the same words in text (`git commit -m "Read it with gh issue"`) pass. A contextual reading, against attempt 5's lesson, for verbless gh calls only. Not logged here when it was ticketed; the lead adds it after the fact, as the change that attempt 7 replaces.
- why: the scouts' and builders' false refusals of a verbless gh phrase in prose (attempt 5's expected cost, #98 items 5 and 14).
- predicted: not written down at the time.
- accepted: yes, by the user, 2026-11-30 (round 3's "yes on all three", which folded #109 into the batch).
- provenance: claude-setup, skill-writer, PR #118 (integration branch `setup-review-r3`).
- observed: 2026-11-30, PR #118's pre-merge review round 2 (head 3c4c370): failed, the same way attempt 4 did. Three ways past it: xargs inside a quoted `bash -c` script, a quoted separator in xargs's own arguments (`xargs -d ';' gh pr`), and GNU `parallel` as the runner. A scout's `Select-String -Pattern 'GH pr'` passing was also found, against CLAUDE.md's scout row.
- status: revised

## Attempt 7 (2026-11-30)
- what: a gh call with no verb is refused when the command holds a runner word anywhere, quoted or not, in any case (`xargs`, `parallel`, find's `-exec`/`-execdir`); otherwise it passes, since without a runner it only prints help. No quote, separator or statement-start parsing for this rule. CLAUDE.md's scout row and its copies say so. Skill-writer, on PR #118.
- why: attempt 6's observed result. A runner word anywhere is a reading with nothing to misparse, like attempt 5's.
- predicted: PR #118's review round 3 finds no runner spelling past the verbless-gh rule. The known cost: prose that names both a runner and a verbless gh phrase is refused (`git commit -m "Batch it with xargs, not gh pr"`).
- accepted: yes, by the user, 2026-11-30 ("Refuse when a runner is named"; "Docs follow your git_guard choice").
- provenance: claude-setup, lead, claude-opus-5-5; PR #118 head 3c4c370.
- observed: 2026-11-30, PR #118's pre-merge review round 3 (head ae63151): failed. Its premise, that a verbless gh call only prints help, is false: a gh alias or extension runs its whole action with no verb (`gh pm`). Spellings that hand gh its verb without a runner word also passed: `Start-Process gh -ArgumentList 'pr merge 1'` (the quoted list reads as one group word), `eval "gh pr" merge 1`, `iex ('gh pr ' + 'merge 1')`, and `cmd="gh pr"; $cmd merge 1`. The lead's probe on ae63151 confirmed all six exit 0 for builders; main refuses each. The third contextual reading to fail review (attempts 4, 6, 7). The lead had recommended it.
- status: revised

## Attempt 8 (2026-11-30)
- what: back to main's strict reading for gh calls with no verb, for every profile. A gh group with no verb is refused wherever the word appears, quoted or not. A help flag exempts it only when the command names no runner word (round 1's `xargs gh pr -R -h`). A gh call with no group is refused when a runner word is anywhere in it. The docs return to "a gh word anywhere counts", with `g[h]` for searches. PR #118's other git_guard changes stay. Skill-writer, on PR #118.
- why: attempt 7's observed result, and attempt 5's lesson again: a reading with nothing to parse has nothing to misparse.
- predicted: PR #118's last review round finds no verbless-gh spelling past git_guard that main refuses. The cost comes back, as before #112: prose with a verbless gh phrase is refused (`git commit -m "Read it with gh issue"`; workaround `git commit -F <file>`), and scouts search for `g[h]`.
- accepted: yes, by the user, 2026-11-30 ("Back to main's strict rule").
- provenance: claude-setup, lead, claude-opus-5-5; PR #118 head ae63151.
- observed: 2026-11-30, PR #118's last review (round 4, head f91f195): held. It found no verbless-gh spelling past git_guard. Its one guard finding was a different reading: a runner feeding `gh api` its method or endpoint. That is pre-existing on main and filed as #119 item 2.
- status: current

## Attempt 9 (2026-12-03, omnichannel-platform)
- what: one line in the writers' and the merger's agent files. Run the manifest step and `git add` first, then `git commit` in a call of its own. The reason: the pre-commit hook (gitleaks and the `FILE_MANIFEST.json` check) judges the whole command before any part of it runs. The parser doesn't change. In the fix spec of omnichannel-platform's setup-review round 1 (setup-writer).
- why: in #251, "update the manifest, add, commit" in one call was always refused, and agents found the split only by failing ([the rollout page](../omnichannel-platform/2026-12-01-agent-workflow-rollout.md), the #264 live proof). It matches this record: a hook that reads command text refuses an honest, ordinary command. Following attempts 5 and 8, the fix documents the working form instead of widening the reading.
- predicted: in the first omnichannel-platform spec built after the fix merges, no writer or merger reports this refusal or a retry after it.
- accepted: yes, by the user, 2026-12-03 ("Document separate calls (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, agent-rollout at eebfa21d.
- observed: due at the first omnichannel-platform spec built after round 1's fixes merge.
- status: current

## Attempt 10 (2026-12-05, claude-setup)
- what: one line in `.claude/agents/skill-writer.md`: never name the live-check stop script in a shell command, a path or a commit message; stage with `git add -u`, commit with `git commit -F <file>`. Pinned in `tests/test_roster.py`. The guard itself doesn't change. Doofess/claude-setup#227, skill-writer, integration branch `sim0007-stop-script-note`.
- why: on 2026-12-05 demo_guard refused a skill-writer's git command three times because it named the stop script (`stop-demo.ps1` holds a stop word): two commit messages and a `git add` path on #223's builders ([the follow-ups page](../claude-setup/2026-12-05-followups-221-to-224.md)). It was also on the designer run's friction list ([designer run](../claude-setup/2026-12-04-designer-implement-spec.md), "After the merge"). Each builder found the same workaround on its own. The owner chose the prose line over teaching the guard the file name.
- predicted: the next skill-writer ticket that changes the live-check skill reports no demo_guard refusal over the stop script's name.
- accepted: yes, by the user, 2026-12-05 ("One line in skill-writer.md").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@4562c8c.
- observed: 2026-12-05, held. #226's skill-writer changed `.claude/skills/live-check/` (capture.ps1, empty_scratch.py, SKILL.md) and reported no friction. #229's builder, which changed demo_guard's message, reported "the guard refused none of my commands". Both had the line in their brief as well as their file, so this shows the brief or the file working, not the file alone.
- status: current

## Attempt 11 (2026-12-13, claude-setup)
- what: remove `demo_guard.py` from every roster agent, with its tests, its CLAUDE.md row, the `k[i]ll` and `stop-demo[.]ps1` workarounds in agent bodies, and its manifest entry; the stop rule stays as an instruction (live-check's SKILL.md and the user's memory): a demo stops only through `stop-demo.ps1` with its token, never `claude.exe` or `WindowsTerminal.exe` by hand. One skill-writer ticket (issue filed 2026-12-13), built before spec #285. Matches this record: the guard refused ordinary commands again (a `cd` before the stop script, two engine-scout probes on 2026-12-12 and 2026-12-13), after attempts 5 and 10 on the same guard.
- why: the user decided on 2026-12-13 they no longer need the guard (D1, D2 in the lead's session); the guard's refusals keep costing agents steps.
- predicted: from the merge on, no agent reports a demo_guard refusal or a stop-word workaround, and over the next five live checks every demo is stopped by its stop script and token, with no claude.exe or Windows Terminal of the user's stopped.
- accepted: by the user, 2026-12-13.
- provenance: claude-setup, lead session of 2026-12-12/13 (Opus 5.5), at `Doofess/claude-setup@f9320bc`.
- observed: due at the fifth live check after the removal merges.
- status: current

## Attempt 12 (2026-12-23, claude-setup)
- what: the `setup:setup-check` skill's Global layer step stops telling the checker to read the git name and email with `git config`; it reads the installer check's two commit-identity rows, which hold the same facts. The guard is not widened. Part of Doofess/claude-setup#538 (spec #512). Matches this record: `git_guard.py scout` refused an ordinary read the checker's own skill asks for; this time the fix is on the caller's side.
- why: the machine-checker reported the refusal as friction after the install of Doofess/claude-setup@30fb3c5 on 2026-12-23; the identity was confirmed only by the rows.
- predicted: the first machine check after spec #512's install reports no guard refusal in the setup check's steps.
- accepted: by the owner, 2026-12-23 ("For S1, I go with your recommendation").
- provenance: claude-setup, lead session `claude-setup-lead-d83a`, at `Doofess/claude-setup@30fb3c5`.
- observed: 2026-12-24, held. The first machine check after spec #512's install (`install.ps1` from `Doofess/claude-setup@e3f76ce`, lead session `claude-setup-lead-d9ab`) followed the setup-check skill's steps for a PC under `install.ps1` and reported "no refusal": `git rev-parse`, `branch --show-current`, `fetch -q`, `status -sb` and `gh auth status` all ran, and the identity came from the check's two rows. The pull was not attempted (main was not behind), and every `install.py` command was skipped, as the PC had not moved (#544), so the skill's `install.py` steps are unobserved.
- status: current
