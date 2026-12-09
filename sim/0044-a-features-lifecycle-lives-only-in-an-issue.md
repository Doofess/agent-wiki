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

## Attempt 2 (2026-12-09)
- what: refinements of attempt 1's rule after PR #247's review (Doofess/claude-setup#248):
  - the lead opens the manifest-only PR itself;
  - a dropped slice's new entries are deleted, or become planned;
  - "change a feature" joins the read trigger, so builders read their entry;
  - a changed shipped feature keeps shipped, with a "being changed by" pointer;
  - one manual sentence on the extra PRs, and a pin on the manual paragraph;
  - the offer settles the format by research first, then cuts tickets per area.
- why: PR #247's pre-merge rounds 3 and 4 left these cases open ([page](../claude-setup/2026-12-09-devops-manifest-rule.md)).
- predicted: as attempt 1. In addition, the first spec in a project with a manifest yields exactly one manifest-only PR, marking a reworked shipped feature with a pointer, not as being built.
- accepted: by the owner, 2026-12-09 ("i'll go with the recommended for all of them").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-09; Doofess/claude-setup#248.
- observed: due at the first spec in a project with a manifest.
- status: current
