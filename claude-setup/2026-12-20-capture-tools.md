# Capture tools for live checks (#430, #431), 2026-12-19 to 2026-12-20

Part of [SIM 0062](../sim/0062-live-checks-lack-the-capture-options-they-need.md) attempt 2; ran beside spec #409 ([page](2026-12-18-better-tui-bundled-font.md)).

- 2026-12-20: PR #439 (#430 `-Tools -Shell`, #431 `-Background d0d0d0`) merged at `Doofess/claude-setup@5234b97` after one review round (built-in 2, Standards 5 plus smells, Spec 4 gaps; 15 fixed, 2 not changed, the settings-edit restructure left to #440); `install.ps1` from main passed every check.
- 2026-12-20: after the merge, five orphaned `machine_lock.py` test holders (one per whole-suite run during the fixes) kept the `capture-tools` and #431 worktrees busy; the lead ended them by writing their release files (no kill). Filed as #441 (ready-for-agent), a skill-writer on the `lock-leak` integration branch.
- 2026-12-20: live checks of `-Shell` (in a main session and a subagent) and of a #d0d0d0 capture sent to live-checker.
- Left: #433 (a background shell for the pill), #434 (`-Theme` takes a plugin theme), #435 (captures past 68 rows), #440 (restructure).
