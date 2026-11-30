# Engine facts for setup-review round 1 nits (Claude Code 2.1.332, 2026-11-30)

Scout: engine-scout. Repo and settings untouched. Probe folder `/tmp/probe-lc-794` and its transcript folder were deleted afterwards.
Binary: `C:\Users\Home Office\.local\bin\claude.exe`. Types: `claude-code.d.ts` of 2.1.332.

## 1. CLAUDE.md in subagents (report line 73)

- **Answer:** yes, by default a subagent gets the user, project and local CLAUDE.md. One lever: `omitClaudeMd: true` in the agent's frontmatter drops all three together; managed policy files stay. Nothing drops only one of them.
- **Evidence (read):** frontmatter schema text: "Run this agent without the user, project and local CLAUDE.md instruction files when it runs as a subagent; managed policy files are kept ... No effect on the main session agent." The built-in Explore, Plan and the web-fetch-like built-in agents set `omitClaudeMd:!0`.
- **Evidence (observed, 2026-11-29, [subagent-levers note](2026-11-29-subagent-levers-2.1.332.md) c1):** an agent without it listed the repo CLAUDE.md headings; with it, "no CLAUDE.md in context".
- **Session-wide only, not per agent:** setting `claudeMdExcludes` (globs or absolute paths, User/Project/Local only) and env `CLAUDE_CODE_DISABLE_CLAUDE_MDS`.
- **Sure:** high.

## 2. Bash moved to the background after about 180 s (builders)

