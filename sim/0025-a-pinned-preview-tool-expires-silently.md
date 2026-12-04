---
id: 0025
name: a pinned preview tool expires silently
opened: 2026-12-04
---

Related: [0019](0019-a-fresh-clone-lacks-per-clone-state.md) (per-PC state the setup assumes).

On 2026-12-03, omnichannel-platform's pinned kotlin-lsp 271.2085.0 (a JetBrains preview build) stopped starting with "This build of kotlin-server has expired". The `omni-kotlin-lsp` plugin failed without a word until `/plugin` showed it (#273). #276 (PR #278, merged 8b6388a6) added a SessionStart warning, built as a ticket the user chose, not as a SIM attempt.

## Declined offers
- [omnichannel-platform/2026-12-01-agent-workflow-rollout.md](../omnichannel-platform/2026-12-01-agent-workflow-rollout.md), "Declined offers": this record with #276's warning as attempt 1, and a `/schedule` job to check for new kotlin-lsp releases (offered 2026-12-04).
