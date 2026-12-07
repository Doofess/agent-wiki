---
id: 0023
name: Windows path forms (spaces, 8.3 names, URL encoding) break tools
opened: 2026-12-03
---

## Attempt 1 (2026-12-03, omnichannel-platform)
- what: the hook suite (`pnpm test:hooks`) runs its path-handling tests from a folder whose name contains a space, once by its long form and once by its 8.3 form. setup-writer builds it in the fix spec of omnichannel-platform's setup-review round 1. Making direct `./gradlew test` runs work (`maven.repo.local`) is on the leftovers issue, #270.
- why: in the #251 run, honest path forms broke tools twice:
  - #253: the scratch path's 8.3 form, `C:\Users\HOMEOF~1`, expanded to the long path with a space and broke six hook tests.
  - #260: Robolectric's jar path `C:\Users\Home%20Office\.m2\...` broke about 340 Compose tests until the gate passed it the 8.3 path. Running `./gradlew test` directly on the desktop still fails.

  - Seen in the 2026-12-03 clean-up: #260's worktree held a stray `C\Program Files\Git\mnt\c\Users\...` tree. Git Bash had turned a WSL `/mnt/c/...` path into a Windows path under its own install folder, and a program then created it relative to the worktree.

  The 8.3 gap in the guards themselves is [0009](0009-guard-reach-has-gaps.md). This record covers tools breaking on path forms that are honest.
- predicted: the next path-handling change that breaks on a space or an 8.3 form fails `test:hooks` before review, not in a builder's run.
- accepted: yes, by the user, 2026-12-03 ("Add the fixture (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, agent-rollout at eebfa21d.
- observed: 2026-12-04, failed (found by the 2026-12-08 sweep; the user ruled on 2026-12-08 that the event counts from Spec A's merge, PR Doofess/omnichannel-platform#290, which carried #288's path-form fixture). The first change to the hooks' path handling after it was #300's loader. At e24ec7b6 it keyed paths with `path.resolve` (`load-guard.mjs:50`) and passed `test:hooks` (1503 pass), yet with an 8.3 or junction working folder it refused the checkout's way out. `omni-reviewer`'s round-1 probe caught it before the merge (`C--dev-omnichannel-platform/7eba6c0b-…/subagents/agent-a3f38d70e0e98e6a9.jsonl`), and 265d5af0 fixed it with `realpathSync.native`. `path-forms.test.mjs` re-runs only the `agent-scope`, `lib` and `guard-files` tests, so it never ran the loader from a spaced or 8.3 folder.
- status: current

---
