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
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@16a95f3, #120. The findings were sent the same day to the lead session running the marshell rollout ([marshell rollout](../../marshell/2026-11-30-agent-workflow-rollout.md)).
- outcome (2026-11-30): merged as Doofess/claude-setup@64d5464 (PR #121) after three `/code-review high` rounds. Review moved the change from the first plan:
  - the lead's steps went to a new `skills/chief-of-staff/roster-routing.md`, because `SKILL.md` hit its 7168-byte budget;
  - the end-to-end check became an acceptance criterion of the last per-area ticket, not a ticket that crosses areas;
  - files no builder owns follow `NO_BUILDER`;
  - the block is accepted from `AGENTS.md` too.
  The user chose to merge at round 3 and file its valid findings as #122 (the live-check route, codebase research, a global fallback, the plan lines' order and attribution). The marshell lead session was sent the findings and the merged text the same day.
- observed: due at the first implement-spec run (marshell's reworked roadmap or claude-setup's next spec).
- status: current
- related (2026-11-30, from the marshell lead): of marshell's 150 merged PRs, 90 touch both the frontend and crates/core. It will likely draw builder areas by product area, not by layer, so most vertical slices stay in one area and few need the per-area split. The user had not yet ruled on this. See [marshell rollout](../../marshell/2026-11-30-agent-workflow-rollout.md).
