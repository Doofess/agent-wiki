# plugin.register for a themes-only plugin, replay, other routes to a plugin theme (2.1.353, 2026-12-20)

Builds on 2026-12-14-plugin-register-roots.md (2.1.346). Probe folder: `scratchpad/regprobe/` (early/, late/ themes-only plugins; mod/ logs `plugin.register`; zero/ a no-op module plugin).

## 1. A themes-only plugin raises plugin.register: YES (observed, sure)
- Probe: `claude -p --model haiku --permission-mode dontAsk --plugin-dir early --plugin-dir mod --plugin-dir late`. `early`/`late` each hold only `.claude-plugin/plugin.json` and `themes/pal.json`.
- Mod log (`e.provides.themes`, `e.provides.modules.length`): `{"name":"thearly","provenance":"thearly@inline","root":"...\\regprobe\\early","themes":["thearly:pal"],"mods":0}`, same for `thlate`. Debug log: `plugin.register: thearly (user, thearly@inline), judged by regprobe, better-tui: admitted`.
- Ordering: `thearly` was listed BEFORE the mod on the command line and was still heard: plugins without a hooks module are judged after every module has loaded.
- The d.ts's two readings: the hook doc (line 7000) says "once per hooks module about to join the chain"; the type doc (line 11741) says "one plugin the engine is about to load, with a hooks module or without one". The second is right (observed). Binary text agrees: "judges it in the organization's tier when it has no hooks module".
- `e.root` is the plugin folder (Windows backslashes); theme file is `<root>\themes\<slug>.json`, `e.provides.themes` = `<plugin>:<file less .json>`, i.e. the `custom:<plugin>:<slug>` tail. A manifest `themes` field (paths) stops `themes/` auto-loading (binary: "When set, the themes/ directory is not auto-loaded"; read), so `e.root` + `themes/` is a guess in that case.

## 2. Replay / before-or-after (observed, sure)
No replay. Run with `--plugin-dir zero(module) --plugin-dir early --plugin-dir mod --plugin-dir late`: mod's log = better-tui, thearly, thlate, mattpocock-skills (installed plugins too). Missed: the 7 builtins, `pzero` (module plugin ordered ahead of the mod), the mod itself. Debug: `pzero ... judged by core alone`, `regprobe ... judged by core alone`. So missed = module plugins loaded before the mod, never replayed; hookless plugins always heard. Hot reload replay not probed (d.ts line 6821 says all modules reload if one hooks plugin.register; read).

## 3. Other routes (partly observed)
- `$.settings.read({key:'theme'})` -> `"custom:better-tui-dark"` (observed): the string only.
- `$.config.list()` theme row: options `auto, dark, light, light-daltonized, dark-daltonized, light-ansi, dark-ansi`; no custom or plugin themes, no path (observed).
- d.ts: no theme-list or theme-read API (`$.theme` only set/clear; grep `custom:`/`themes/` found nothing); `custom:` not in the binary as plain text (searched, not found).
- Files: marketplace plugin = `~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/themes/` (observed in the roots above); `installed_plugins.json` gives `installPath` (per 2026-12-14 note). `--plugin-dir` plugins have no known path except via plugin.register.
- Conclusion: plugin.register is the only route giving root for every plugin; fallback is installed_plugins.json for marketplace ones. A theme's `base` needs reading the file itself.

## Leftovers
Probe on real config, headless. `enabledPlugins` and `known_marketplaces.json` unchanged by hash/eye. Transcripts under `~/.claude/projects/` for the scratchpad cwd.

## Unknown
Whether a manifest-`themes` plugin's file path is exposed anywhere; hot-reload replay.
