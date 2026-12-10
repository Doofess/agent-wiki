---
id: 0048
name: a background command reports done while its child is still running
opened: 2026-12-10
---

On 2026-12-10 ([session 7](../marshell/2026-12-10-current-directory-implement-spec-7.md)), during #459's re-review, a background Bash task (`bfax2hofq`) was reported "completed (exit code 0)" while its `cargo-lock.mjs` wrapper (PID 27772) was still compiling. An agent that trusted the notice would read an unfinished log. The reviewer waited on the PID instead.

The wrapper is the project hook's route for every cargo command (`.claude/hooks/route-cargo.mjs`, `cargo-lock.mjs`, marshell). Not yet known: whether the wrapper detaches its child, or Claude Code's background task ends at the first process's exit. Related: [0031](0031-parallel-test-runs-starve-each-other.md), [0032](0032-cargo-killed-for-low-memory-under-the-lock.md).

The owner accepted opening this record on 2026-12-10. No change offered yet. The first step is a scout to find which side ends early.
