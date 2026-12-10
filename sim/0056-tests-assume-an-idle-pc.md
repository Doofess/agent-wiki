---
id: 0056
name: tests assume an idle PC, and each builder re-judges their failures
opened: 2026-12-11
---

On 2026-12-10 (session 7), after #438 fixed six load-flaky tests, builders hit at least five more (two in `doctor_api`, `foreground_chain_names_the_running_child`, two in `launched_harness`), each costing a full-suite rerun to judge. Related: [[0031-parallel-test-runs-starve-each-other]].

## Attempt 1 (2026-12-11, marshell)
- what: a list of known flaky tests with their issues, a rerun-alone step that names a listed flake, and a core ticket fixing the new ones. Doofess/marshell#483, after #400.
- why: the event above.
- predicted: builder reports name listed flakes by issue instead of rerunning the full suite; the listed tests stop failing once their ticket merges.
- accepted: by the owner, 2026-12-11 ("recommended", at the retro of #400 session 7).
- provenance: marshell, lead session 7 of #400, Opus 5.5, `/mattpocock-skills:retro`.
- observed: due at the first three builder reports after #483 lands.
- status: current
