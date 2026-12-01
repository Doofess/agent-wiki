---
id: 0001
name: a bare skill name runs Claude Code's built-in, not the plugin's
opened: 2026-11-29
---

## Attempt 1 (2026-11-29)
- what: global rule in `global/CLAUDE.md`: inside Matt Pocock's skills, "code-review" means `/mattpocock-skills:code-review`. `pre-merge-review` keeps Claude Code's `/code-review high`.
- why: a probe plugin with its own `code-review` skill, beside Claude Code's, showed that a bare `Skill("code-review")` ran Claude Code's (2.1.332). Matt's `implement` and `implement-spec` call a bare "code-review", so his loop would silently get the wrong review. `skillOverrides` "off" hides only the built-in.
- predicted: Matt's loop runs his two-axis review (standards plus spec); merges still get Claude Code's correctness review.
- accepted: yes, by the user, 2026-11-29 ("Both, each where best").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@6173f7e (T1, #76).
- observed: due at the first implement-spec run under the installed rules (review round 5).
- status: current

## Attempt 2 (2026-11-30)
- what: the lead skill itself names Matt's review bare ("`tdd`, `code-review`, ..." in chief-of-staff's procedures). Write `mattpocock-skills:code-review` there (#103, skill-writer).
- why: setup-review round 2's Matt Pocock workflow fidelity factor. Attempt 1's rule covers names used inside his skills only, so a lead following its own skill's line would load the built-in review.
- predicted: setup-review round 3 finds no bare `code-review` meant as Matt's in the global rules, the lead skill or the roster.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 2's findings as in round 1).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@460929f.
- observed: due at the next setup-review of claude-setup. Its event, setup-review round 3 (2026-11-30), ran, but the round-3 page did not record this check.
- status: current
