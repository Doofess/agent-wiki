---
id: 0029
name: a broken guard file locks every shell
opened: 2026-12-04
---

Related: [0005](0005-text-guards-get-bypassed.md) (attempt 10, fail closed), [0011](0011-agents-write-into-shared-places.md).

On 2026-12-04 (session 2 of spec #279), the merger merged `t279-fixB` into `s279-guards` in the lead's `agent-rollout` checkout, the same checkout whose `.claude/hooks/` the lead's and the merger's sessions load. The merge conflicted in `git-guard.mjs` (`commitVerbProblem`). The conflict markers stopped the hook from loading, it failed closed, and it refused every Bash and PowerShell call, `git merge --abort` included. The lead settled the hunk with the Edit tool, which no hook covers, and the merger concluded the merge. Source: [the round's page](../omnichannel-platform/2026-12-04-setup-review-round-1.md), "Session 2".

## Attempt 1 (2026-12-04, omnichannel-platform)
- what: a Spec B ticket. `.claude/settings.json` registers one small, stable loader, `run-hook.mjs`, that imports each guard. If a guard fails to load, the loader still refuses everything except read-only git (`status`, `diff`, `log`) and `git merge --abort` / `git checkout --ours|--theirs` on paths under `.claude/hooks/`, and its reason says the guard failed to load and which command gets out. The loader carries a reason line and its own tests.
- why: the incident above. Failing closed (sim 0005 attempt 10) is right for a guard that is wrong, but a guard that cannot load also blocks the way back out of the merge that broke it.
- predicted: a broken guard file never again needs an Edit-tool rescue. The check: the loader's tests (a guard file with conflict markers, `git merge --abort` passes, `git push` is refused), and the next conflict in `.claude/hooks/` is settled from the shell.
- accepted: yes, by the user, 2026-12-04 ("Loader with escape").
- provenance: omnichannel-platform, lead, claude-opus-5-5, s279-guards at Doofess/omnichannel-platform@d728552c.
- observed: 2026-12-05, partly held (found by the 2026-12-08 sweep). #300's loader tests passed and merged (bbf744f2; `load-guard.test.mjs` builds real merge conflicts and checks that the lead's `git merge --abort` gets through a broken guard). The next conflict in `.claude/hooks/` (`t291-fixB` in `git-guard.mjs`, 2026-12-04 about 21:56Z) was settled from the shell, but the conflicted file wasn't live: the sessions loaded hooks from the main checkout on ec8e5d5b, which had no loader yet. No conflict has hit live hooks since the loader reached main (PR #309, 2026-12-05), so that half is untested.
- status: current
