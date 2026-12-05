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
  - marshell-ship step 1 so far on f09a101d: `pnpm install --frozen-lockfile` ok, `pnpm fetch:conpty` ok, `cargo fmt --all --check` clean, `cargo clippy` clean, `cargo test --workspace -j 4` exit 0 (the test runner's sum of the per-binary lines: 4989 passed, 0 failed, 7 ignored). Still to run: `pnpm check:generated`, `pnpm test`, `pnpm test:claude`, `pnpm build`, `pnpm tauri build --no-bundle`.
  - It changes `route-cargo.mjs`, so its pre-merge review keeps marshell-ship's guard-parser round budget.
  - Live check: none needed (the build command was proved by hand on 2026-12-05).
- **#221**, core-builder, branch `worktree-agent-a4c84e93bf3e1f8b8`, worktree `.claude/worktrees/agent-a4c84e93bf3e1f8b8`, head d9d73ca7, a WIP commit touching `crates/protocol/src/brand.rs`, `crates/core/src/paths.rs` and `src-tauri/src/main.rs`.
  - Seam (builder's report): a debug build's `context()` sets the identifier to `dev.marshell.app.dev` at start, so no config file, script or `package.json` changed; `main()` sets `MARSHELL_HOME` to `~/.marshell-dev` when it is unset or empty, before anything runs, so children inherit it. New tests failed first, then passed: `cargo test -p marshell-core -j 4 --lib paths::` (5 passed), `cargo test -p marshell-app -j 4 a_dev_build` (1 passed), `cargo test -p marshell-protocol -j 4` (336 passed).
  - Still to do: the full core and app crate tests, clippy, `pnpm check:generated`, `pnpm test scripts/release/hooks.test.ts`, a normal commit in place of the WIP, then merge `main` in. Resume a fresh core-builder with this branch, or the old one by SendMessage if the session still has it.
  - **Open question for the owner:** a dev build that runs Set up still writes the real CLI configs (`~/.claude/settings.json` and the others, unless `MARSHELL_CLAUDE_SETTINGS` and the CLI homes are set), pointing the hooks at the dev bridge and overwriting the installed app's hooks. Should a dev build also default those to scratch, or refuse such writes? Ask before #221 ships.
  - High risk: `marshell-reviewer` reads it before the PR. Needs a live check: the installed Marshell and a dev run side by side, neither handing off. That check shares the owner's desktop, so it runs with the owner.
- **#306**, shell-builder, branch `worktree-agent-a2bf75b54fd40aba4`, worktree `.claude/worktrees/agent-a2bf75b54fd40aba4`, head 362618b3, one commit touching seven files (AgentMark, `motion.css`, `docs/PLAN.md` 197, `critterWalk.test.tsx` replacing `breathingLayers.test.tsx`). Builder's report: `pnpm test` 8746/8746, `pnpm build` ok, the walk test failed first. The mark keeps the `--brand-claude-mark` token (the AgentMark tests forbid literal colours). Next: the live check (the mark at 16 px and in forced colors), then marshell-ship.
- **Next for the owner:** the harness-removal slice's grilling, the first session inside the installed Marshell (`/mattpocock-skills:grill-with-docs`; maps and questions in [CLI support direction](2026-12-04-cli-support-direction.md)).
- **SIM:** no due check's event happened in this session.

## Next session (2026-12-05, inside the installed Marshell)
- The owner answered #221's open question: a dev build refuses to write the real CLI configs, and the UI says why (ruling comment on #221). Filed as #307 (config-builder, high risk, blocked by #221), to ship in one PR with #221. Reason: after #221, every plain dev run starts on a fresh `~/.marshell-dev` and goes through onboarding.
- As of Doofess/marshell@e19d3a24, `src-tauri/src/main.rs` registers `tauri_plugin_single_instance` with the shared identifier. A live check on a branch without #221 therefore hands off to the installed Marshell, so #306's live check waits for #221.
- A fresh core-builder took #221 from d9d73ca7 in a new worktree. A test-runner is running #305's remaining marshell-ship checks on f09a101d.
