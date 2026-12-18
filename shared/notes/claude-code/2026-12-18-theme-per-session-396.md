# Per-session drawn theme: config.set, session-only routes, theme "auto" (#396)

Engine 2.1.352, 2026-12-18. Marks: **proven** = probe ran; **read** = d.ts or binary text; **not found**.
Probes in scratchpad `...\scratchpad\f202\` (mods `wp/`, `tp/`, `obs/`, `writer/`; logs `wp.log`, `tp.log`; PNGs). Lead name `claude-setup-lead-f202-scout`. Real `~/.claude/settings.json` sha256 `7CFAAF54...DB2D` before and after all probes (unchanged).

## 1. `$.config.set({ key: 'theme', value: 'custom:better-tui-light' })`
- **proven** (`-p`, scratch `CLAUDE_CONFIG_DIR`, `wp.log`): it is DENIED: `{"deny":"takes one of: auto, dark, light, light-daltonized, dark-daltonized, light-ansi, dark-ansi"}`. The theme row is `{"kind":"choice","options":["auto","dark","light","light-daltonized","dark-daltonized","light-ansi","dark-ansi"],...}`; no `custom:` names. Same row `options` in an interactive session on the real config (read-only `config.list`, `tp.log`), so the custom-theme refusal is not a `-p` artefact. The picker (/theme) lists custom themes (seen in the onboarding screenshot), but `config.set` cannot take one.
- **proven**: with a built-in value (`light`) `config.set` resolves `{"value":"light"}`, and writes the USER settings file (`$CLAUDE_CONFIG_DIR/settings.json` went `{ "theme": "dark" }` -> `{\n  "theme": "light"\n}`); `config.list` row followed at once. No `<cwd>/.claude/settings.local.json` was created (cwd had no `.claude/`). So: user file, not local, not "none".
- **not proven**: whether the running interactive session redraws at once, and whether a second open session on a dark terminal changes when the first writes. Blocker: an interactive probe needs a login/trust the scratch config cannot give (scratch config opens onboarding, then the folder-trust prompt; I left both unanswered), and on the real config `config.set` would write the user's settings.json, which is ruled out. Left unknown. (The builder's note: settings.read answer does not redraw; a user-file write is watched by the engine per the 2026-12-18 remerge note, **read**, not tested.)

## 2. Session-only way to set the drawn theme
- **not found** in claude-code.d.ts: `ConfigSetArgs = Pick<ConfigSetInput,'key'|'value'>` (no scope, no persist flag). `grep` of d.ts for persist/session-only/for this session: nothing about theme. No `--theme` flag or `CLAUDE_CODE_*THEME*` env var in the binary strings (searched `CLAUDE_CODE_[A-Z_]*THEME`, `--theme`).
- `$.theme.set({ overrideColorScheme: 'light' })` exists (session-only, display only), but **proven** inert for the TUI: result `{"isDrawn":false,"requestId":"theme","reason":"no attached desktop or mobile client draws themes yet..."}`; a `-Theme dark` demo on a light window stayed built-in dark (dim `#a8a8a8`, 2.18:1, same as without the call). It is for the desktop/mobile app.
- A `--settings` file's `theme` is session-only (live-check skill, 2.1.348) but needs the launch to carry it; not something a running mod can set.

## 3. Does `theme: "auto"` follow the Windows Terminal background?
**proven**: yes, on this PC. `capture.ps1 -Theme auto -NoStatusLine -Background <hex>`, demo cwd in the lead folder, real config:
- `#f6f5f3` (One Half Light #FAFAFA): identical to `-Theme light`: dim text `#5f5f5f` 5.86:1, green `#197a3b`, 0 rows under 4.5:1. (Reference `-Theme dark` on the same window: dim `#a8a8a8` 2.18:1, 2 rows under.)
- `#0C0C0C` (Campbell): built-in dark: dim `#a8a8a8` 8.23:1, 0 rows under 4.5:1.
- contrast.py: light `contrast.py <png> fafafa f6f5f3`; dark `contrast.py <png> 0c0c0c`.
- **read** (binary strings): `systemTheme: OSC 11 query (via=...)`, `systemTheme: OSC 11 response=... detected=...`, `systemTheme: theme-change push reported=...`, `surface override active, skipping OSC 11 query`; `COLORFGBG` also in the env list; no `TERMINAL_BACKGROUND` string in the binary, so the demo's `TERMINAL_BACKGROUND` env did not drive it (the window scheme did, via OSC 11). It also follows a live change (push), per those strings (not tested).
- Caveat: installed better-tui was loaded in these demos (status bar drew); built-in themes drew as above regardless.
- Consequence: `theme: "auto"` resolves per window, so with `"theme":"auto"` in settings.json two terminals (light, dark) get light and dark built-ins; a generated custom theme cannot be picked by auto.

## Leftovers
Scratch config `...\f202\cfg` (with a minimal `.claude.json`, no login). Real-config demos: transcripts under `~/.claude/projects/`, session state, generated-theme files put back by capture.ps1. Not compared before/after: `enabledPlugins`, `known_marketplaces.json`. All demos stopped.
