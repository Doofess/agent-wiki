---
id: 0020
name: a test that reads PowerShell's output flakes under the parallel suite runner
opened: 2026-12-01
---

## Attempt 1 (2026-12-01)
- what: one ticket for installer-dev, Doofess/claude-setup#141. Find why `tests/test_install.py`'s `NewPcTest_pwsh.test_a_settings_file_reads_as_ok` (through `run_fn`, ~3337) loses or garbles pwsh's stdout when the whole suite runs through `tests/run.py`'s worker pool, then fix the cause: the test's subprocess handling, its encoding, or how the pool runs pwsh. A retry around the test is ruled out.
- why: on 2026-12-01 the test failed in three whole-suite runs, each time differently: a `UnicodeDecodeError` on pwsh output twice (#138's builder), and a `TypeError` from `r.stdout` being None once (#138's merger). It passed alone (3 of 3), in a `test_install`-only run, and on every rerun. It cost #138's builder about 10 minutes of reruns, and the merger pushed on a rerun against its brief. A `BrokenProcessPool` worker crash (`tests/run.py:155`) the same day, and #130's builder's unnamed one-off failure, may share the cause. Not matched to [sim 0008](0008-whole-suite-too-slow-for-ticket-loop.md): that root cause is the suite's speed, and this one is its reliability.
- predicted: due at the whole-suite runs of the PR that fixes it and of the next PR after it. Across those builders' and mergers' runs, no failure of `NewPcTest_pwsh` and no `BrokenProcessPool`. The fix names the cause it found.
- accepted: yes, by the user, 2026-12-01 ("yes go on").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@0c20431.
- observed: 2026-12-01, held (found by the 2026-12-08 sweep). The fix (#141, PR #142, 8791be8) names the cause: every pwsh shared the runner's console, so a test that set code page 437 or 850 made the pwsh beside it write non-UTF-8 bytes. Once the fix was in, the whole-suite runs of #142's merger (1001 OK) and of the next PR #146's builders show no `NewPcTest_pwsh` failure and no `BrokenProcessPool` (`C--dev-claude-setup\a292abff` subagents). #140's builder hit the flake once, before the fix reached its branch.
- status: current
