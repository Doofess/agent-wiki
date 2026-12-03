---
id: 0015
name: the plan chain does not route work to the roster
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: one ticket for skill-writer, Doofess/claude-setup#120, on integration branch `plans-roster-routing`:
  - a `### Ticket routing` subsection in claude-setup's `CLAUDE.md` `## Agent skills` block: one builder area per ticket, pointing at the roster table; the area in the title; a slice that crosses areas becomes one ticket per area, joined by blocking edges;
  - chief-of-staff's Large work: the lead holds to-tickets' breakdown to the routing rule, routes each ticket to its area's builder, and splits implement-spec's review fixes (its step 7) per area.
  
  The global Plans line from the same review is filed under [sim 0003](0003-lead-spawns-too-few-agents.md), attempt 2.
- why: on 2026-11-30 the user asked whether the way plans are written fits the roster. The lead read Matt's `to-tickets` and `implement-spec` (mattpocock-skills 1.3.1) against the roster (as of Doofess/claude-setup@16a95f3):
  - to-tickets cuts vertical slices "through every layer" and bans file paths, so its tickets name no builder;
  - the builders are scoped by file area, one ticket per spawn, and stop at a seam outside their standing seams;
  - implement-spec step 7 sends every review finding to one implementer.

  The three setup-review rounds fit the roster only because the lead wrote their tickets by hand (#88 to #117), one area per ticket. implement-spec has never run with the roster ([sim 0001](0001-bare-skill-name-runs-the-builtin.md) and [sim 0004](0004-agent-worktree-starts-on-main.md) still wait on it).
- predicted: at the first implement-spec run under a roster:
  - every ticket to-tickets publishes names one builder area in its title;
  - no builder stops on a seam outside its area;
  - review fixes go out as one builder per area;
  - the lead dispatches each ticket without asking which builder takes it.
- accepted: yes, by the user, 2026-11-30 ("yes", to filing the ticket).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@16a95f3, #120. The findings were sent the same day to the lead session running the marshell rollout ([marshell rollout](../marshell/2026-11-30-agent-workflow-rollout.md)).
- outcome (2026-11-30): merged as Doofess/claude-setup@64d5464 (PR #121) after three `/code-review high` rounds. Review moved the change from the first plan:
  - the lead's steps went to a new `skills/chief-of-staff/roster-routing.md`, because `SKILL.md` hit its 7168-byte budget;
  - the end-to-end check became an acceptance criterion of the last per-area ticket, not a ticket that crosses areas;
  - files no builder owns follow `NO_BUILDER`;
  - the block is accepted from `AGENTS.md` too.
  The user chose to merge at round 3 and file its valid findings as #122 (the live-check route, codebase research, a global fallback, the plan lines' order and attribution). The marshell lead session was sent the findings and the merged text the same day.
- observed: 2026-12-01, held in marshell's #266 run ([the round's page](../marshell/2026-12-01-setup-review-round-1.md)):
  - every ticket named one area in its title, and the lead dispatched each to that builder without asking;
  - no builder stopped on a seam outside its area;
  - the end review's and the pre-merge rounds' fixes went to each ticket's own builder, resumed with SendMessage, one per area.
- status: current
- related (2026-11-30, from the marshell lead): of marshell's 150 merged PRs, 90 touch both the frontend and crates/core. It will likely draw builder areas by product area, not by layer, so most vertical slices stay in one area and few need the per-area split. The user had not yet ruled on this. See [marshell rollout](../marshell/2026-11-30-agent-workflow-rollout.md).

## Attempt 2 (2026-12-01, omnichannel-platform)
- what: `CLAUDE.md`'s `### Ticket routing` (#261, merged ca3bd06a): one builder's area per ticket, named under the ticket's `## Area`; a vertical ticket splits at most in two, `server` first and then `clients`, linked by "blocked by"; the areas are the area hook's (`.claude/hooks/agent-areas.mjs`). Steps come from claude-setup's `roster-routing.md` (attempt 1).
- why: matches the record: Matt's `to-tickets` cuts vertical slices and names no builder. Grilling round 1 chose clients plus server (by layer) over marshell's product areas: 120 of 189 merged PRs cross areas, 75 of them Android plus desktop, and the OpenAPI contract is the seam both apps use.
- predicted: at the first implement-spec run under the roster, every ticket names one area, no builder stops on a seam outside its area, review fixes go out per area, and the lead dispatches without asking who takes it.
- accepted: the user, 2026-12-01 (grilling round 1: "Builders: clients + server", the lead's recommended option).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #261 (merged ca3bd06a).
- observed: partly (2026-12-01, #251's own run): the thirteen tickets #252 to #264 each stayed in one area and the lead routed each without asking. No clients or server vertical ticket has run yet: the server-then-clients split is due at the first slice's implement-spec run (slice 1, #242).
- status: revised (attempt 3, 2026-12-01)

## Attempt 3 (2026-12-01, omnichannel-platform)
- what: the 11-agent roster. `clients` and `server` retire, and four builders split the work by language:
  - `database`: `supabase/` and `tests/integration/`;
  - `api`: `apps/api` and the booking-domain, api-contract, api-client, member-import and branch-setup packages; it runs the OpenAPI generators;
  - `windows`: `apps/desktop`, `packages/client-core` and `packages/strings`; it runs `strings:kotlin`;
  - `android`: `apps/android`, except the generated files.

  In Ticket routing, a vertical feature splits into at most four tickets, database → api → windows → android, joined by "blocked by". A D431 pair is two tickets, the Windows one first. Built as #267 (merged d1bad0f5) and #268 (merged eebfa21d). This replaces attempt 2's two-way split.
- why: the user's own decision on 2026-12-01, not a friction offer: "lets go with 11 in the roster and devide windows and android for example cause i don't want to load both typescript lsp and kotlin lsp at the same time". It is recorded here because it changes this record's routing ([the rollout page](../omnichannel-platform/2026-12-01-agent-workflow-rollout.md), "The 11-agent roster").
- predicted: at slice 1's implement-spec run (#242), every ticket names one of the four areas. A vertical feature runs database → api → windows → android with no builder stopping on a seam outside its area, and the lead dispatches each ticket without asking.
- accepted: the user, 2026-12-01 (the amendment comment on #251; each detail was the lead's recommended option).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #267 (merged d1bad0f5), #268 (merged eebfa21d).
- observed: partly (2026-12-01). #269's live proof showed each new builder allowed inside its area and refused outside it: `android` on `packages/strings/` and the generated `Generated.kt`, `api` on `supabase/`, `database` on `apps/api/`. The routing itself is due at slice 1's run (#242).
- status: current

---
