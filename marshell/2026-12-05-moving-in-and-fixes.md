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
- On 2026-12-05 the owner asked to remove the approve card: answering a CLI's permission prompt or question from Marshell's UI. Marshell keeps only the "Needs you" state and a notification, and the user answers in the CLI itself. The owner chose to fold this into the harness-removal slice (one grilling, one spec), because both touch the per-CLI hook and answer code. An Explore agent is mapping the approval feature for the grilling.
- On 2026-12-05 the owner reported a dogfood bug: Doctor sat on "Checking…". Diagnosis: no hang. Each run takes about 50 seconds (the usage scan), and the page starts a new run on every open and shows nothing until it ends. Filed as #309 (Config: show the last report while a check runs; Run again joins the current run) and #311 (Adapters: scan speed, with a read-only timing run against the real CLI folders allowed). #310 (Shell: a dev build doesn't register the `marshell:` link handler) ships with #221 and #307. `~/Marshell` stays shared between the dev and installed builds (owner, 2026-12-05).
- Owner's rulings, 2026-12-05 (dogfood):
  - The coloured selection bar stays only on the sidebar's selected terminal; elsewhere a selected item has the fill and a neutral cue (#313).
  - Resize dividers don't light up on hover or drag (#314 shell, #315 side pane). The sidebar edge has no resting line.
  - Markdown is coloured and styled in the source view and more colourful when rendered (#312).
  - #312 to #315 ship as one batch PR from `fix-ui-batch` (worktree `.claude/worktrees/ui-fixes`, merged at 91048fbc).
  - The built-in default folder becomes `C:\Marshell`. If it can't be made, Marshell asks the user to pick a folder, once. `~/Marshell` is left as it is (#316, shell).
  - The install stays per-user in `%LOCALAPPDATA%`.
- On 2026-12-05 the lead checked Claude Code's notification setting against the docs (claude-code-guide). The setting is `preferredNotifChannel`: `auto`, `terminal_bell`, `iterm2`, `kitty`, `ghostty`. On Windows it gives at most a bell, so Marshell gains nothing over its `Notification` hook banners.
- On 2026-12-05 a "UserPromptSubmit hook timed out after 30s" message in an omnichannel session came from omnichannel's vendored security-guidance prompt hook, which sets no timeout. Marshell's hook has 5 s. Filed as Doofess/omnichannel-platform#313.
- Order, 2026-12-05: every live check waits for #221. Until it lands, a dev build hands off to the installed app through the shared single-instance identifier.
- State at about 06:30 local on 2026-12-05:
  - **PR #308 (#305):** merged as b3b6123f after three pre-merge rounds; the round-3 leftovers are filed as #318. The installer dry run's smoke test hung once and passed on rerun; that is a new flake, noted on the PR.
  - **`fix-dev-isolation`** (worktree `.claude/worktrees/dev-isolation`) holds #221 (f446c162), #307 (f6b28433) and a merge of `main` (7b59398e); the uninstall fence (0ea1dcee) and #310 (47525d26) are being merged in. marshell-reviewer failed #307 with one Important finding: a junction or symlink gets around the fence. A fresh config-builder is fixing it.
  - Owner's ruling, 2026-12-05: a dev build honours the CLI home variables only when `MARSHELL_HOME` was set explicitly. Lead's ruling: with `MARSHELL_HOME` unset, a dev `marshell` CLI defaults to `~/.marshell-dev`.
  - **`fix-ui-batch`** (worktree `.claude/worktrees/ui-fixes`) at a7e2d8a7 holds #312-#317 and #316; every check passes. It waits for #221 before its live check.
  - **#309:** 0eb63c23 has the review fixes. The last item, the stale join, gets option (b): record each file's size and modified time when a run starts.
  - **#311:** 37006a83 is done: Claude Code's first full scan dropped from 62 s to 8-13 s. marshell-reviewer is reading it.
- Friction, 2026-12-05: an agent that stops with no changes loses its worktree (Claude Code cleans it up), so diagnose-then-resume and a stopped base step both lost theirs. The lead also cut `fix-dev-isolation` before #308 merged, so two builders' fast-forwards failed. Both are SIM candidates.
- **Later on 2026-12-05:**
  - **PR #321 (#311, the usage scan) merged** as cc9c6ac3, after four pre-merge rounds. The round-4 nits went to #319 by the owner's decision.
  - **PR #323** (#221, #307, #310, dev isolation) is open. Its live check passed: separate instance, `~/.marshell-dev`, Set up refused, link switch off, real config hashes unchanged.
  - **The owner ruled the dev fence becomes an allow-list.** Writes go only under scratch roots beside a scratch `MARSHELL_HOME`; everything else is refused. The reason: three review rounds in a row each found a new path spelling past the deny-list (a link, WSL `/mnt/c`, an admin share, a WSL automount root of `/`).
  - **#309 passed review** at 74778ec1, after the owner chose to keep the file stamps but skip WSL paths. It waits for #323, then a live check and a PR.
  - **#320 (blank lower rows after a maximize) was diagnosed** from the code alone. The likely cause is xterm's `windowsPty` being unset. It needs a live check.
  - **Filed:** #319 (#311's leftovers), #322 (dev-isolation leftovers), #324 (#309 stamp leftovers).
- **Lesson, 2026-12-05:** a write fence built as a deny-list of path spellings didn't converge on Windows. Next time, design a safety fence as an allow-list from the start. This is a SIM candidate, next to the guard-parser round budget.

## Later on 2026-12-05 (second lead session)

- **#323 merged** at Doofess/marshell@39dd89cc (#221, #307, #310). The owner's rulings:
  - the dev fence is an allow-list of scratch roots;
  - its refusal text is "A dev build only writes configs inside its scratch folders.";
  - the side pane's save stays outside the fence;
  - a dev build is in scratch mode only with `MARSHELL_LIVE_CHECK=1`, otherwise it uses `~/.marshell-dev` and writes nothing;
  - round 4's nits were filed (#322, items 1–15).

  Lesson: the first deny-list design needed three review rounds of new spellings, so a safety fence is designed as an allow-list from the start.
- **#309, the Doctor (PR #327).** The owner ruled **narrow stamps**: stamp only the config, MCP and instruction files the checks read, plus the skills and rules folders. A project opened, a plugin toggled or a CLI installed mid-run is a documented limit, which Run again picks up. Stamping every walked folder made a second run on any file edit.
- **#325 (PR #329).** Peek opens from the row's right-click menu ("Peek", hint Space) and Space, never on hover, in the terminal's font family at Peek's own size. A click outside only closes it; Esc returns to the terminal. P reaches Peek before Pause.
- **#306 (PR #328).** The critter's eyes are 2 cells tall. Crisp edges apply only at 20 px; smaller sizes are antialiased so cells don't vanish.
- **UI batch (PR #330, #312–#317).** The owner's rulings:
  - the launcher's active program gets a fill, not an underline;
  - History's prompt bars stay;
  - after a pick, focus moves on to Start or the prompt;
  - a `C:\Marshell` that Marshell creates is private to the user (owner-only ACL).
- **Filed:**
  - #333, "Marshell's Terminal": rename the shell panel, add a shell picker, and move it to the sessions list when a harness starts. It needs grilling.
  - #334, RAM. The 9.2 GB under the installed app was mostly tsc (5.6 GB) and rust-analyzer (1.9 GB), started by the lead's Claude Code session; Marshell itself used about 0.5 GB.
- **Disk.** C: filled up from about 60 agent worktrees, each with a `target` folder of up to 24 GB. On the owner's word they were removed, with their branches kept. Remove worktrees after each merge.
