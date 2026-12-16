# Custom theme file: written by a mod, format, live reload, 2.1.348

Engine 2.1.348, 2026-12-16. Scout: engine-scout. Builds on `2026-12-16-mod-colour-reach-dark-table-2.1.348.md`.
Probes ran through `capture.ps1 -PluginDir` with `CLAUDE_CONFIG_DIR` pointing at a scratch config folder in the scratchpad (`cfgT`, `cfgU`; no login, nothing copied from `~/.claude` or `~/.claude.json`). The scratch `.claude.json` got `hasCompletedOnboarding` and a fresh `hasTrustDialogAccepted` entry for the probe folder, written by hand; the session shows "Not logged in" and mods still run. The user's `~/.claude` was not touched. Probe mods `probeT` (writer) and `probeU` (shower) and both config folders were deleted afterwards.

## 1. A mod can write `themes/<name>.json` (observed)
- A `session.start` hook called `$.fs.write('<config dir>/themes/probe.json', json)` with an absolute path. It created the missing `themes/` folder and the file (file content read back, as written).
- A second write 25 s into the session, from `$.clock.after(25000, ...)` in the same mod, also landed (file read back with the new colours).
- So no hook script is needed: `$.fs.write` writes it, at start and again later. The d.ts says an absolute path is "used as given; where one may go is an `fs.*` hook's to say" (read, d.ts 4664). No such hook was present.
- Open for better-tui: the mod needs the config dir path. The probe hardcoded it. Not looked up (`CLAUDE_CONFIG_DIR` env, or `~/.claude`); no `$` call for it was found in the types by name (grep `configDir`, `CLAUDE_CONFIG_DIR`: nothing).

## 2. Format (read + observed)
- Docs (code.claude.com terminal-config, "Create a custom theme"; read): file `~/.claude/themes/<slug>.json`, three optional fields: `name` (label, default slug), `base` (`dark`, `light`, `dark-daltonized`, `light-daltonized`, `dark-ansi`, `light-ansi`; default `dark`), `overrides` (token to colour; unlisted tokens fall through to the base). Values: `#rrggbb`, `#rgb`, `rgb(r,g,b)`, `ansi256(n)`, `ansi:<name>`. Unknown tokens and bad values are ignored.
- Observed: a file with `overrides` holding all 68 keys of the earlier table (all `#00ff00`, five diff/background keys set to other colours) was accepted whole: logo, borders, hint row, error text all drew green. `base: light` with no overrides drew the light theme's colours (probe U3). So full table = just a big `overrides`; there is no separate full-table form.
- Syntax highlighting and markdown colours are NOT theme keys (observed). With all 68 keys green, a `Code` block (`ts`), the diff `Code` and a `Markdown` (inline code lavender, link blue, heading, quote, fenced code) drew exactly as in plain `dark`. They did change with `base: light` (token colours, inline code and link blue shifted), so they are a fixed table chosen by the base (dark/light), which a theme cannot override. The `syntaxHighlightingDisabled` setting and a plugin `syntaxHighlighting` manifest component exist in the binary (read, string pool); not probed.
- Diff colours ARE keys (observed): `diffAdded`, `diffRemoved`, `diffAddedWord`, `diffRemovedWord` set to red, blue, yellow, cyan drew those backgrounds on the diff `Code` rows. Dimmed variants not probed. The line-number gutter and diff text colours did not follow the keys.
- Message backgrounds are keys: `userMessageBackground` drew its override (magenta, blue).
- Plain text in a mod's `<Text>` with no colour stayed the terminal default; the `text` key coloured only `color="text"` swatches (observed in the T2/T3 probe and the earlier note).

## 3. Live reload (observed)
- Setup: settings `theme: custom:probe`, `themes/` absent at start. Welcome swatch `color="text" backgroundColor="userMessageBackground"`.
- The mod wrote the file at `session.start`: the swatch drew the new colours (green on magenta) with no restart and no `/theme`, even though the `themes/` folder did not exist when the session started. This is against the docs' "if your first theme file doesn't appear in `/theme`, restart once" (that sentence is about the `/theme` list; the active theme did load).
- Run 3: file already present at start, rewritten 25 s in (orange on blue). A capture at 50 s showed orange on blue. No keypress, no turn, no `/theme`: the engine's own watcher on `themes/` (docs: "watches `~/.claude/themes/` and reloads when a file is added or changed") redraws an idle session.
- Not probed: a user's editor saving the file (the mod's own write was the trigger), a slow or partial write, a base change mid-session.

## 4. Persistence and a missing file (observed + read)
- Picking in `/theme` stores `custom:<slug>` as the `theme` setting (docs, read). Not probed through the picker (interactive dialog). What was observed: `settings.json` `{"theme":"custom:probe"}` was read back by `$.settings.read({key:'theme'})` as `"custom:probe"` on every start, and the file stayed unchanged after a session.
- Missing file at start (probe T1, theme `custom:probe`, no `themes/` folder): the engine drew the dark theme's colours (trust prompt in yellow and lavender, white text, Campbell background), raised no visible error, and did not rewrite `theme` in `settings.json` (still `custom:probe` afterwards). So the setting survives and falls back to the dark look; the theme applies as soon as the file appears (section 3).
- Not probed: what `/theme` shows for the missing slug; fallback when the missing theme's intended base was light.

## Consequence for the idea (read from the above)
A mod can generate `themes/<name>.json` (`base: dark` plus `overrides` for the keys it corrects), rewrite it when the background changes, and the running session recolours itself. It cannot correct syntax-highlight or markdown colours (fixed table per base); only diff backgrounds, message backgrounds, accents, borders and the other keys. The user must still pick it once in `/theme`, unless the mod calls `$.config.set({key:'theme', value:'custom:<name>'})` (d.ts 4459, not probed: it would write the user's settings).

## Unknown
Config dir path lookup from a mod; `$.config.set` of `theme` to `custom:`; whether `/theme` (picker) raises `config.set`; syntax/markdown colours under `*-ansi` bases; behaviour of `base: auto`-style (none exists in the docs); the six omitted single-purpose accents.

friction: capture.ps1 needs a trusted cwd; a scratch config has no trust, so the probe wrote its own trust entry in the scratch `.claude.json`.