- **Answer:** a fixed 180000 ms cap on the foreground Bash/PowerShell call of an async subagent, whatever `timeout` says. The command is not killed: it becomes a background task and the agent is notified on exit. Message: "Command was moved to the background (ID: ...) after running for 180s."
- **Observed:** this scout's own Bash call (a subagent) with `timeout: 560000` came back after 180 s with exactly that text, and a task notification followed.
- **Read:** `function Mvo({requestedTimeoutMs, isMainAgent, canAutoBackground, subagentCapMs})` returns `Math.min(timeout, Math.max(cap, 2000))`. For the main agent the cap is env `CLAUDE_CODE_AUTO_BACKGROUND_TIMEOUT_MS`; for a subagent it is `jbs()`, which returns `cGi=180000` unless one of these holds: the call is inner or from a hook or an unnamed plugin; the agent is not a subagent or not async; it is the main session; the engine runs headless or in VS Code (`cvo()`, `uy()`); the last request's prompt cache is `"off"` or `"1h"`. The tool result carries `subagentCapApplied` ("async subagent foreground cap shortened the command's timeout").
- **Levers (read, not observed):**
  - Setting `subagentPromptCacheTtl: "1h"` or env `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL=1h` (the env wins; the setting's text: "Prompt cache TTL for everything outside the main conversation ... Unset = automatic (5 minutes unless ENABLE_PROMPT_CACHING_1H=1)"). A 1h cache lifts the cap through the `k==="1h"` test. It costs more per cache write for every subagent request.
  - `DISABLE_PROMPT_CACHING` (the `"off"` branch) also lifts it, at a worse price.
  - No env or setting raises the 180000 itself. `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` (defaults 120000 and 600000) do not touch it.
  - Cheaper than any lever: the builder's brief says to start the suite with `run_in_background: true` and wait for the notification. A foreground `sleep N` is refused by the engine ("Blocked: sleep 200 ... use Monitor with an until-loop").
- **Not reproduced in print mode:** a `claude -p` probe (Haiku subagent, `python -c "time.sleep(200)"`, `timeout: 600000`), with and without `subagentPromptCacheTtl: "1h"`, ran the full 200 s in both cases. Headless is exempt (`cvo()`), so the 1h lever can be shown only in an interactive session.
- **Sure:** the cap and its value, high. The 1h lever, medium (code read, no interactive run).

## 3. `modelSettings` in `~/.claude/settings.json` (report line 835)

- **What this PC holds (read-only look):** `"modelSettings": {"claude-opus-5-5": {"effortLevel": "xhigh", "autoCompactWindow": 1000000}}`, beside top-level `"autoCompactWindow"` and `"effortLevel": "xhigh"`. The template's root `settings.json` has `"autoCompactWindow": 300000`.
- **Keys the schema takes (read):** per canonical model name, `effortLevel`, `maxEffortLevel`, `autoCompactWindow` (tokens, at least 100000, or `"auto"`), passthrough for the rest. Dated, `[1m]`, Bedrock and Vertex spellings match the canonical key.
- **What writes it (read):** `/autocompact [auto|<tokens>]` ("/autocompact saves here") and `/effort` ("saves it as the default for the session's current model, under modelSettings"). The user picks the window with `/autocompact <tokens>` in a session; the entry is per model.
- **Precedence (read):** `function Jyr` walks the settings sources highest first; in the first source that has a matching `modelSettings.<model>.autoCompactWindow` or a top-level `autoCompactWindow`, the per-model value wins ("Within one settings file it replaces the top-level autoCompactWindow for the model"). So on this PC the user file's 1000000 shadows the template's 300000 for Opus 5.5 only; other models still get 300000. A project or local file with a top-level value outranks the user file's per-model entry (source order, read only).
- **Managed settings** keep only `maxEffortLevel` from `modelSettings`.
- **Sure:** high on the keys and precedence within one file; medium on cross-source order.

## 4. `AgentRow` render surface (report line 852)

- **Answer:** yes. 2.1.332's `RenderComponent` union holds `'AgentRow'`, and its d.ts doc says: "One agent's row in the at-a-glance agent list (the terminal's, under the prompt; the desktop's, in the session rail's Background tasks; VS Code's running subagents) ... a subagent's or a teammate's, `requestId` its `id`."
- **What a mod can do:** read the `AgentInfo` props (`status`, `parentId`, `hasRow`, `rowIds`, `columns`); set `isHidden`, `label`, `body` (a string with SGR or OSC 8 only; `""` hides the row) or a tree. Example in the d.ts: `on("ui.render", { component: "AgentRow" }, ($, e, next) => next({ ...e, props: { ...e.props, isHidden: e.props.status === "idle" } }))`. Not raised for the `main` row, a workflow's row or the folded idle summary, and not where the layout draws no agent rows.
- **Command:** `pwsh -NoProfile -File .claude/skills/live-check/engine.ps1 -Types`, lines 13016, 14373-14470 of the printed d.ts; `$.agent.list()` entries carry `hasRow` (line 354).
- **Conflict:** the live-check skill's "not a `ui.render` surface (2.1.310)" and the wiki's 2.1.308 line are out of date for 2.1.332. The 2.1.332 d.ts is the newer source. Not run with a probe mod (read only).
- **Sure:** high that the surface exists; medium on how it draws in this terminal until a mod is run.

## 5. Fewer Playwright MCP tool schemas for the live-checker (report line 254)

- **Answer:** the only lever is `disallowedTools` with exact tool names. `@playwright/mcp@0.0.86` has no flag that removes a core tool, and the agent's `tools:` list does not trim an own server's tools.
- **Package (read, 0.0.86 cached copy):** `--caps` text: "comma-separated list of additional capabilities to enable, possible values: vision, pdf, devtools". `filteredTools()` in playwright-core: `tool.capability.startsWith("core") || config.capabilities?.includes(tool.capability)`, so every `core*` tool is on whatever `--caps` or the config `capabilities` holds, and the 25 tools are the core set. No `--tools`, exclude or allowlist option in `--help`.
- **Observed 2026-11-29 (wiki note, c1):** `tools: Read, mcp__own__alpha` still gave beta; `disallowedTools: mcp__own__gamma` removed gamma.
- **Observed today:** an inline `--agents` agent with `disallowedTools: mcp__browser__browser_f*, mcp__browser__browser_c*, mcp__browser__browser_n*` (partial wildcards) still held all 25 tools (debug log: "Connected to MCP server 'browser' with 25 tools"; the agent listed `browser_find`, `browser_fill_form`, `browser_click`, `browser_navigate_back`). Partial wildcards do not match; only whole-server `mcp__browser__*` does, which would remove the tools the job needs.
- **So:** list the 19 unused names in `disallowedTools`. Keep: `browser_navigate`, `browser_resize`, `browser_take_screenshot`, `browser_wait_for`, `browser_snapshot`, `browser_close`. Drop: `console_messages`, `handle_dialog`, `emulate_media`, `evaluate`, `file_upload`, `drop`, `find`, `fill_form`, `press_key`, `type`, `navigate_back`, `network_requests`, `network_request`, `run_code_unsafe`, `click`, `drag`, `hover`, `select_option`, `tabs`. Name them with the `mcp__browser__browser_` prefix. The pinned version fixes the list: a version bump needs `tools/list` again.
- **Not tried:** a config file `--config` with `capabilities` (it adds only), and a tool-by-tool deny of the 19 in one run (each name proven singly on 2026-11-29).
- **Sure:** high.

## 6. A PreToolUse command hook that cannot run (report line 630)

- **Answer:** by default the tool call goes ahead (fail open). Exit 127, exit 1 and a missing command are non-blocking errors; only exit 2 blocks. The lever is `"onFailure": "block"` on the hook (command, http or mcp_tool hook; docs say since 2.1.295; a timeout counts as failure too).
- **Observed (`claude -p --settings`, Haiku, `echo RAN-OK-n`):**
  - `definitely-not-a-command-xyz --check`: debug log "finished with status 127", the Bash call ran (`RAN-OK-1`).
  - `python -c "import sys; sys.exit(1)"`: "finished with status 1", the call ran.
  - the first command plus `"onFailure":"block"`: the call did not run. Log: `Hooks: PreToolUse command hook failed; blocking (onFailure: "block")`. The model saw: `PreToolUse:Bash hook error: [definitely-not-a-command-xyz --check]: failed; blocking because onFailure is "block"`.
- **Read:** the binary holds `blocking because onFailure is "block"`; docs (code.claude.com/docs/en/hooks, fetched today) say the same and add: it has no effect on Stop, SubagentStop, TaskCompleted, TeammateIdle or async hooks. A shell-form PreToolUse hook on Windows without Git Bash already fails closed ("blocking because Git Bash wasn't found").
- **Exit 9009 (cmd.exe's not-found code):** not run; hooks here run through Git Bash, so a missing `python` gives 127. Either code is "not 0 or 2", so the rule is the same.
- **Not probed:** `onFailure` inside an agent's frontmatter `hooks`. It should share the hook schema, but a probe needs a trusted folder and `--agents` from the repo folder. Check before relying on it.
- **Sure:** high for settings hooks; medium for frontmatter hooks.

## 7. Keeping a skill out of one agent's listing while others preload it (report line 237)

- **Answer:** `disable-model-invocation: true` does not work for that. A skill that is not model-invocable cannot be preloaded through `skills:` either.
- **Observed (Haiku, scratch folder, two project skills and agents):**
  - `skills: [dmi-skill, open-skill]`, with `dmi-skill` set `disable-model-invocation: true`: debug log `[Agent: pa] Warning: Skill 'dmi-skill' specified in frontmatter was not found` and `[Agent: pa] Preloaded skill 'open-skill'`. The agent saw only the marker of `open-skill`, and `dmi-skill` is in no listing.
  - Same with `skillOverrides: {"open-skill": "user-invocable-only"}`: both skills "not found", no marker. So that override blocks preload too.
- **What works for hiding the listing:** give the agent a `tools:` allowlist without `Skill`. Observed: agent `pc` with `tools: Read` and `skills: [open-skill]` held the marker and said "I have no Skill tool". Preload still worked, and no listing is carried. (The live-checker already has `tools:` without `Skill`, so it carries no listing today.)
- **Side effect seen:** an agent without a `tools:` list gets the same 20-skill listing as the lead (both `pa` and `pb`), which is where the model-invocable cost sits.
- **Sure:** high (observed).
