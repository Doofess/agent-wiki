# better-tui's minimum Claude Code version, and how a plugin declares one (engine 2.1.353, 2026-12-21)

Scout: engine-scout. Marks: **observed** = a probe ran; **read** = text only. Nothing in the repo or the user's settings was changed. `enabledPlugins` and the marketplace list were the same before and after the two real-config `claude -p` probes (leftovers: transcripts under `~/.claude/projects/`, session state).

## 1. The declaration field: `engines["claude-code"]` in plugin.json
- **Field** (read): d.ts line 10199: "To span versions, state an `engines["claude-code"]` range in plugin.json (honoured from 2.1.323; install and update pick the newest version that fits, up to five `<name>--v<version>` tags back)". Changelog 2.1.323: "Added engines["claude-code"] to plugin.json: plugins outside their stated Claude Code version range are not installed, updated or loaded, and install and update pick the newest version that fits". d.ts 20773: "a copy outside its `engines["claude-code"]` range is off whole" (a listed mod).
- **Binary text** (read, `grep -a`): schema help "Versions of its hosts this plugin runs on. "claude-code" is a semver range (e.g. ">=2.1.320"): outside it, the plugin is not installed, updated or loaded. Other keys are ignored." Also the hint "If you maintain this plugin, set engines["claude-code"] to a range such as ">=2.1.0"", and "Create a {name}--v{version} git tag for a plugin release, validating that plugin.json and any enclosing marketplace entry agree". A flag `isOffForClaudeCodeVersion` exists in the binary's string pool.
- **Validate** (observed, scratch copy of the mod with `"engines": {"claude-code": ">=2.1.346"}`): `claude plugin validate --strict` -> "Validation passed" (only the usual no-icon warning). With `"banana"`: error "engines.claude-code: Must be a version range such as ">=2.1.0"; got "banana". It will be ignored at load time." (exit 1 under strict).
- **Marketplace entry** (observed, scratch marketplace with `engines` on the plugin entry): validate passed with no complaint about it, but nothing says the engine reads it there. Not shown to do anything; use plugin.json only.
- **`--plugin-dir` ignores it** (observed, 2.1.353, `claude -p --plugin-dir <mod copy with ">=9.0.0">` in dontAsk): debug log `Loaded inline plugin from path: better-tui` and `hooks module better-tui@inline loaded`: no refusal. So the range cannot be tested with `--plugin-dir` or `CLAUDE_CODE_PLUGIN_DIRS` (the live-check `-Worktree` route); only an install or update applies it.
- **Not tested** (unknown): the install and update refusal text and exit code for a marketplace install of a plugin out of range, and whether a relative-source marketplace (`./mods/better-tui`) gets the "five tags back" fallback (that needs `better-tui--v<version>` tags). A real install would write the user's plugin state.
- **Builds before 2.1.323** have no such field: they ignore it (read: "honoured from 2.1.323"), so it cannot protect a user there. A range of 2.1.323 or later is the only kind that can ever say something.
- Unknown event names refuse the whole hooks module (d.ts 10198, read): the engine-side reason a too-old build can break the mod rather than degrade it. Whether an unknown `component:` in a `ui.render` matcher does too: not found in the d.ts.

## 2. What the mod leans on, and when each arrived
Method: the mod's hooks on the integration branch (`.claude/worktrees/better-tui-next/mods/better-tui/hooks/`), then the changelog (downloaded from code.claude.com/docs/en/changelog, searched by name; it dates only what its entries name), then the wiki's dated notes, then the three installed binaries (2.1.351, 2.1.352, 2.1.353; the d.ts is not stored as text in them, so the string pool cannot date a prop; counts of `AgentRow`, `ToolGroup`, `InfoNotice`, `isCallsOnly`, `taskStatus` are equal on all three). No older binary is on this PC, so nothing below 2.1.351 could be run.

Events hooked (all 15 loaded on 2.1.351, observed: `hooks module better-tui@inline loaded ... events: session.start, classic.SessionStart, classic.FileChanged, session.measure, session.append, classic.PostModelSwitch, plugin.register, tool.call, agent.spawn, turn.step, turn.complete, classic.Stop, ui.render, prompt.submit, command.run`; `-p` only, so no draw ran):

