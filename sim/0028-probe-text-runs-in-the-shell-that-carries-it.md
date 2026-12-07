---
id: 0028
name: probe text runs in the shell that carries it
opened: 2026-12-04
---

Related: [0005](0005-text-guards-get-bypassed.md) (hard barriers, attempt 12), [0009](0009-guard-reach-has-gaps.md).

On 2026-12-04, during #283's fix round 2 (spec #279, PR #290), a fresh `setup-writer` typed a guard probe on the shell command line whose test text held `$(gh pr close 5)`. The outer shell expanded it and ran a real `gh pr close 5`. GitHub refused the call: PR #5 had merged on 2026-10-20, and the lead found it unchanged (`gh pr view 5`). The writer then kept every probe string in a file. git-guard's gh read-only list (`GH_READ_ONLY`, git-guard.mjs:294 at Doofess/omnichannel-platform@d728552c) holds omni-reviewer, test-runner, live-checker, merger and scout. Writers aren't on it, so their own guard let the write through. Source: [the round's page](../omnichannel-platform/2026-12-04-setup-review-round-1.md), "Incident".

## Attempt 1 (2026-12-04, omnichannel-platform)
- what: two parts, both as Spec B tickets. (1) The six writers (database, api, windows, android, setup-writer, docs-writer) join git-guard's gh read-only roles: gh reads and `gh api` GET only, and the lead alone writes to GitHub (PRs, issues, comments). (2) `setup-writer.md` and the hook tests' README say that guard probe strings live in files and go through a guard's exported check or a payload file on stdin, never as text on a shell line.
- why: the incident above. The writer's text guard had no reason to refuse a gh write. The probe ran because shell syntax in test text was written where a shell reads it.
- predicted: no builder's shell reaches a GitHub write in Spec B or the spec after it, and no setup-writer transcript in Spec B puts probe text holding `$(`, a backtick or `;` on a shell line. The check: the Spec B builders' transcripts, and `gh` audit (PR, issue and comment events by the owner's account during the run, against the lead's own calls).
- accepted: yes, by the user, 2026-12-04 ("Both below").
- provenance: omnichannel-platform, lead, claude-opus-5-5, s279-guards at Doofess/omnichannel-platform@d728552c.
- observed: 2026-12-05, held for Spec B (#291, PR #309; found by the 2026-12-08 sweep, whose check for probe text on shell lines is a heuristic search). 25 `setup-writer` and 3 `docs-writer` agents made 1,068 shell calls: none was a gh write or a `git push`, and the probe strings sat in heredoc-written scratch files (`probe7b.mjs`, `push.mjs`, `cases-spell.txt`), not on shell lines (lead sessions 7eba6c0b, 7640f950 and b068641c). The spec after Spec B (#311) has not run, so that half stays due.
- status: current
