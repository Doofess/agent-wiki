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
