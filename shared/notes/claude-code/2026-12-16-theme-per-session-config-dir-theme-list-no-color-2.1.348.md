# Custom theme follow-up: per-session theme, config dir, /theme list, NO_COLOR, 2.1.348

Engine 2.1.348, 2026-12-16. Scout: engine-scout. Builds on `2026-12-16-custom-theme-file-mod-write-reload-2.1.348.md`.
Setup: `CLAUDE_CONFIG_DIR` pointed at a scratch config folder (no login, nothing copied from `~/.claude` or `~/.claude.json`; the scratch `.claude.json` got a hand-written trust entry per probe folder and `skipDangerousModePermissionPrompt` went in its `settings.json`). Demos through a scratch copy of `capture.ps1` (adds: a `--settings` `theme` key, NO_COLOR kept, `/theme` allowed as `-Then`: safe only because the config dir is scratch), a probe mod drawing swatches (`color="success"`, `error`, `claude`, `warning`, `backgroundColor="diffAdded"`) in `Welcome` and logging `config.set`. All of it, with the config folder, is removed afterwards.

## 1. One theme per session: yes, by settings scope (observed)
Five windows at once, one config folder, themes `alpha` and `beta` (distinct swatch colours):
| Session | Where `theme` was set | Drew |
|---|---|---|
| U, N | user `settings.json`: `custom:alpha` only | alpha |
| P | + project `.claude/settings.json` `custom:beta` | beta |
| L | + project `.claude/settings.local.json` `custom:beta` | beta |
| F | + `--settings` file `{"theme":"custom:beta"}` (flag source) | beta |
- Observed: `$.settings.read({key:'theme'})` merged = the highest source (user < project < local < flag); per-source reads gave `user "custom:alpha"`, `project "custom:beta"`, `local`/`flag` undefined where unset. Sessions P, L, F coloured by beta while U, N used alpha at the same time. So a per-project or per-launch theme is real; the user-level `theme` is only the default.
- A user-level pick in `/theme` (see 3) wrote `theme` to the user `settings.json` (scratch one), not to a project file.
- Env var for the theme: not found. Searched the binary for `CLAUDE_CODE_THEME|CLAUDE_THEME|CLAUDE_CODE_TERMINAL_THEME`: no match.
- `$.theme.set` is NOT it: it is the desktop/mobile backdrop/palette API ("drawn behind the conversation by the desktop and mobile apps alone", d.ts 14631; read). `$.config.set({key:'theme',value})` is the user-level row write: "as if the person did in the menu" (d.ts 4459; read, not probed because it writes settings). Nothing in the types sets a session-only terminal theme.
- Consequence for a mod: no per-session theme from inside a mod that does not write settings. Per-terminal-background themes need different theme slugs, chosen per session by a settings source the launcher controls (`--settings`, project settings), not by a mod.
- One file, several sessions (observed): `alpha.json` was rewritten at 28 s while U and N (both on alpha) ran. Both screenshots at 73 s showed the new colours (white/grey/red/green/blue) without any input; P, L, F (beta) were untouched. So a file write redraws every running session that uses it. The writes in the five windows reached the same file without trouble; the mod's own log appends from five sessions raced (one line lost): use `ifVersion` for shared files (d.ts 4674 block).

## 2. Config dir from a mod (observed + read)
- `await $.env.get('CLAUDE_CONFIG_DIR')` returned the scratch folder path as set (`C:\...\themeprobe\cfg`). `$.env.get('USERPROFILE')` and `HOME` both returned `C:\Users\<user>`. The settings and theme loader used that same folder (settings, `themes/`).
- `$.env.get` takes a string-literal name, and `claude plugin validate` lists the names (d.ts 5290, read). better-tui's `hooks/home.ts` already does `CLAUDE_CONFIG_DIR`, else `<home>/.claude`, and that matches the engine.
- No `$` call names the config dir (no `configDir`, no path/home API; `$.plugin` has only `name` and `root`; grep of the d.ts). With CLAUDE_CONFIG_DIR set the engine also warns that `~/.claude/CLAUDE.md` no longer loads (seen in the demo): the variable is the whole config root.
- A host app that sets its own dir does it with this variable (the only mechanism found), so the mod sees it. Unset case not run (read: the mod falls back to home).
- Not observed: a host that sets the dir by another route (an SDK option) that does not export the variable.

## 3. How /theme lists custom themes (observed)
- Rows: Auto, Dark, Light, the two colourblind, the two ANSI, then one row per valid file in `themes/`, tagged `custom`, then "New custom theme...". With a `custom:` theme active the row has the tick; ctrl+e "edit" shows for a custom row.
- Label = the file's `name` field; a file with no `name` lists by its slug (`nolabel`). Order: by label, case-insensitive (`Beta`, `nolabel`, `Zed Label` for `beta.json`, `nolabel.json`, `alpha.json`), not by file name.
- A file that is not valid JSON (`broken.json`) is simply not listed. No error shown.
- A theme file must exist to be listed. With `theme: custom:ghost` and no such file, `/theme` listed no ghost row and highlighted Auto; the setting stayed `custom:ghost` (not rewritten); the session draws dark (previous note).
- The list came live in a session started with `themes/` already holding the files; the docs' "restart once" was not needed for the first start here (files existed at start). Mid-session addition of a new file to the list: not probed.
- Picking raises an event a mod sees: down + enter on Beta gave `config.set` with `{"key":"theme","value":"custom:beta","previous":"custom:alpha","origin":{"kind":"composer"}}` (the probe's `on('config.set')` log), and `settings.json` `theme` became `custom:beta`. A mod can therefore learn the pick, and can `deny` or clamp it (read, d.ts 6420). There is no `settings.changed` event in the d.ts (grep: no match); `/theme` is a `local-jsx` command and raises no `CommandOutput` (known).
- `$.config.list()` returned the `theme` row with `kind: "choice"`, `value: "custom:alpha"` and `options` = the six built-in names plus `auto`: custom themes are NOT in `options` (a mod cannot list the custom slugs from there).

## 4. NO_COLOR (observed)
- Real process env `NO_COLOR=1`, `theme: custom:alpha`: the session drew no colour at all: swatches (including the `diffAdded` background) plain, no theme tint on the hint row. So the custom theme does not apply, and a mod's `<Text color=...>` is dropped too (d.ts: `isColorDisabled` prop true for `NO_COLOR`, 2501; read).
- `NO_COLOR` written in a `--settings` file's `env` block: ignored by the colour check (swatches drew alpha) and `$.env.get('NO_COLOR')` stayed `undefined` for the mod. The variable counts only when it is in the process env at launch.
- better-tui already checks `$.env.get('NO_COLOR')` (register.tsx 793) and sees it only in the real-env case.

## Unknown
- A pick made while a project-scope `theme` exists (which file the picker writes; only the user-level write was seen).
- `$.config.set` of `theme` (writes settings; not run).
- Mid-session addition of a theme file to `/theme`'s list; the unset-`CLAUDE_CONFIG_DIR` fallback; an SDK host that sets its dir without the variable.

friction: capture.ps1 refuses `/theme` and strips NO_COLOR and an extra `--settings` key; used an edited scratch copy (scratch config only). Typing arrow keys needed a scratch variant of type_prompt.py.
