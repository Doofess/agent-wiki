# Theme "auto", per-session theme, custom theme base (engine 2.1.352, 2026-12-18)

All **read** unless marked; no probe ran (no real-config change). Method: `engine.ps1 -Pattern`, `-Types`, grep of the binary, code.claude.com docs search endpoint (`/docs/.well-known/search?q=...`).

## 1. "auto" theme
- **read (docs, settings-reference#theme):** `theme` takes `"auto"` ("matches your terminal's light or dark background"), `dark`, `light`, `dark-daltonized`, `light-daltonized`, `dark-ansi`, `light-ansi`, `custom:<slug>`, `custom:<plugin>:<slug>`. Default `"auto"` until first-run setup saves a pick, `"dark"` after.
- **read (docs, terminal-config#match-the-color-theme):** "Selecting the auto option detects your terminal's light or dark background, so the theme follows OS appearance changes whenever your terminal does." /theme picker label in the binary: `Auto (match terminal)`.
- **Chooses between:** docs say only "light or dark background"; no text lets auto pick a custom theme per kind. Presumably built-in `light`/`dark`. Custom-per-kind: **not found** (searched docs, binary strings for auto/custom pairings, no `autoThemeLight`-style key, no d.ts field). Not probed.
- **Detection, read (binary strings):** `systemTheme: OSC 11 query (via=…)`, `systemTheme: OSC 11 response=… detected=…`, `systemTheme: theme-change push reported=…; surface override active, skipping OSC 11 query`. Also `?2031h/l` (DEC mode 2031 colour-scheme notifications) in the mode list, which fits the "theme-change push". `COLORFGBG` appears in the binary only inside an env-variable name list: whether auto reads it is **not found**.
- **Windows Terminal:** `Windows Terminal` and `WT_SESSION` appear in the binary only for terminal identification/Shift+Enter; no text on WT's OSC 11 or 2031 support. **Not proven** that auto works there; needs a live probe (a demo can only set built-in/custom names, `capture.ps1 -Theme`, so a probe needs `theme: auto` in a scratch `--settings` and a window of each background).

## 2. Per-session theme
- **proven by the live-check skill (observed 2.1.348):** `theme` in a `--settings` file/JSON wins over the user's settings for that session alone and writes nothing (capture.ps1 `-Theme`). So `claude --settings '{"theme":"custom:better-tui-light"}'` works; the custom theme file must exist in `themes/`.
- **Env var / CLI flag:** none found. `claude --help` has no theme line; binary has no `CLAUDE_CODE_*THEME*` name.
- **Mod API (read, d.ts):** `$.settings.read` is read-only, but a `settings.read` hook may rewrite the merged answer, and "a changed answer takes effect as a changed settings file does" (so a mod could return `theme` per session without writing the file; untested). `$.config.set` sets a `/config` row (the theme row is one) but persists like /config (not session-only; untested). `$.theme.set({colors,backdrop,...})` is the desktop app's theme ("The engine doesn't read it"), not the terminal colours.

## 3. Custom theme `base`
- **read (docs):** `base` is one of `dark`, `light`, `dark-daltonized`, `light-daltonized`, `dark-ansi`, `light-ansi`; default `dark`. No `auto`. Binary check for the list found no string.

## Unknown
Whether auto reads COLORFGBG; WT's OSC 11/2031 behaviour; whether an invalid `base` (`auto`) is ignored.
