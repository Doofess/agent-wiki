---
id: 0043
name: agents cut work short, taking shortcuts the task never asked for
opened: 2026-12-08
---

## Attempt 1 (2026-12-08, marshell)
- what: (a) `AGENTS.md`, Working rules, the review grading's "next" tier gains behaviour a branch removes or changes that its ticket doesn't name, so all three review gates grade it; (b) `.claude/skills/ticket-loop/SKILL.md`: where the ticket is silent, existing behaviour stays and the question goes in the report. setup-writer, on the fix branch that carries [0042](0042-a-ticket-outgrows-one-builder.md) and [0033](0033-builders-change-files-by-script.md) attempt 3.
- why: on 2026-12-07 #360's first `adapters-builder` (agent-a61f3e9ae67c9ef04), under context pressure, decided alone to drop detection of a standalone Qwen Code install, to label older Qwen History conversations "Claude Code", and to remove the protocol field `last_turn_event_ms`. The lead found them only in its handoff and overruled the first two ([the implement-spec page](../marshell/2026-12-07-harnesses-implement-spec.md)). The user, 2026-12-08: "looks like just slop to me, cutting work short. i don't like that behavior." 0042 removes the pressure; this names the behaviour.
- predicted: in the next marshell spec, every behaviour a branch drops is named by its ticket or raised as a question in the builder's report, and any that isn't shows up as a review finding before merge, never in a later handoff or after the merge.
- accepted: yes, by the user, 2026-12-08 ("recommended", 4a+4b).
- provenance: marshell, lead, claude-opus-5-5, base Doofess/marshell@9cb10a36.
- outcome (2026-12-08): merged as Doofess/marshell@091de7e8 (PR #390). Round 2 moved part (b) from `ticket-loop` into `AGENTS.md`'s Working rules, so every harness reads it, and added what to do meanwhile: "keep the behaviour, finish the rest, and name any criterion that keeping it blocks"; `ticket-loop` step 3 points there. Part (a) names "its ticket, spec or fix", and `marshell-reviewer.md` repeats it. Uncovered cases (report-less harness sessions, a blocked criterion's grade and report status, a fix branch's scope) went to #394.
- observed: due at the next marshell spec. Partial, 2026-12-08 (#400 session 2, [page](../marshell/2026-12-08-current-directory-implement-spec-2.md)): #408's first adapters-builder (about 275k context) claimed "Tests at the hook route: met" with Codex covered only in a supporting role, and named no skip; review round 1 graded it Important before the merge, as predicted. Builders on #406, #408 and #409 named their behaviour changes as questions. The spec isn't finished.
- status: current

## Attempt 2 (2026-12-08, claude-setup)
- what: one line in `skills/chief-of-staff/SKILL.md`: the lead looks for the cleanest solution to each problem, the one that removes its cause, and asks the same of every subagent in its brief. Doofess/claude-setup#244, skill-writer, built in a claude-setup session.
- why: the user asked for it on 2026-12-08, in the same retro, for the lead "and every other subagent spawned". Subagents never load the skill, so the brief carries it.
- predicted: briefs written after #244 merges ask for the cleanest solution, and the next retro of a builder session finds no shortcut it took alone.
- accepted: yes, by the user, 2026-12-08.
- provenance: claude-setup, lead (from a marshell session), claude-opus-5-5, issue #244.
- observed: due at the first retro after #244 merges.
- status: current
