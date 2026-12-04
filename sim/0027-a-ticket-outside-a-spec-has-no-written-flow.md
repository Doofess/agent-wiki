---
id: 0027
name: a ticket outside a spec has no written flow
opened: 2026-12-04
---

Related: [0017](0017-fix-rounds-respawn-builders-from-scratch.md) (the two-round resume cap, attempt 4).

On 2026-12-03, omnichannel-platform's `CLAUDE.md` (How work runs) described only a spec run: an integration branch, `merger`, one PR per spec. #273 and #276 were single tickets branched from `origin/main`. The lead's #273 brief told the `setup-writer` to push, git-guard refused it ("a push; commit on your ticket branch and report: the merger carries it"), and the lead pushed and opened PRs #275 and #278 itself. Retro on the #276 builder, 2026-12-04.

## Declined offers
- [omnichannel-platform/2026-12-01-agent-workflow-rollout.md](../omnichannel-platform/2026-12-01-agent-workflow-rollout.md), "Declined offers": one `CLAUDE.md` line on a ticket outside a spec (the builder commits on a branch from `origin/main`; the lead pushes, opens the PR and runs pre-merge-review), with sim 0017 attempt 4's cap moved ahead of the round-1 fix spec (offered 2026-12-04).
