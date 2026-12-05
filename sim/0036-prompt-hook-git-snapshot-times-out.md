---
id: 0036
name: a per-prompt hook does work that grows with the repo's disk activity, so it times out and the user sees the error
opened: 2026-12-05
---

## Attempt 1 (2026-12-05)
- what: skip the vendored security-guidance plugin's UserPromptSubmit git baseline snapshot (`capture_git_baseline`, `git add -u` on a copy of the index) while `ENABLE_STOP_REVIEW=0`, as a local patch recorded in `.claude/skills/security-guidance/VENDOR.md`; Doofess/omnichannel-platform#314, built by setup-writer on branch `t314`.
- why: the owner kept seeing `UserPromptSubmit hook [command hook 2] timed out after 30s` in omnichannel-platform (2026-12-05). `~/.claude/security/log.txt` showed the snapshot taking about 1s normally and 5 to 22s while spec worktrees were created or removed; the killed runs log nothing. The snapshot's main reader, the Stop review, is off in that project (user, 2026-11-28).
- predicted: no more prompt-hook timeouts in omnichannel-platform, even during a spec's worktree creation and cleanup; checkable at the next spec's cleanup (dozens of worktrees removed while prompts arrive), where the user sees no timeout and the log shows no slow UPS line.
- accepted: by the user, 2026-12-05 (chose "skip it when review is off" over a raised timeout, dropping the entry, or an upstream check first).
- provenance: omnichannel-platform, lead session (Opus 5.5), during spec 291's cleanup; #314.
- observed: 2026-12-06, partial. Since #315 merged (86151ce2, 2026-12-05 ~14:00 local), `~/.claude/security/log.txt` shows 18 prompts with `UPS: took` at most 0.11s (before: up to 21.67s), and the owner reported no timeout. That span held #317's flow (Doofess/omnichannel-platform PR #319, merged 85bff057): two worktrees created and removed, two local-stack restarts, CI runs. The predicted test, a spec cleanup removing dozens of worktrees, has not happened yet: still due at the next such cleanup.
- status: current
