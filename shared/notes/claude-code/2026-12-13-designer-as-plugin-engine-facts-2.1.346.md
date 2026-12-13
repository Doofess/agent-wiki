# Designer as a plugin: agent allow-list, MCP names, OAuth key, first turn (2.1.346, 2026-12-13)

Method: scratch `CLAUDE_CONFIG_DIR`, scratch plugin `designer` (agents `designer`, `design-critic`, a variant with the qualified entry, skill `loop`, `.mcp.json` with a local stdio server `recraft` exposing one tool `ping`), Haiku, low effort, dontAsk, Claude env stripped. Files: `C:\Users\Home Office\AppData\Local\Temp\claude\s\179338465480\scratchpad\dplug\` (credentials copy deleted, its `mcpOAuth` stripped before any run). The real `~/.claude` and `~/.claude.json` were never written; only key names of the OAuth store were read, no token values.

## 1. `Agent(design-critic)` vs `Agent(designer:design-critic)` (observed)

Started as `claude -p --agent designer:designer --plugin-dir <p>`:

| tools entry | subagent_type the model asked for | result |
|---|---|---|
| `Agent(design-critic)` | `design-critic` | `Agent type 'design-critic' not found. Available agents: none` |
| `Agent(design-critic)` | `designer:design-critic` | `Agent type 'designer:design-critic' not found. Available agents: none` |
| `Agent(designer:design-critic)` | `designer:design-critic` | ran, reply `CRITIC-MARKER-7731`, `by_type: {"designer:design-critic":1}` |
| `Agent(designer:design-critic)` | bare `design-critic` | ran too (`by_type` `designer:design-critic`); a bare name resolves to the plugin agent |

Answer: the entry must be `Agent(designer:design-critic)`. The bare entry allows nothing (the list is empty), whatever name the model uses. The filter matches the resolved, qualified type. A bare call name still works when the entry is qualified.

## 2. MCP names from a plugin's `.mcp.json` (observed)

- The `init` event lists the server as `plugin:designer:recraft` (source `plugin`), connected (debug: `MCP server "plugin:designer:recraft": Successfully connected (transport: stdio)`).
- Its tool is `mcp__plugin_designer_recraft__ping` (ToolSearch found it by that name; the call returned `PONG-MARKER-9921`).
- `mcp__recraft__*` in `tools:` does NOT match: as the main agent (`--agent designer:designer`, `tools: ... mcp__recraft__*`) it saw no ping (`NO-PING`), and the log warns `Agent tools entry "mcp__recraft__*" takes no tool: no connected MCP server of that name has one.` The entry `mcp__plugin_designer_recraft__*` in `tools:` matched and the tool was called. (The same warning prints early at startup before connect for any entry; the difference is the outcome.)
- So the agent's `tools:` line becomes `mcp__plugin_designer_recraft__*`, and any prose or skill text naming `mcp__recraft__*` tools changes with it.
- Same-session note: the plugin `.mcp.json` server started with the session, in an untrusted scratch folder, with no approval prompt in print mode. Not probed: whether it starts only with the designer agent (a plugin's MCP server loads with the plugin for every session that loads the plugin; the old inline `mcpServers` on the agent started only with that agent). Prior note 2026-12-12-settings-flag-plugins-subagents-2.1.346.md says plugin agents ignore their own `mcpServers`.

## 3. OAuth token store key for an HTTP MCP server (read from the store layout; binary logic is bytecode, not readable)

- The store is `.credentials.json` key `mcpOAuth`; each entry's key is `<serverName>|<16 hex>`, with fields `serverName`, `serverUrl`, `accessToken`, `refreshToken`, `clientId`, `issuer`, `expiresAt`, ... (key names only read).
- The user's Recraft entry is `recraft|97cfaa2d3cf1fcbc`. Plugin servers are stored under their plugin-scoped name: `plugin:<plugin>:<server>|<hash>`. Evidence that identical URLs are NOT shared across names: `plugin:engineering:asana|71ef7e5a38eea4f1` and `plugin:design:asana|71ef7e5a38eea4f1` are two entries with the same hash; Slack has three (`plugin:engineering|design|finance:slack|38801a7d845718b3`), Linear, Notion, Atlassian two each. The hash is the same for the same server config; the name prefix differs, so entries are separate.
- Conclusion (read, inferred from layout; no sign-in done): a plugin-scoped server `plugin:designer:recraft` at the same URL gets key `plugin:designer:recraft|<hash>`, which does not exist yet, so it needs a new `/mcp` sign-in. The old `recraft|...` entry stays unused. Not probed: whether the engine falls back to a same-URL entry under another name (the duplicated entries above say it does not).

## 4. Interactive first turn `claude --agent designer:designer --plugin-dir <p> "/designer:loop"` (observed)

Launched in its own Windows Terminal window through a scratch `.cmd` launcher (`CLAUDE_CONFIG_DIR` set there, the scratch folder pre-trusted in the scratch `.claude.json`, `--settings` file named `livecheck-<token>.json` so it could be stopped), 25 s, no typing. Why not `capture.ps1`: it refuses a slash-command `-Prompt`, and it appends a "call no skill" system prompt, so it cannot show this.

Transcript of the session (`agentSetting designer:designer`, permission mode dontAsk):
1. user row `<command-name>/designer:loop</command-name>`;
2. the skill body (`Base directory for this skill: ...\p\skills\loop` + text);
3. assistant text `LOOP-SKILL-MARKER-5512`, then `turn_duration` 1309 ms.
So the positional `/designer:loop` ran the plugin skill as the first turn in an interactive session, with the plugin agent as the main agent (its system prompt was the agent's body, `You are a probe agent...`). Stopped with the stop script and the token (`stopped claude.exe 29380 ... closed its window`); the temp settings file was removed.
This is the replacement for `initialPrompt: "/designer-loop"` (plugin agents ignore `initialPrompt`, prior note); the skill name becomes `/designer:loop` if the skill is `loop` in plugin `designer`.

## Unknown
- Interactive plugin MCP approval and the real Recraft sign-in (not touched on purpose).
- Whether a plugin `.mcp.json` server can be kept off the lead's sessions (it loads with the plugin).
- Marketplace-installed (not `--plugin-dir`) plugin behaviour for items 1 to 2.
