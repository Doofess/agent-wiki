# --settings file, plugins, subagents, connectors on Claude Code 2.1.346 (2026-12-12)

Goal: a redesign where `~/.claude/settings.json` is empty and each project session is `claude --agent <name> --settings <file>`.
Method: scratch `CLAUDE_CONFIG_DIR` (copy of the credentials file, deleted after), `claude -p` probes (Haiku, dontAsk or bypass, Claude env vars stripped), debug logs, four Windows Terminal demos on a scratch config dir (own launcher in the scratchpad, stopped with stop-demo.ps1). The real `~/.claude` was never touched. Tags: **observed** = a probe ran, **docs** = code.claude.com text (not probed), **read** = binary text. The 2.1.346 binary keeps its code as bytecode: only string tables (schema text, messages) are readable, so key-by-key "who reads it" logic could not be read from it.

## 1. Which settings keys a `--settings` file honours

Docs (settings page): `--settings` sits above user, project and local files, below managed. "With `--settings`, you can't set `Managed` or `Global config` keys or some user settings keys, such as `prependPlugins`." Scope column of the settings index: "Any file" for every key you listed except `skipDangerousModePermissionPrompt` ("User, local, or managed, and files passed with `--settings`"), `syncClaudeAiPlugins`/`syncClaudeAiSkills` ("User, local, or managed"; the precedence-exceptions table lists `--settings` for a `false`) and `feedbackDrafts` ("User or managed").

| Key | From a flag file | Evidence |
|---|---|---|
| `permissions.defaultMode: bypassPermissions` | yes | observed: demo A showed the Bypass Permissions warning dialog; print run: Bash ran with no `--permission-mode` and the log said `mode=bypassPermissions` |
| `skipDangerousModePermissionPrompt: true` | yes | observed: demo A (flag without it) showed the dialog; demo B (flag with it) went straight to the prompt with "bypass permissions on" |
| `theme` | yes | observed, medium confidence: with only the flag's `theme` changed (`light` vs `dark-daltonized`) the bypass label colour changed (crimson vs bright red). A plain baseline was not drawn |
| `tui` | yes | observed: `"tui":"default"` in the flag drew the classic layout (prompt at top); the same session without it drew fullscreen (prompt at bottom) |
| `statusLine` | yes | observed: flag `echo FLAGSTATUSLINE` was drawn under the prompt (demo B/C); also what `capture.ps1 -Worktree` relies on |
| `editorMode: vim` | yes | observed: `-- INSERT --` drawn in demo B/C |
| `env` (any variable) | yes | observed: `echo $PROBE_ENV` in Bash printed the flag's value; subagents see it too (see 2) |
| `env.CLAUDE_CODE_PLUGIN_DIRS` | yes | observed: flag env pointing at a local plugin made `zzplug:zz-skill` callable; a session without the flag said "Unknown skill" |
| `hooks` | yes | observed: a PreToolUse command hook in the flag file ran (log file written) |
| `enabledPlugins` + `extraKnownMarketplaces` | yes | observed, see 3 |
| `skillOverrides` | yes, overrides user-level off | prior note 2026-12-12-skilloverrides-flag-on-2.1.346.md (observed); a flag `"zzm:zzm-skill":"on"` also worked here |
| `disableClaudeAiConnectors: true` | yes | observed, see 5 |
| `worktree.baseRef: head` | yes | observed: scratch repo on branch `work` (commit B) with `refs/remotes/origin/HEAD` -> `main` (commit A); isolation-worktree subagent started at A without the flag and at B with it |
| `model` | yes | observed: flag `haiku` -> requests to `claude-haiku-5-5` (no `--model`) |
| `effortLevel` | yes | observed: flag `low` -> transcript `"effort":"low"` |
| `autoCompactWindow` | yes | observed: `/context` printed `20.9k / 1m` without the flag and `20.9k / 250k` with `{"autoCompactWindow":250000}` |
| `syncClaudeAiSkills: false` (+ `syncClaudeAiPlugins: false`) | yes | observed: a plain session listed 9 `anthropic-skills:*` (built-in-browser, chrome-browser, computer-use, deep-research, docs, docx, pdf, pptx, xlsx); with both keys false in the flag file those 9 were gone, the 16 built-in skills stayed |
| `autoUpdatesChannel`, `remoteControlAtStartup`, `agentPushNotifEnabled`, `modelSettings`, `switchModelsOnFlag` | docs say "Any file" | not probed (no cheap observable; the updater and remote control read these outside a turn). Docs also say a project/local `remoteControlAtStartup: true` is ignored |
| `feedbackDrafts` | docs: "User or managed", so NOT from a flag file | not probed. The template sets it `off`; a flag file would not carry it |
| `prependPlugins`, `appendPlugins`, `pluginConfigs`, `modelPicker`-like keys | docs: user/managed (some say "--settings/SDK" in the binary text) | read, not probed. The flag file loads without a warning for these (debug log shows nothing dropped), so a silent ignore cannot be told from honoured by the log |

