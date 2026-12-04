# 2026-12-04 slice 6aa-2: unread terminals

The road map's first slice (Doofess/marshell#237, under #236). Its decisions are the user's two rounds of 2026-11-29, in `docs/PLAN.md` §9 "Slice 6aa-2 decisions" (on `main` as of Doofess/marshell@f81229f3, at line 2593). The plan file that block names was never written; the spec replaces it. Earlier history: [2026-11 slices 8a, 6z and 6aa-1](2026-11-slices-8a-6z-6aa.md).

## Start (2026-12-04)
- After #277 merged ([setup-review round 1](2026-12-01-setup-review-round-1.md)), the user chose 6aa-2 over #283, #221 and flake #282.
- With the user's OK, the lead removed #277's worktree `agent-abfa30dd8b3bf2d2e` and its branch (merged at 52f470a7). Its leftover `node_modules` folder needed `rmdir /s /q` with the `\\?\` prefix, as on 2026-12-01.
- #237's body says the decisions "sit on branch `agent-rollout` until that merges". As of f81229f3 they are on `main`.
- Before the grilling, three read-only Explore agents mapped the code the decisions touch: core turns and `UiView`, the sidebar, rail and palette, and what counts as on screen.
