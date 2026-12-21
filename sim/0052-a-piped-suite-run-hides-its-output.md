---
id: 0052
name: a piped suite run hides its output until it ends
opened: 2026-12-10
---

On 2026-12-10 #268's mod-dev ran `python tests/run.py` through `tail`; the run moved to the background at 180 s, and its output file stayed empty until it ended, so the builder waited blind.

## Attempt 1 (2026-12-10, claude-setup)
- what: each claude-setup builder file's whole-suite step runs `python tests/run.py` unpiped (the runner ends with its counts line); the merger's and test-runner's too if they run it. Doofess/claude-setup#278, skill-writer.
- why: the 2026-12-10 event above.
- predicted: no builder report after #278 lands names a suite run whose output stayed empty.
- accepted: by the owner, 2026-12-10 (retro, "the recommended on all these points").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-10 retro of the #259/#250 session; Doofess/claude-setup#278.
- landed: 2026-12-10, `Doofess/claude-setup@ca2c1a6` (PR #280, four review rounds; rounds 1 to 3 fixed two stale manifest entries, an unguarded branch delete and a resume that could reach the base reset); `install.ps1` ran from main the same day.
- observed: 2026-12-20, not as predicted (lead `claude-setup-lead-c22a`): #435's builder and the merger of `tall-435` each piped a whole-suite run through `tail -15`, which cut the failing test's name from a one-off failure (1625 tests, `failures=1`), green on rerun; the test is still unknown. The instruction alone did not stop the pipe; attempt 3 makes the runner's output survive it.
- status: current

Found the same day, before the landing: `tests/run.py` prints its whole report only at the end (`Doofess/claude-setup@ca2c1a6`, `tests/run.py` around line 172), so an unpiped run's output file also stays empty while it runs (#278's builder saw it). The pipe was not the cause; a runner progress line is offered to the owner as the next attempt.

## Attempt 2 (2026-12-10, claude-setup)
- what: `tests/run.py` writes a flushed progress line to stderr as each unit finishes; the report and counts line stay last. Doofess/claude-setup#281, skill-writer. Attempt 1's unpiped note stays: a pipe through `tail` would hide these lines again.
- why: the corrected cause above: the runner printed nothing until it ended.
- predicted: the next builder or merger whose whole-suite run moves to the background reads progress from its output file before the run ends, and no report names an empty output file.
- accepted: by the owner, 2026-12-10 ("recommended on all").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-10; Doofess/claude-setup#281.
- landed: 2026-12-10, `Doofess/claude-setup@f9320bc` (PR #283, two review rounds: round 1 made the line throttle-proof under load in tests); `install.ps1` ran from main the same day.
- observed: due at the next whole-suite run that moves to the background, once #281 lands.
- status: current

## Attempt 3 (2026-12-20, claude-setup)
- what: `tests/run.py` ends its output with the id of each failing or erroring test, after unittest's counts line, so a run cut to its last lines by `tail` still names them. Skill-writer ticket, Doofess/claude-setup#461.
- why: attempt 1's observation above: on 2026-12-20 two agents piped through `tail -15` despite the unpiped instruction, and a one-off failure's name was lost twice; unittest prints each failure's name before the counts.
- predicted: the next report of a red whole-suite run, piped or not, names the failing test.
- accepted: by the owner, 2026-12-20 ("yes please").
- provenance: claude-setup, lead session `claude-setup-lead-c22a` (Opus 5.5), 2026-12-20.
- landed: 2026-12-20, `Doofess/claude-setup@c7dd258` (PR #462, one review round: it also names an unexpected success, counts tests not run, and falls back to unittest's own text where a private class is missing); the six agent files' suite note says so; `install.ps1` ran from main the same day.
- observed: 2026-12-21, held: each red whole-suite run reported that day named its failing test (#470's installer-dev: two `CaptureScriptTest` cases; #490's docs-writer: `test_a_wait_file_with_a_path_or_capitals_is_one_in_both_languages`; #487's skill-writer: `CaptureScriptTest.test_a_burst_saves_its_frames_in_order_the_interval_apart_then_stops_the_demo`), each a load flake that passed alone.
- status: current