| Surface | First version found | Source |
|---|---|---|
| `classic.FileChanged` | 2.1.83 | changelog |
| `classic.PostModelSwitch` | 2.1.251 | changelog |
| `agent.spawn` (resume field 2.1.299) | 2.1.289 | changelog |
| `turn.step`, `prompt.submit`, `session.append` (queue door 2.1.299) | before 2.1.290 | changelog entries naming them |
| `session.measure` (promptCache field 2.1.333) | before 2.1.333 | changelog |
| `ui.render` as a mod hook | before 2.1.289 | changelog (2.1.289 fix); `$.ui.render`, named-row drawing, `$.state` read-only `plugin: "engine"` values (`mode`), `ui.key`, `$.session.info()` state: all 2.1.333 | changelog |
| component `AgentRow` | 2.1.332 (not older: 2.1.310 had none) | live-check skill, "Engine surfaces" |
| `ToolUse`, `ToolResult`, `ToolGroup`, `InfoNotice`, `Welcome`, `TurnDuration`, `UserMessage`, `PromptHint`, `StatusLine`, `CommandOutput` | no changelog entry names them; each is observed on 2.1.346 or 2.1.348 (`ToolResult` hook replacing a row, `ToolGroup` at d.ts 15460, `InfoNotice`: notes 2026-12-16-*-2.1.348); the 2.1.353 note says the 30-component list equals 2.1.348's | wiki, read |
| `$.config.list` (theme value), `$.session.surfaces`, `$.agent.list`, `$.vcs.detect`, `$.fs.*`, `$.clock.*`, `$.command.*`, `$.ui.resolve` | no dated introduction found; observed on 2.1.337 to 2.1.346 | wiki |
| `AgentInfo.taskStatus` `killed` | in the 2.1.352 d.ts; the code reads it as optional (the mod's own record covers a missing one) | mod comment, d.ts |
| `SessionInfo.platform` | 2.1.352 d.ts; `info?.platform !== 'linux'`, undefined falls to the symbol icons | mod comment |
| `Welcome.model`, plugin theme id `custom:<plugin>:<slug>` | 2.1.353 (observed); both optional reads in the mod (logo level, theme hint) | wiki 2026-12-20 notes |

Reading it:
- **No changelog dates any component or prop**, so a first version cannot be found for most surfaces. The changelog does date the `$` calls and events above, and the latest of those is **2.1.333** (`$.ui.render`, engine `$.state` values, `ui.key`). 
- **Hard floor by changelog: 2.1.333**, set by the engine `$.state.get({ plugin: 'engine', key: 'mode' })` read (the mod's hint row reads it; `state.set` also needs the mod's own keys). That is a lower bound, not a tested minimum: the component props (ToolGroup, ToolResult, Welcome, AgentInfo) have no date.
- **Lowest version every hard surface was seen working on: 2.1.348** (ToolResult hook, ToolGroup, InfoNotice; the status bar's state and signals on 2.1.346). The current code (tool-result redraw, welcome, agent rows with `killed`) was built and live-checked on 2.1.352 and 2.1.353; it loads on 2.1.351 (above), unrun for a draw.
- **Soft, optional surfaces that need 2.1.352 or 2.1.353 and degrade without them:** `taskStatus === 'killed'`, `SessionInfo.platform`, `Welcome.model`, plugin theme ids, the `isRunning` quirk on a finished ToolUse (2.1.353, guarded by `output === undefined`). A missing `$` call would throw where called (d.ts 10201); `$.session.info().catch(...)` does not catch a synchronous TypeError on a build with no `info`, but `info` exists from 2.1.333.

**Answer for the declaration.** Tested range: 2.1.351 and up loads (observed); 2.1.348 is the lowest version a recorded observation covers every hard surface; 2.1.333 is the changelog's bound below which a `$` call or event is certainly missing. The conservative, evidence-backed declaration is `">=2.1.348"`; `">=2.1.353"` is the only range the current code was drawn on end to end. Neither is a measured "oldest that works": that needs the build, which this PC does not have.

## 3. The install's floor
- `install.ps1`, `Claude Code version` row, `Get-ClaudeVersionRow ... '<floor>'`: **main** (line 5021) `'2.1.308'`; **installer-fixes** (line 5096, #470) `'2.1.346'`, the comment there: "The floor is the newest engine fact the setup leans on (#470): skill overrides key by key at both levels (2.1.346)".
- The mod's floor (above, 2.1.348 recorded) is **above** 2.1.346 by two patch versions, and the install's `-Check` does not install the mod since #418, so the install floor alone does not protect the mod: only `engines` on plugin.json does. If `-Check` should hold a PC to the mod, its floor would be the mod's.

## Probes
- Real config, `claude -p --model haiku --permission-mode dontAsk --allowedTools Read --disallowedTools Agent --plugin-dir <copy>` on 2.1.353 (engines `>=9.0.0`) and on the 2.1.351 binary (DISABLE_AUTOUPDATER=1), run from the scratchpad with `CLAUDE_CODE_*` (but `PLUGIN_DIRS`) stripped. Debug logs read for `hooks module ... loaded`. Probe folder removed afterwards.
- A scratch marketplace and a scratch mod copy for `claude plugin validate`.

friction: none from a guard; WebFetch of the changelog reads only the first 100k of 1.7M characters, so `curl` into the scratchpad was needed.
