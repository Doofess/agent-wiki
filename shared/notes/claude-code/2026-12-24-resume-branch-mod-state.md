# /resume and /branch empty a mod's $.state; a fill after next(e) at classic.SessionStart sticks; /compact empties nothing (2.1.358)

engine-scout, 2026-12-24, Windows 11. For Doofess/better-tui#45. Follows `2026-12-24-clear-wipes-mod-state.md`. Marks: **observed** (a probe ran), **read** (d.ts, docs or source text), **inferred**.

## Answers (observed unless marked)
| | `/resume <id>` | `/branch` | `/compact` (manual, one run) |
|---|---|---|---|
| `$.state` | emptied, all plugin values | emptied, the same | **not** emptied |
| `classic.SessionStart` | `source:"resume"` | `source:"fork"` | `source:"compact"` |
| `session.load` | yes, `{id}` | yes, `{messages}` | no |
| `session.start` | no | no | no |
| 1.2.4 bar | gone at once | gone at once | stays |
| Back, idle | next minute tick (about 43 s here) | next minute tick (about 42 s) | - |
| Back, prompt at once | about 1.3 s | about 1.4 s | - |

`engine`/`mode` survives. An idle refill has no `↯ low` (as at `/clear`); the next turn brings it back.

## Order
`command.run`, `session.state busy`, `session.load`, `classic.SessionEnd {reason:"resume"}`, `session.end {reason:"resume"}`, `classic.SessionStart {source:"resume"|"fork"}`, `session.append` (hook-context), `session.load`'s `next(e)` resolves, (at `/branch`, two `session.append` at door `command`), `classic.InstructionsLoaded`, `session.state idle`. No `plugin.register`, `session.measure` or `PostModelSwitch`. `/branch` also says reason `resume`.

`/compact`: `command.run`, `session.compact {trigger:"manual"}`, `classic.PreCompact`, `classic.SessionStart {source:"compact"}`, `classic.PostCompact`.

## Inside a classic.SessionStart hook (the fix's place)
| Read at | State | `$.session.id()`, `$.session.usage()` |
|---|---|---|
| before `next(e)` | the **old** values (on the first swap) | the previous session's |
| after `await next(e)`, and 300 ms later | **empty**, version 0 | still the previous session's |
| after `await next(e)` in `session.load` | empty, plus what was written since | the new session's |

- **A write made after `await next(e)` in `classic.SessionStart` sticks** at `/resume` and `/branch`: unconditional, write-if-different and `ifVersion` from a fresh read, all read back 8 s later. Same with the probe's hook outside better-tui's (run `after`) and inside it (run `after2`).
- **Before `next(e)`, do not decide from a read.** The old values there are a stale view: better-tui's `footer` write-if-changed had already written a few ms earlier in the same swap, so it read empty. When exactly the wipe happens is **inferred**: before `classic.SessionStart` is raised, as at `/clear`, and the early read is the dispatch's one moment (d.ts: "Every `get` of one dispatch reads one moment").
- **Figures there are old.** `e.session_id` is the new id, but `$.session.id()` and `usage().startedAt`/`cost` are the previous session's, so a gather there can fill the bar's session time and cost from the session just left, until the next gather. `startedAt` differed after `session.load`'s `next` in `after2` (resume and branch). `/clear` was not checked for this.
- `main`'s `classic.SessionStart` handler already works after `await next(e)` (read, `register.tsx:1533`, e8fde2b), so `useBackground`'s write-if-different would see an empty value there (inferred).
- `session.load` after `next` has the new figures and covers `/resume`, `/branch` (and by the d.ts `/clear` and rewind), not `/compact`.

Not tried: a write made long after the event, a rewind, a resume by the picker, the builder's branch.

## Run
- Interactive `claude.exe` under the ConPTY harness, `...\Temp\claude\s\634527521646\scratchpad\i45b\` (`drive.py`, `screens.py`, `evs.py`, `probe\hooks\register.tsx`, logs in `out\`). The probe was extended before `after`/`after2`.
- cwd `C:\dev\scout-scratch\better-tui-lead-d9b6-i45b` (trusted by inheritance from `C:\dev`: hooks loaded, no prompt). Real config. `dontAsk`, Agent dropped, Read allowed, Haiku low, `--plugin-dir probe --plugin-dir C:\dev\better-tui\plugin` (1.2.4), installed better-tui off by `--settings`.
- Runs: `seedA`, `seedB`, `resume` (into A, idle 73 s; then into B with a prompt at once), `branch` (idle 73 s; again with a prompt at once; then `/compact`), `after`, `after2` (`/resume A`, then `/branch`). `resume` and `branch` sampled only before `next` and in `session.load`.
- A first launch from a scratchpad cwd stopped at the trust prompt (nothing typed): `hooks modules not loaded until workspace trust is accepted`.
- Docs agree on the sources (read): https://code.claude.com/docs/en/hooks - `resume` is `/resume`, `fork` includes `/branch`.

## Left on the PC
- `~/.claude/projects/C--dev-scout-scratch-better-tui-lead-d9b6-i45b/`, all made by this probe:
  - `b7300acc-0b51-47cd-a36e-0421832cc344`, `cc29ce9f-38b7-44b6-8445-13c832130541` (seeds A, B)
  - `bd4f9efe-3078-4d26-b7c7-93a8a984ea16`, `76fc53ab-cbd4-4ab9-944d-42d0318bad3f`, `72973224-8067-47d5-b4a0-4d9d429cefb9`, `082f8b0e-a09f-432a-945e-16837ed16fd4` (run bases)
  - `317a91fd-1ab2-4f99-8260-38942921ec45`, `a2c6ad90-6035-4f6a-b06e-3198eebfd7b7`, `39157ff0-50cf-4f94-bf56-9bdc57f0d776`, `b4e8b712-5448-461e-8281-4ebc53cea942` (branches)
  - an empty `memory\`
- 25 lines in `history.jsonl`, one project entry in `~/.claude.json`.
- `C:\dev\scout-scratch\better-tui-lead-d9b6-i45b\note.txt` (folder left for the lead to remove).
- Scratchpad `i45b\`.
- `settings.json`, `known_marketplaces.json`, both `themes/better-tui-*.json` hashes and `enabledPlugins` unchanged. All probe processes exited. The owner's user-level hooks ran in the probes.
