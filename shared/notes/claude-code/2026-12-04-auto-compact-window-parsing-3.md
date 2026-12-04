# modelSettings key matching: prefix direction and tie-breaks (engine 2.1.336, 2026-12-04)

For PR #171's review. Follows `...-parsing-2.md` (same method: `--setting-sources project` so the user's own settings are out, a scratch `--settings` file, `effectiveWindow=` in the debug log = window - 20000; scratch `acw7/`, scripts `probe.sh`, `mk.sh`). Observed unless marked read.

## Read: the code (binary, 2.1.336)
- `mP(e)=Xt(kt(bLe(e),{deterministic:!0,identity:!0}))`: canonical model id of a string (family resolver; `[1m]`/`[2m]` stripped case-insensitively, lowercased, trimmed, a trailing date or other non-digit suffix after the id ignored).
- Load (`mPn`): per settings file, in file key order: `for [g,h] of Object.entries(modelSettings){ y=h.autoCompactWindow; if(y===void 0)continue; v=mP(g); if(g===v||!Object.hasOwn(r,v)) r[v]=y }`. Rule: a key that IS already its own canonical form (`g===v`) always writes, overwriting an earlier entry; any other spelling writes only if the canonical slot is still empty. So: canonical-spelled key beats any variant, in either file order; among variants, the FIRST in file order wins. Later settings files override earlier ones per model.
- Lookup: `byModel[settingsKey]` where `settingsKey=mP(runningModel)`; no entry -> top-level default -> model default. `fle(e)` (the /autocompact display) uses the same rule (`h===e` breaks out, else `g??=v`).

## 1. Version prefix: key longer than the running id (observed)
Entry value 120000 (effectiveWindow 100000 = applied). "no line" = the debug log printed no `effectiveWindow` line at all; that is also what a retired-model run prints with no entry (control `a0n`: running claude-opus-4, unrelated entry, no line), so no line = not applied.
| Running | Key | Result |
|---|---|---|
| claude-opus-4 | claude-opus-4-1 | no line: NOT applied (control key `claude-opus-4`: 100000 applied) |
| claude-sonnet-4 | claude-sonnet-4-5 | no line: NOT applied (control `claude-sonnet-4`: applied) |
| claude-sonnet-5 | claude-sonnet-5-5 | 380000: NOT applied (control `claude-sonnet-5`: 100000) |
| claude-opus-5 | claude-opus-5-5 | 380000: NOT applied (control `claude-opus-5`: 100000) |
| claude-opus-5-5 | claude-opus-5-5-1 | 100000: applied |
| claude-opus-5-5 | claude-opus-5-5-0 | 100000: applied |
| claude-haiku-4-5 | claude-haiku-4-5-1 | 100000: applied |
Answer: a key does not apply to a running id that is a prefix of it (opus-4 vs opus-4-1, sonnet-4 vs sonnet-4-5, opus-5 vs opus-5-5): the two resolve to different models. A key with a trailing `-1` or `-0` after a full id (`claude-opus-5-5-1`) does apply (the resolver reads the id and ignores the tail). Opus 4 and Sonnet 4 are retired (rc=1, a warning), but entry lookups still ran.

## 2. Exact key against canonical key, running `claude-opus-5-5[1m]` (observed)
Entries `claude-opus-5-5[1m]`: 200000 and `claude-opus-5-5`: 300000.
- Order [1m] first, then plain: effectiveWindow 280000 = 300000 (plain wins).
- Order plain first, then [1m]: 280000 = 300000 (plain wins).
Answer: the canonical key `claude-opus-5-5` wins in both orders, not the key spelled like the running model. It matches the read rule (`g===v`). Running `claude-opus-5-5` instead would also give 300000 for the same file by the same rule (not probed; the lookup key is the canonical id either way).

## 3. Dated running id, two non-canonical keys (observed)
Running `claude-opus-5-5-20251101`; `my-claude-opus-5-5`: 150000 and `Claude-Opus-5-5-20251101`: 250000 (neither equals the canonical `claude-opus-5-5`).
- my- first: 130000 = 150000 (first wins).
- Claude-...-20251101 first: 230000 = 250000 (first wins).
Answer: file order decides; the first non-canonical spelling wins, and the exact running spelling (even with the date) gets no preference. Matches the read rule (`!Object.hasOwn(r,v)`).

## For claude-setup
- A key longer than the running id (`opus-4-1` for `opus-4`) must not match; a key with a tail after the full id does.
- Tie-break to implement (per settings file, JSON key order): a key equal to its canonical form wins over any other spelling in either order; otherwise the first. Python dicts and PowerShell `PSObject.Properties` keep file order; a later file overrides the earlier one per model (not re-probed here).
- Not probed: two canonical-form keys cannot collide (JSON keys unique, except case-different keys, which are different canonical-form candidates only if one is already lowercase); the tie-break across two different settings files.
