# 2026-12-06 light mode, and the status bar as a mod

The user's request of 2026-12-06: light-mode support for `statusbar.py` and the session-cards mod, both as lightweight as possible (no shell slowdown, no RAM growth). It grew into porting the status bar into the mod. Starting state: `Doofess/claude-setup@c245c3e`.

## What research found (2026-12-06)

Sources: the scouts' notes [theme facts](../shared/notes/claude-code/2026-12-06-theme-light-mode-facts-2.1.337.md), [mod statusLine replacement](../shared/notes/claude-code/2026-12-06-mod-statusline-replacement-2.1.337.md), [Windows terminal signals](../shared/notes/windows/2026-12-06-light-mode-terminal-signals.md), plus two read-only audits (subagent reports in the lead's session, not kept as files; benchmark scripts in that session's scratchpad).

- **statusbar.py, as of `c245c3e`:** about 44 ms and 16.5 MiB peak per run, no subprocess, no network. On Windows the engine launches the statusLine through Git Bash (observed through a SessionStart stand-in, 2.1.337), measured at about 33 ms more per run. Nearly every colour is 24-bit tuned for dark and unreadable on white. It leaks `*.json.<pid>.tmp` files in `~/.claude/statusbar-overflow/` (5 found).
- **session-cards, as of `c245c3e`:** `promptTimes` (register.tsx 792-795) keeps every prompt's full text, never pruned. A scratch benchmark passed the engine's 4 MiB state cap at 500 prompts of 20 KB, after which every `prompt.submit` hook was skipped. It is the lead suspect for the 30 s `ui.render` skips and hooks-worker crashes ([2026-12-04 note](../shared/notes/claude-code/2026-12-04-session-cards-ui-render-30s-skip.md)). Also: three timers always running (about 3 dispatches a second idle), every Agent row redrawing each second while any agent runs, unpruned module maps. 93 mod tests passed.
- **Engine, 2.1.337:** the statusLine stdin carries no theme; `auto` resolves only in memory. Mods take theme-key colours that follow the theme. A mod's `StatusLine` render hook can draw the whole status area (up to 5 rows) with no statusLine command set. Effort and permission mode have no live reader for a mod. A plugin's `themes/` folder loads as `custom:<plugin>:<name>`; a custom theme has one fixed base (no `auto`). Whether `$.config.set` accepts a `custom:` theme is unprobed.
- **Marshell, as of `Doofess/marshell@ce8f5e40`:** terminal background light `#f6f5f3`, dark `#121212` (`src/features/terminal/palettes.ts`); it sets `COLORFGBG` and xterm.js answers OSC 11.

## The user's decisions (2026-12-06)

1. The status bar is rebuilt in TypeScript inside the session-cards plugin, as a second module beside the cards, sharing one in-memory layout (the overflow file goes). `statusbar.py` retires fully: its tests are ported, the installer removes the statusLine entry it owns and leaves another app's alone.
2. When another statusLine command is set, the mod's bar steps aside and shows that line untouched.
3. Effort's lag after `/effort` is accepted; the builder tries catching `/effort` and `/model` as they run and keeps it only if it works.
4. Light colours are Claude Code's own light-theme colours; the mod uses theme-key colours everywhere (the dark look may shift slightly).
5. Tool rows: icon and verb in the `permission` key, in both modes (blue-violet in light, lavender in dark); the detail stays `text`.
6. The template stops pinning a theme. The plugin ships `clear` (dark, user-message background `#121212`, Marshell's dark background, replacing `#0c0c0c`) and a new `clear-light` (base light, `#f6f5f3`). At session start the mod maps plain `light` to clear-light and plain `dark` to clear; if the engine refuses a `custom:` value, the installer does that mapping once per install.
7. Order: a first ticket ships the cards' fixes (prompt store, timers, redraws), their light colours and the violet tool verbs on their own; the port and the themes build on it.
8. Lightweight is guarded by deterministic bounded-state tests and before/after numbers in the PR, with no wall-clock assertions.
9. The roster's `statusbar-dev` retires with `statusbar.py` (11 agents to 10); the bar's code is `mod-dev`'s area.
10. The no-Nerd-Font switch (today `--labels`) reaches the mod as an env var the installer writes into the settings `env` block.

## The work (from 2026-12-06)

- The user agreed the plan of six tickets (T1 cards fixes; T2 the port; T3 plugin themes; T4 installer; T5 skills, agents, `CLAUDE.md`, roster; T6 docs) and chose to start T1 at once, then `/mattpocock-skills:grill-with-docs` (the ADR, glossary terms) and `/mattpocock-skills:to-spec` for T2 to T6.
- T1 is Doofess/claude-setup#231, integration branch `cards-light-perf` (cut from `c245c3e`), given to `mod-dev` on 2026-12-06.
- 2026-12-06, T1 built: worktree branch `worktree-agent-abd2d2253349b695a` at `0e6e6a6` (suites green; promptTimes 4,184,907 to 10,509 chars after 500 prompts of 20 KB; idle timer dispatches 181 to 1 a minute). The automated live check could not judge light mode (dark demo terminal, no tool calls); the check moved to the user's own light window through the dev-mods route. engine-scout found the cached session id stale after `/clear` and `/resume` (no `session.start`); fixed by reading it each draw. Not merged when the session handed off.
- 2026-12-06, the user's light-window check of T1 (`claude --settings` with `env.CLAUDE_CODE_PLUGIN_DIRS` pointed at the worktree's mod, `/theme` light, in Marshell): the user called it "a big fail". In the screenshot, tool rows show no violet verbs. Whether the worktree's copy loaded at all was not yet known; an engine-scout was sent to find out.
- 2026-12-06, the user's new requests from that check: the status bar's colours are too dark on light; the unfilled part of the context bar should be a slightly darker white than the terminal's own white. The user asked to explore a "gamma correction" way to keep colours the same on any light background (Marshell's #f6f5f3, pwsh's and other terminals' whites). Sent out the same day: an engine-scout (can a mod learn the terminal background RGB), a platform-scout (Windows light-scheme whites, querying OSC 11 without a TTY), and a colour-math research agent (OKLCH offsets vs gamma).