Other flag-file facts, observed:
- Two `--settings` flags do not merge: with `{"env":{"PA":"one"}}` then `{"env":{"PB":"two"}}`, Bash saw `PA=` empty and `PB=two`. The last one wins whole. An inline JSON string works (`--settings '{"env":{"PC":"inline"}}'`). Combine everything into one file per launch.
- Keys in a flag file that fail validation fail the whole file (prior note: `"skillOverrides":{"x":"enabled"}` rejected). `read` (binary): "a --settings file is pinned for the process: restart", so edits mid-session are not reloaded for at least the sandbox keys.
- Template comparison (`C:\dev\claude-setup\settings.json`): every template key except `feedbackDrafts` (docs: user/managed only) is honoured from a flag file, per the table (the not-probed ones on the docs' word). `skipDangerousModePermissionPrompt: true` must go in the flag file too, or each fresh bypass session shows the dialog (demo A).

## 2. Subagent frontmatter and what a subagent inherits

Docs (sub-agents page, 2.1.346 era), fields: `name`, `description` (required); `tools`, `disallowedTools`, `model` (`sonnet|opus|haiku|fable|<id>|inherit`), `permissionMode` (default, acceptEdits, auto, dontAsk, bypassPermissions, plan, manual), `maxTurns`, `autoCompactWindow` (>= 100000), `skills`, `mcpServers`, `hooks`, `memory` (user|project|local), `background`, `omitClaudeMd`, `effort`, `isolation` (`worktree`), `color`, `initialPrompt` (main session only), `experimental` (`cacheTtl: 5m|1h`). Unknown fields are ignored without an error. Prior note 2026-11-29-subagent-levers-2.1.332.md observed most of these on 2.1.332; this run re-observed `tools`, `model`, `effort`, `skills`, `isolation: worktree` on 2.1.346.
- Plugin agents ignore `hooks`, `mcpServers`, `permissionMode` and `initialPrompt` (docs; binary text: "which is ignored for plugin agents. Define the agent in .claude/agents/ to use ..."). So the designer (hooks, inline Recraft server, `initialPrompt`) cannot be a plugin agent; it stays a file in `~/.claude/agents` or comes by `--agents`.
- `omitClaudeMd` is ignored when the agent is the main session (docs).
- A subagent inherits from the parent session (all **observed**, one flag file with env + hook + enabledPlugins + skillOverrides, subagent `tools: Bash, Skill`):
  - `env`: Bash in the subagent printed the flag's `PROBE_ENV`.
  - `hooks`: the flag's PreToolUse hook fired for the subagent's Bash call; stdin carried `agent_type: zz-inh` and an `agent_id`. A hook can therefore tell agents apart.
  - `enabledPlugins` (flag-enabled marketplace plugin): the subagent called `zzm:zzm-skill` and got its token.
  - `skillOverrides`: prior note (flag "on" inherited).
  - connectors: `disableClaudeAiConnectors` in the flag file kept claude.ai connectors out of the subagent too (5).
  - permission mode (docs): inherited; a bypass/acceptEdits/auto parent wins over `permissionMode`.
  - tools: with no `tools` list a subagent gets every tool of the session including MCP tools (docs); an agent file with `tools:` gets only those.

## 3. Plugins without user-level settings or install record

All observed, scratch config dir with empty `settings.json`.
- `--plugin-dir <local plugin>`: loads for that launch only. Skills are namespaced `<plugin>:<skill>` (`zzplug:zz-skill` returned its token); a session without the flag said "Unknown skill: zzplug:zz-skill". No install record, no marketplace.
- `CLAUDE_CODE_PLUGIN_DIRS` in the flag file's `env`: same effect (observed, a Windows path with escaped backslashes).
- A subagent can preload a plugin's skills: a project agent with `skills: [mattpocock-skills:tdd, zzplug:zz-skill]` logged `[Agent: zz-sub] Preloaded skill 'mattpocock-skills:tdd'` and `... 'zzplug:zz-skill'` and quoted both. A plugin's own agent (`agents/zz-agent.md`, `skills: [zzplug:zz-skill]`) used as a subagent (`subagent_type: "zzplug:zz-agent"`) logged `Preloaded skill 'zzplug:zz-skill'` too.
- `enabledPlugins` + `extraKnownMarketplaces` in the flag file, local directory marketplace (`source: directory`): loaded in place in the same run (debug: `declared in settings ... its plugins load in place from the declared path`); skill `zzm:zzm-skill` returned its token. No prior install record.
- Same with the real marketplace (`claude-plugins-official` as `source: github anthropics/claude-plugins-official`) and `mattpocock-skills@claude-plugins-official`, a fresh config dir, no record: the first run listed NONE (it cloned the marketplace and logged `Skipping orphaned enabledPlugins entry ... marketplace not registered`), the second run still NONE (`Plugin "mattpocock-skills" not cached ... run /reload-plugins`, then fetched the plugin from `https://github.com/mattpocock/skills.git` at sha `49dd158d1076`), the third run loaded all 27 skills. So on 2.1.346 a flag file alone is enough, no manual install, but it takes up to three launches the first time on a machine with no cache (print mode).
- Side effect, **observed**: those runs wrote a user-scope record into the config dir's `plugins/installed_plugins.json` (`Added zzm@zzmkt with scope user`, same for Matt's plugin) and `known_marketplaces.json`, via the headless reconcile (`installPluginsForHeadless`). With the user settings holding no `enabledPlugins`, a later plain session listed none of Matt's skills (observed, NONE). So the "needs a user-scope install record (2.1.336)" claim is out of date for print mode: the engine now creates the record itself, and the record alone enables nothing. Interactive reconcile was not probed.
- Docs: `strictPluginOnlyCustomization` and `disableSideloadFlags` (managed keys) can block `--plugin-dir`/`--agents`; not set here.

