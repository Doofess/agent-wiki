---
id: 0044
name: a feature's lifecycle lives only in an issue, so a lead or agent proposes work on a feature that is being removed
opened: 2026-12-09
---

## Attempt 1 (2026-12-09)
- what:
  - a global rule of work: every project keeps a DevOps manifest of its features (lifecycle, owning area, needs, where it was decided, what replaces it), in an industry-standard format, read before proposing, grilling or briefing, and kept current by the workflow (spec, ticket criterion, builder commit, review finding, slice end, CI);
  - Doofess/claude-setup#246 for the global rule;
  - Doofess/marshell#436 for Marshell's own manifest (research first, then a slice after #400).
- why: on 2026-12-09, in marshell #400 session 3, the lead proposed and filed new approval-card wording (#435) although the owner had decided that #238 removes approval cards. The owner reminded the lead, and #435 was closed. The decision lived only in #238's body.
- predicted: once both land, no lead or agent proposes work on a feature marked as being removed. Checkable event: the first grilling after Marshell's manifest exists reads it, and the session's briefs point at entries instead of retelling them.
- accepted: by the owner, 2026-12-09 ("make it a global rule of work").
- provenance: marshell, lead session (Opus 5.5), 2026-12-09; [page](../marshell/2026-12-09-current-directory-implement-spec-3.md).
- observed: due at the first grilling after Marshell's DevOps manifest lands.
- status: current
