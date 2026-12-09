# 2026-12-09 the DevOps manifest rule (#246)

Source: Doofess/claude-setup#246 (filed by the owner from a marshell lead session), the owner's decisions comment on it (2026-12-09), PR #247. Root cause and attempt: [SIM 0044](../sim/0044-a-features-lifecycle-lives-only-in-an-issue.md).

## The owner's decisions (2026-12-09)

The lead grilled six questions in chat, and the owner accepted every recommendation ("I'm with you on this"):

1. Land the rule now, with format-neutral wording ("an industry-standard format the project settles by research"), without waiting for marshell#436's research.
2. `global/CLAUDE.md` gets a short `## DevOps manifest` section that binds every session. The lead-only steps go in the skill.
3. The lead's steps go in a new `skills/chief-of-staff/devops-manifest.md`, not in `roster-routing.md`, because the rule covers projects without a roster too.
4. `pre-merge-review` adds a finding for a feature change that leaves its manifest entry unchanged, only where the project has a manifest. The builder side stays in each project's own roster files.
5. `GLOSSARY.md` gets the term "DevOps manifest" (written by the lead, as `NO_BUILDER` routes the glossary).
6. claude-setup's own manifest is a separate issue, filed after this lands.

## The build

- skill-writer built it on `devops-manifest-246`, at `f5c2e8d`. It made two calls of its own, both accepted by the lead:
  - moving the entries on at slice end is a criterion on the slice's last ticket, not a commit after the merge;
  - the owner's answer to a manifest offer is filed, dated, in the project's wiki folder, so the offer is not repeated.
- The merger merged it as `0459ff7` (no conflicts; mod suites 119 pass). PR #247 was opened 2026-12-09.
- While this ran, the marshell lead was reviewing PR #245 (installer, claude.ai sync keys) in its own session; this session left that PR to it.
