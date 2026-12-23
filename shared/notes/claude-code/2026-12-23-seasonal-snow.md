# The seasonal falling snow: what draws it, how to start without it

Claude Code 2.1.357, Windows, 2026-12-23. Binary: `~/.local/bin/claude.exe` (offsets are byte offsets in it).
"Observed" = a probe ran; "read" = text only.

## What decides that it draws

- **A server feature flag, `tengu_mellow_spindle`** (read; name at 107941783). It is cached in `~/.claude.json` under `cachedGrowthBookFeatures`. The value cached on this PC today:
  - `from` 2026-12-22T18:00:00Z, `to` 2026-12-30T17:00:00Z
  - `seconds` 60, `idleSeconds` 0, `clearsOnTyping` true, `frameMs` 160, four flake layers, `exit` {ms 350, thins}
  - `command`: name `snow`, hint `/snow to turn off`, off text `Snow is off. Run /snow to turn it back on.`
- The season's end is the flag's `to`, not something in the binary. The server can change it.
- A logged-out scratch config fetched the flag as `{}` (observed), so it is targeted. No login, no snow.
- Renderer: the lead saw none in the classic renderer (their pictures). Not proven from the binary.
- Print mode registers no `/snow` command, even with the flag value seeded (observed: absent from `slash_commands`).
- `seconds: 60` and `clearsOnTyping` suggest a 60 s burst that a keypress clears (read from the flag; behaviour unproven).
- Terminal, first-run state, reduced motion, screen reader, NO_COLOR, `CLAUDE_CODE_OVERRIDE_DATE` (105519521): whether any gates the snow is unknown.
- The `/letter` "You've got mail" line is a separate flag, `tengu_tingly_lemon`, until 2027-01-03T16:00-08:00 (read).

## What `/snow` stores

Not proven. Read: command-name list entry `mellow-spindle` (105631420); identifiers `isSpindleOff`, `startsOff` (105777651). No `spindle`/`snow` settings key or env variable found. This PC's `~/.claude.json` has no such key (owner's `seenNotifications` holds `vivid-sundae:holiday-2026`, the letter's, and nothing for the snow). Guess, untested: a global per-user key in `~/.claude.json`, or memory only.
Searched: binary for `snow`, `spindle`, `mellowSpindle`, `SpindleOff`, `CLAUDE_*(SNOW|SPINDLE|SEASON|HOLIDAY|MOTION)*`; env-vars doc (first half); web search (no mention); local changelog cache.

## Turning it off at start

1. **`CLAUDE_CODE_DISABLE_FEATURE_FLAGS=1` in the `--settings` `env`** (documented; 105495338).
   - Observed (print mode, scratch config seeded with 1977 cached flags): with it, the cached values are not read (tools 25 -> 23, commands 49 -> 45, skills 18 -> 17; lost PowerShell, PushNotification, claude-approvals, advisor, import, skill-doctor). The seeded cache stayed in the file.
   - Observed: a `--plugin-dir` copy of better-tui still loads its hooks module.
   - Inferred, not seen: no flag read, so no snow and no letter line.
   - Cost: every other flag goes to its default too, so the demo may differ from a user's session (PowerShell tool gone; renderer default unchecked, `tui: "fullscreen"` in the owner's settings should hold it).
2. `CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN=1` (documented: classic renderer). Changes what the picture shows.
3. `prefersReducedMotion: true` in the settings file: unproven for the snow; would also still the animations a burst captures.
4. Not usable: `CLAUDE_INTERNAL_FC_OVERRIDES` (105466965) with `CLAUDE_CODE_EVAL_ALLOW_FLAG_OVERRIDES=1`. Observed: overriding every true flag to false changed nothing, via settings env and via process env.
5. No `claude` flag or settings key for the snow itself was found.

## What capture.ps1 can carry

- Its settings file's `env` (`Set-DemoEnv`, around lines 718-745) carries option 1 or 2. Lines 713-714 strip `CLAUDE_CODE_*` from the process env, so it must go in the settings env, under a new switch. `-Flags` cannot carry an env variable.
- No switch today does it (`-NoColor` is unproven against snow).
- Cheap check without a change: `-Wait 60` is borderline, as the burst is 60 s from about session start.

## Probe method

Scratch `CLAUDE_CONFIG_DIR`, fake API key, dead `ANTHROPIC_BASE_URL`, `claude -p`, init message compared. No real-config probe, no demo window. A TUI probe would need a folder trusted in the scratch config, which a scout does not do. `CLAUDE_CODE_GB_BASE_URL` pointed at a dead port did not stop the flag fetch.
