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
- observed: due after the next three builder sessions that run the whole suite, once #278 lands.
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
