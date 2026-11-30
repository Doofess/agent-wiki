---
id: 0007
name: text guards refuse ordinary commands that only mention a guarded word
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: #81 item 9, added to skill-writer's #81 ticket on integration branch `setup-review-r1-nits`. `git_guard.py builder` stops refusing `cd <sub> && git ...`, a heredoc whose body mentions `git checkout`, and `git clone` to an 8.3 short path (`HOMEOF~1`), with a hook-JSON test for each, keeping the push and gh-write refusals beside them. Same class as #81 item 2 (scout: `grep -c git README.md`) and item 5 (demo_guard: `-Encoding` read as `-EncodedCommand`).
- why: in the PR #87 batch (2026-11-30), five of seven builders hit one of these refusals and worked around it (see [round 1](../2026-11-30-setup-review-round-1.md), "Friction the builders reported"). Distinct from [sim 0005](0005-text-guards-get-bypassed.md): that one is commands that slip past a guard; this one is honest commands a guard stops.
- predicted: in the next builder batch after this merges, no builder reports a false refusal by git_guard or demo_guard for these shapes, and the guards' refusal tests all still pass. setup-review round 2 may still find other spellings of the class, as narrow nits.
- accepted: yes, by the user, 2026-11-30 ("Add to #81 now").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798. Builder: skill-writer on #81.
- observed: 2026-11-30, the lead's own session: the pre-merge gate (project hook) refused a wiki heredoc whose text described a PR merge. That is documented gate behaviour ("write such text with the file tool"), noted here as the same class, not part of this attempt.
- observed: 2026-11-30, the same day: the #88 and #89 builders reported the "chained git" refusal again, and engine-scout traced that shape to Claude Code's own worktree-isolation shell check (2.1.332), not to git_guard. So part of this attempt's "why" was misattributed. The #81 builder was told to reproduce each case against git_guard first and to leave git_guard alone for any case it allows.
- status: revised

## Attempt 2 (2026-11-30)
- what: #94 item 12. Each worktree builder's file says: one plain git call per shell call, run from the worktree root, and how to tell the engine's refusal ("This agent is isolated in the worktree") from git_guard's ("Refused by git_guard").
- why: attempt 1's observed result. The engine's isolation check refuses a command that names git twice, and no setting changes it ([engine facts](../../shared/claude-code-engine-facts.md), round 1 triage facts).
- predicted: in the next builder batch after #94 merges, no builder reports a chained-git refusal or a workaround for one.
- accepted: under the user's 2026-11-30 acceptance of attempt 1 ("Add to #81 now"), which asked for the false refusals to be fixed; the lead moved the fix to the cause and told the user at the next relay.
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798. Source: engine-scout, `shared/notes/claude-code/2026-11-30-isolated-worktree-shell-check-2.1.332.md`.
- observed:
- status: current

Attempt 1 observed (2026-11-30, #81 done at worktree head ad0e497): `git_guard.py builder` already allowed all three item 9 shapes. The refusals were the engine's isolation check ("too complex to verify"), so item 9 only pins them as passing. Attempt 1's guard-side change was not needed.

## Attempt 3 (2026-11-30)
- what: offered: give builders and the merger #81 item 2's scout rule (git and gh count only where a command starts), in #95.
- why: #81's builder had a `sed` command refused by `git_guard.py builder` because its text held the word `gh`; it used Edit instead.
- predicted: (not built) fewer false refusals, at the cost of a wider surface for the next review to probe on the two profiles that guard pushes and gh writes.
- accepted: no, by the user, 2026-11-30 ("Leave builders strict"). The cheap workaround stays: Edit, or a different spelling. #94 item 13 makes the builder files say so.
- provenance: claude-setup, lead, claude-opus-5-5; integration branch `setup-review-r1-nits`.
- observed:
- status: removed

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