## 4. User-level content a plain session loads, and plugin carriers

- observed (scratch config dir with `skills/zz-user`, `agents/zz-uagent.md`, empty settings): a plain `claude -p` session lists `zz-user` among its skills and `zz-uagent` among its Agent types. The same holds for `~/.claude/skills/*` and `~/.claude/agents/*` on the real config dir (same loader). So the lead's skills (chief-of-staff etc.) and the designer would show in every plain session while they stay there.
- `~/.claude/CLAUDE.md` loads in every session as user memory (docs, standard). Trap seen while probing: a project folder under `C:\Users\<name>` loads `C:\Users\<name>\.claude\CLAUDE.md` through the ancestor walk even when `CLAUDE_CONFIG_DIR` points elsewhere (the transcript labelled it "project instructions"). A CLAUDE.md in a session scratchpad is never loaded (debug: `[CLAUDE.md] not loading ...: it ... is in a session's scratchpad`), so I could not probe a scratch user CLAUDE.md.
- A plugin cannot carry CLAUDE.md: docs, "A `CLAUDE.md` at the plugin root isn't loaded as context, and `claude plugin validate` warns when it finds one. To include instructions ... put them in a skill." observed (inconclusive because the plugin sat in a scratchpad): the secret word of a plugin-root CLAUDE.md did not appear and the debug log had no load attempt for it. Instructions can ride in the agent body, `--append-system-prompt[-file]`, or a skill.
- `~/.claude/keybindings.json`: read from the config dir only (binary text mentions only that file and the schema URL; no flag or plugin path found). Themes: `~/.claude/themes/` for `custom:*`; plugins may ship `experimental.themes` (docs, not probed).
- A `--plugin-dir` plugin can carry skills and agents, hooks (`hooks/hooks.json`, which then apply to every agent of that session), MCP (`.mcp.json`), LSP, output styles, workflows, themes, `bin/` (docs, standard layout table). observed: skills (namespaced) and agents.
- `claude --agent <plugin>:<name>` works: `--plugin-dir zzplug --agent zzplug:zz-agent` started the session with that agent's `tools: Read` (tool list reported "Read"). The bare name `--agent zz-agent` also resolved to the plugin agent (docs: bare name works unless names collide). The agent's `skills:` preload is NOT applied in the main-session role (the answer said no skills preloaded; prior note 2026-12-04 saw the same for user agents), but works when the same agent is a subagent.
- Other levers found in `claude --help`: `--setting-sources user,project,local` (comma list of sources to load, so `--setting-sources project,local` would skip user settings per launch), `--bare` (skips hooks, plugin sync, CLAUDE.md auto-discovery, keychain/OAuth; needs an API key), `--disable-slash-commands` (all skills), `--strict-mcp-config`, `--agents <json-or-file>`, `--append-system-prompt-file`. Not probed.

