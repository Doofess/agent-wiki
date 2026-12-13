---
id: 0060
name: a roster pin pulls a builder's ticket into another builder's area
opened: 2026-12-13
---

Related: [0006](0006-agent-text-copies-drift.md). Its attempt 2 (#103) added the pin behind this friction. The root cause here is different: the pin works, but meeting it takes a file outside the ticket's area. The lead had offered this as an attempt on 0006, then matched it here.

## Attempt 1 (2026-12-13, claude-setup)
- what: a code builder that adds a new Python test module in its ticket also adds that module's one line under its own agent file's `## Standing seams`, in the same ticket. `test_every_test_module_is_a_code_builders_seam` (`tests/test_roster.py`) still checks that every module is listed. Files: the four code builders' agent files and `CLAUDE.md`'s ticket routing as needed (skill-writer ticket).
- why: on 2026-12-13, #238's mod-dev added `tests/test_mod_glyphs.py`, because the mod harness cannot read source text. It then stopped at step 6 with the suite red on the roster pin, since `.claude/agents/` is skill-writer's. The lead added the line (`Doofess/claude-setup@35d5928`) and resumed the builder. Builder's friction line: "the roster test and my agent file both wall off the new test module from me".
- predicted: the next builder ticket that adds a Python test module finishes without stopping on the roster pin, with its own seam line in the same branch.
- accepted: by the owner, 2026-12-13 ("yes to all and go on", Q28).
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-13; #238.
- observed: due at the next builder ticket that adds a Python test module, once this lands.
- status: current
