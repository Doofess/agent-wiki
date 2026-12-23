# Opus 5.6 vs keys for Opus 5.5, lone-major ids, claude.ai sync floor (Claude Code 2.1.357, 2026-12-23)

For Doofess/claude-setup#524 (also #189 item 1, #249). By engine-scout. Every claim is at 2.1.357, 2026-12-23, unless it says otherwise.

## Method
- `claude -p --setting-sources <project|user> --settings <file> --permission-mode dontAsk --disallowedTools Agent --debug-file <log> "say ok" < /dev/null`, with `CLAUDECODE`, `CLAUDE_PID`, `CLAUDE_EFFORT` and every `CLAUDE_CODE_*` removed. Read: `effectiveWindow=` in the log (window = value + 20000), `dispatching to firstParty model=`, and the transcript's `effort` / `perTurnEffort`.
- **New: a scratch `CLAUDE_CONFIG_DIR` with no login still resolves the model, the window and `perTurnEffort`.** It costs nothing and gives real `user`-source behaviour. Older models (opus 5 and before, sonnet 4.6) recorded no effort that way. A retired id with no matching entry printed no window line.
- Default windows differ without a login: Opus 5.5 unset gave 980000 with no login, 380000 logged in. Take defaults from a logged-in run.
- "Real" runs below: real config, `--setting-sources project` (leaves out the user's settings), logged in. Six model calls.
- `CLAUDE_EFFORT` is set in an agent's shell and is not a `CLAUDE_CODE_*` variable: strip it too.

## 1. What `"model": "opus"` resolves to
- **claude-opus-5-6** (observed: real runs, and no-login runs).
- Changelog 2.1.354: "Added Claude Opus 5.6 (`claude-opus-5-6`), now the default Opus model on most plans and providers". Same release: "On Enterprise plans, Opus 5.6 and Sonnet 5.6 are off at first ... `opus`, `sonnet` and saved 5.5 picks then use them; the default stays on Opus 5.5 for now" (read; the sentence's "use them" refers to after an admin turns them on per the model-config page).
- model-config docs (read): `opus` = Opus 5.6 on the Anthropic API, Bedrock, Agent Platform and Foundry; earlier on Bedrock Mantle or an older-version region, under organization restrictions, and with fast mode on a saved `opus` alias. Needs v2.1.354 or later.

## 2. Settings keyed to claude-opus-5-5
The template has one: `modelSettings."claude-opus-5-5".autoCompactWindow: 400000`. **It does not apply to Opus 5.6.**

Window (observed, entry 120000 unless said; 100000 = applied):

| entry key | running | effectiveWindow |
|---|---|---|
| `claude-opus-5-5` | 5.6 (alias) | 980000 = not applied (real and no-login) |
| `claude-opus-5` | 5.6 | 980000 = not applied |
| `claude-opus-5-6` | 5.6 | 100000 = applied (real and no-login) |
| `opus` | 5.6 | 100000 = applied |
| `claude-opus-5-5` | 5.5 | 100000 = applied |
| template as shipped (top 300000 + 5.5 entry 400000) | 5.6 | 280000 = the top-level 300000 |

- On a mismatch: silent. No warning; the model falls back to the top-level `autoCompactWindow`, else its default (5.6 logged in: 980000, a 1M window; 5.5 logged in: 380000, 400k).
- Matching: the 2.1.336 rules (notes `2026-12-04-auto-compact-window-parsing-2/-3/-5`): key and running model are canonicalised (case, `[1m]`, date suffix, provider prefix), then compared as one model id. A minor version is a different model; no family or prefix fallback from 5.5 to 5.6. A bare alias key (`opus`) follows whatever the alias resolves to. Docs, settings-reference `modelSettings` (read): "matches that model's alias, date-suffixed, `[1m]`, and recognized provider-specific IDs to the same entry".
- Changelog 2.1.354 (read): "a level or auto-compact window you saved for Opus 5.5 or Sonnet 5.5 doesn't carry over. Set it again with `/effort` or `/autocompact`".

### The template's top-level `effortLevel: "high"` is ignored in user settings (not keyed to 5.5, but it matters more)
- Observed (no-login, `user` source): `{"model":"opus","effortLevel":"high"}` gave **medium** on 5.6; `{"effortLevel":"high"}` gave medium on 5.5; `{"effortLevel":"low"}` gave medium on sonnet-5-5.
- Observed: the same key passed by `--settings` applied (real: `high` gave high, `low` gave low). `modelSettings."claude-opus-5-6".effortLevel: "low"` applied (real and no-login). Template keys with the 5.5 entry also carrying `effortLevel: high` still gave medium on 5.6.
- settings-reference `effortLevel` (read): "In your user settings file, `~/.claude/settings.json`, Claude Code ignores this key for Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2, and newer models."
- So at 2.1.357 the installed top-level key does nothing for Opus 5.5 and 5.6 (observed). The docs say the same for Opus 5.5 and newer; that it dates from 2.1.280's release is read from the changelog. Older models: unaffected per the docs. A level in a `modelSettings` entry is what works.
- Not observed: top-level user `effortLevel` still applying to older models (docs say it does).

## 3. #189 item 1: a lone-major id
- **Yes, a `claude-opus-4-0` key applies to running `claude-opus-4`** (observed, no-login, `--model claude-opus-4`: entry gave 100000).
- Controls: key `claude-opus-4` and `claude-opus-4-20250514` applied; key `claude-opus-4-1` and `{}` printed no window line (read as not applied).
- The literal `claude-opus-4(?!-\d(?!\d))` is in the 2.1.355, .356 and .357 binaries.
- Aside (observed, no-login): `--model claude-opus-4-0` was sent as `claude-opus-5-6` (a retired id remapped), while `claude-opus-4` was sent unchanged. With a `claude-opus-4-0` key, that run gave 980000: the key was **not applied** (observed). So the `-0` key applies when `claude-opus-4` is running, not when `claude-opus-4-0` is requested.
- `claude-sonnet-4` / `-4-0` not probed.

## 4. syncClaudeAiSkills, syncClaudeAiPlugins
- Changelog 2.1.275 (read): "Added syncing of the skills and plugins enabled on your claude.ai account to terminal sessions signed in with it; opt out with `syncClaudeAiSkills: false` or `syncClaudeAiPlugins: false`". The sync and both switches arrive in one entry. No earlier entry names either key.
- settings-reference (read) says `syncClaudeAiPlugins` "Requires Claude Code v2.1.273 or later" (2.1.273's changelog: sign-in starts requesting plugin access). It gives no version for `syncClaudeAiSkills`. The two sources differ by two releases for plugins.
- Scope (read, settings page "Exceptions to managed settings precedence"): `false` is honoured from managed, `--settings`, `~/.claude/settings.json` and `.claude/settings.local.json`; ignored in `.claude/settings.json`.
- Binaries: both names are in 2.1.355, .356, .357, the only ones on this PC. That proves presence from 2.1.355 only; 2.1.275 is documented, **not observed**. Behaviour was not probed (it needs a claude.ai account's synced items and would move files).
- The floor in `install.ps1:5232` is `2.1.346`, not the `2.1.308` #249 quotes. It is already above 2.1.275: no raise needed for the switches.

## For #524
- **This PC hides the effort problem** (inferred from its settings plus the probes): its user settings already hold `claude-opus-5-6.effortLevel: "high"` and no 5.6 window, so it runs 5.6 at high with the 300k top-level window. A fresh PC with only the template gets medium and 300k.
- #524's criterion says the floor "is the version that first honours" the switches. Literally that is 2.1.275; keeping 2.1.346 satisfies the need only as "at least", so reword it. A per-model `autoCompactWindow` needs 2.1.288 (docs), also below 2.1.346.
- Models: add `modelSettings."claude-opus-5-6"` with `effortLevel: "high"` and, if the user still wants 400k on 5.6, `autoCompactWindow: 400000` (their decision). Keep the 5.5 entry (Enterprise, pinned or older setups), with `effortLevel` on it too. Drop or don't rely on the top-level `effortLevel`.
- The report line: keys never carry to a new Opus, so compare the template's keys with the id the alias resolves to. `install.ps1:3995`'s `$autoWindows` has no 5.6, and its row reads only the template's model keys, so it can pass while sessions run 5.6 (read).
- Opus 5.6 needs 2.1.354; the floor 2.1.346 is below it (there `opus` is still 5.5: read from the changelog, not probed). Raise it only if the template depends on 5.6.
- Sync: keep the floor at 2.1.346; the drift row needs no version logic.
- #189 item 1: keep the version-tail note for `-0`.

## Overtaken
- engine-facts "the alias `opus` all applied to `claude-opus-5-5`" (2.1.336): `opus` is now 5.6. "Opus 5.5's window is 400000 unset" still holds (logged in).
- "Resolver read from the binary" (notes `-5`): 2.1.357 showed only string and regex literals to these searches, no readable resolver source.

## Leftovers
Real config: transcripts under `~/.claude/projects/C--Users-Home-Office-AppData-Local-Temp-claude-s-320849593857-scratchpad-models-scout-w/`, no `~/.claude.json` project entry (checked). `enabledPlugins`, `known_marketplaces.json`, `model`, `effortLevel` and `modelSettings` read the same before and after. The scratch config folders were removed.

## Sources
- https://code.claude.com/docs/en/settings, /settings-reference, /model-config; `~/.claude/cache/changelog.md` (2.1.357's copy).