## 5. disableClaudeAiConnectors

- Key confirmed: binary text `Disabled by disableClaudeAiConnectors setting`; debug line `[claudeai-mcp] Disabled via disableClaudeAiConnectors setting`; env alternative `ENABLE_CLAUDEAI_MCP_SERVERS` (binary text). Docs: honoured as `true` from any scope, even over a managed `false`.
- observed, flag file `{"disableClaudeAiConnectors":true}`: the debug log said `Disabled via disableClaudeAiConnectors setting`; a subagent (`zz-lister`, no `tools` list) reported NONE-MCP. Without the key, the same account fetched 13 servers (`[claudeai-mcp] Fetched 13 servers`) and the subagent listed the 8 `mcp__claude_ai_Claude_Docs__*` tools (3 loaded, 5 deferred); the main session's first answer was NONE-MCP because connectors load async (`running fully async`), later it saw them too. A subagent's tool result also carried an "MCP Server Instructions" block for the connector. So the key keeps connectors out of main and subagents alike.

## 6. "Claude Duet"

- Binary (2.1.346): not found. Searched case-insensitively for `claude duet`, `claude-duet`, `\bduet\b`: one hit, a font/crypto-looking string (`z-duet+H`), no product text.
- Docs search (code.claude.com): no page. Web: an Anthropic announcement ("Introducing Claude Duet", claude.com/resources/articles/claude-duet; coverage dated 2026-10-21 to 2026-11-23). It is a consumer research-preview app (iOS, Android, claude.ai; US Pro and Max, waitlist), a proactive agent on Opus 5.5 running on its own virtual machine with its own browser, using "over 6,000 connectors and plugins" from the Claude Marketplace and carrying over memory, skills and connected apps from the Claude account. It shares the plan's usage limits. The article does not say it runs on Claude Code. Relation to this setup: none found in the CLI; it is an account-level product that uses the account's connectors, which is the same pool Claude Code pulls as `claude.ai` connectors, so `disableClaudeAiConnectors` is about Claude Code's own fetch and does not affect Duet.

## Not covered / unknown
- Interactive plugin reconcile (does an interactive `--settings` session also write the user-scope record and need several launches).
- `autoUpdatesChannel`, `remoteControlAtStartup`, `agentPushNotifEnabled`, `modelSettings`, `switchModelsOnFlag` from a flag file (docs say any file).
- Whether `theme` set only in a flag file beats `theme` in the config dir's `.claude.json` (the scratch `.claude.json` held no theme in the final demos).
- Plugin `experimental.themes` used with `theme: "custom:<name>"`.
- `--setting-sources` and `--bare` behaviour.

Cleanup done: credentials copies deleted, `C:\dev\livecheck-scratch\eprobe` removed, demos stopped through stop-demo.ps1. Scratch files stay in the scratchpad `ec` folder (flag files `f*.json`, logs `d*.log`, launcher `demo.ps1`, screenshots `shot*.png`).
