# 2026-12-05 Moving into Marshell, and three fix branches

The session after slice 6aa-2 (Doofess/marshell@e19d3a24 on `main`). The owner's moving-in decisions and the bad first installer are in [CLI support direction](2026-12-04-cli-support-direction.md) ("Moving in").

## What happened (2026-12-05)
- The owner installed Marshell from a release-config build of e19d3a24 and finished onboarding. Set up ran for Claude Code, Codex CLI and Antigravity only.
- The owner ruled on #221: a dev build gets its own identifier and, with `MARSHELL_HOME` unset, defaults to `~/.marshell-dev` (comment on #221).
- Filed: #305 (`pnpm build:installer`, owner-approved release change) and #306 (Claude Code's mark becomes a pixel critter that walks while Working; the owner chose the walk and "everywhere").
- The owner's reference image for #306 was copied to the old session's scratchpad: `C:\Users\HOMEOF~1\AppData\Local\Temp\claude\s\549592670256\scratchpad\claude-critter.png`. The ticket body holds its pixel measurements.

## Handoff to a fresh session (2026-12-05)
All three are standalone fix branches from `main` at e19d3a24, each to ship by `marshell-ship` as its own PR. Agents can't push: the lead pushes.

- **#305**, branch `worktree-agent-a9a294728a7a205ca`, worktree `.claude/worktrees/agent-a9a294728a7a205ca`, head f09a101d: 3199df79 (release-builder: script, `docs/RELEASING.md`, `scripts/release/workflow.test.ts`) and f09a101d (setup-writer: `route-cargo.mjs` routes `build:installer` through the cargo lock). The earlier release-only worktree `agent-a9ed1c92534e5404c` (3199df79) is superseded by it.
  - marshell-ship step 1 so far on f09a101d: `pnpm install --frozen-lockfile` ok, `pnpm fetch:conpty` ok, `cargo fmt --all --check` clean, `cargo clippy` clean. Still to run: `cargo test --workspace -j 4` (it was running at the handoff), `pnpm check:generated`, `pnpm test`, `pnpm test:claude`, `pnpm build`, `pnpm tauri build --no-bundle`.
  - It changes `route-cargo.mjs`, so its pre-merge review keeps marshell-ship's guard-parser round budget.
  - Live check: none needed (the build command was proved by hand on 2026-12-05).
- **#221**, core-builder, branch `worktree-agent-a4c84e93bf3e1f8b8`, worktree `.claude/worktrees/agent-a4c84e93bf3e1f8b8`. Uncommitted at the handoff; the builder was asked to commit (WIP if unfinished). High risk: `marshell-reviewer` reads it before the PR. Needs a live check: the installed Marshell and a dev run side by side, neither handing off. That check shares the owner's desktop, so it runs with the owner.
- **#306**, shell-builder, branch `worktree-agent-a2bf75b54fd40aba4`, worktree `.claude/worktrees/agent-a2bf75b54fd40aba4`. Uncommitted at the handoff; the builder was asked to commit (WIP if unfinished). Needs a live check: the mark at 16 px and in forced colors.
- **Next for the owner:** the harness-removal slice's grilling, the first session inside the installed Marshell (`/mattpocock-skills:grill-with-docs`; maps and questions in [CLI support direction](2026-12-04-cli-support-direction.md)).
- **SIM:** no due check's event happened in this session.
