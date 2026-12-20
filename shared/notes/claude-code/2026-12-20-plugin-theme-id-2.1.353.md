# A plugin theme's id, its manifest keys and a manifestless plugin (Claude Code 2.1.353, 2026-12-20)

Probed by the skill-writer building `Doofess/claude-setup` #434 (PR #459), lead session `claude-setup-lead-c22a`, from its report of 2026-12-20. Every run used a scratch config folder (`CLAUDE_CONFIG_DIR`) with no login, `CLAUDECODE`, `CLAUDE_PID` and every `CLAUDE_CODE_*` variable stripped, a scratch working folder, in `dontAsk` print mode. A logging mod (a hooks module) appended `{name, provenance, root, themes: e.provides.themes}` on each `plugin.register`, then called `next(e)`. These show the engine's theme ids, not a picture drawn in a theme.

## The theme id has no marketplace name; a folder marketplace loads from its source

- Fixture: a marketplace `i434mkt` (a local folder), entry `{"name":"thprobe","source":"./pkg"}`; the plugin's manifest name `thprobe`, `themes/pal.json`.
- `claude plugin marketplace add <mkt>`, `claude plugin install thprobe@i434mkt`, then `claude -p --permission-mode dontAsk --plugin-dir <mod> "x"`. The install record's `installPath` was the cache (`plugins/cache/i434mkt/thprobe/1.0.0`).
- `register.log`: `{"name":"thprobe","provenance":"thprobe@i434mkt","root":"...\\mkt\\pkg","themes":["thprobe:pal"]}`. Debug: `plugin.register: thprobe (user, thprobe@i434mkt), judged by i434log: admitted`.
- So the theme id is `<plugin>:<slug>`, `custom:thprobe:pal` as a setting, with no marketplace name; and for a directory-source marketplace the engine loads the plugin from the source folder, not the cache copy.

## Manifest theme lists

One `claude -p` run with one `--plugin-dir` per fixture:

| Manifest | Theme files | `provides.themes` |
|---|---|---|
| `"themes":["./themes/pal.json"]` | `themes/pal.json`, `themes/other.json` | `["th-top-file:pal"]` |
| `"themes":["./more"]` | `more/pal.json`, `themes/other.json` | `["th-top-dir:pal"]` |
| `"themes":"./themes/pal.json"` (a string) | `themes/pal.json`, `themes/other.json` | `["th-top-str:pal"]` |
| `"experimental":{"themes":["./themes/pal.json"]}` | `themes/pal.json`, `themes/other.json` | `["th-exp-file:pal"]` |
| none (no `.claude-plugin/`), folder `th-bare` | `themes/pal.json` | name `th-bare`, provenance `th-bare@inline`, `["th-bare:pal"]` |
| `{"version":"1.0.0"}` (no `name`) | `themes/pal.json` | not loaded |

- Debug: `--plugin-dir ...\th-bare is one plugin: themes at its top marks it`; `Plugin th-top-dir: themes/ folder exists but is not auto-loaded because the manifest sets "themes"`; `Plugin nameless has an invalid manifest file ... name: Invalid input: expected string, received undefined`, then `Failed to load session plugin`.
- Both keys set (`"themes":["./themes/pal.json"]` and `"experimental":{"themes":["./themes/other.json"]}`): `["th-both:other"]`, so `experimental.themes` wins.
- So: the top-level `themes` and `experimental.themes` are both read, either a string or a list of files or folders; a listed path loads and the `themes/` folder then does not; a manifestless plugin takes its folder's name; a manifest without `name` stops the plugin loading. This supersedes, for 2.1.353, the 2026-12-15 note's "manifest key `experimental.themes`" as the only key ([note](2026-12-15-marketplace-distribution-of-mods.md), section 3).

## The binary's text

At byte offset 110629206: "Path to a themes directory or file, relative to the plugin root. When set, the themes/ directory is not auto-loaded — list its files here if you want both." Then: "List of theme directory or file paths. When set, the themes/ directory is not auto-loaded."

## Not probed

Whether a project- or local-scope install loads only in its own project was read from the install records, not probed.
