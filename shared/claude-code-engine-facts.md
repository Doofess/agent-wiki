# Claude Code engine facts

Each fact names the engine version and date it was proven on. Re-probe after an update before relying on one.

## Subagents (2.1.332, proven 2026-11-29)

- **Frontmatter that works:** `.claude/agents/*.md` frontmatter honours `tools`, `model`, `effort`, `skills` and `mcpServers`.
  - A probe agent with `model: haiku`, `effort: low` showed `claude-haiku-5-5` and `"effort":"low"` on every transcript message.
  - `skills:` put the skill's full text into the agent's context ("Preloaded skill" in the debug log).
  - `mcpServers:` with inline config started a server for that agent only. The main agent never had its tools.
- **Other fields the parser reads:** `disallowedTools`, `permissionMode`, `isolation`, `memory`, `maxTurns`, `background`, `initialPrompt`, `omitClaudeMd`, `hooks`, `autoCompactWindow`.
- **Trusted folders only.** Frontmatter MCP servers are skipped when the agent file's folder isn't trusted. The debug log said: "Skipping frontmatter MCP servers for agent 'probe': the folder its definition file came from is not trusted".
- **Own MCP servers bypass `tools:`.** All tools of an agent's own MCP server appeared (25 Playwright tools) although `tools:` listed two. Trim them with `disallowedTools`.
- **The main thread can be an agent.** The `agent` setting names one for the main thread and applies its system prompt, tool restrictions and model. It wasn't probed whether that replaces the default system prompt.

## Skills (2.1.332, proven 2026-11-29)

- **`skillOverrides` names:** keys take a skill's bare name (`docx`). `deep-research` is the exception and needs `anthropic-skills:deep-research`.
- **Override values:** `"off"`, `"name-only"`, `"user-invocable-only"`, `"on"`.
- **Name collisions:** with a plugin skill named `code-review` installed beside Claude Code's own, a bare `Skill("code-review")` ran Claude Code's. `skillOverrides: {"code-review": "off"}` hid only Claude Code's; the plugin's stayed.
- **Print mode hides some skills:** `claude -p` doesn't list the interactive-only skills (the `artifact-*` ones).

## Project config (2.1.332, proven 2026-11-29)

- **`.mcp.json` approval:** a project's own `.claude/settings.json` can approve its `.mcp.json` servers with `enabledMcpjsonServers` once the folder is trusted.
- **Connectors off:** `disableClaudeAiConnectors: true` turns off the claude.ai connectors for that project.
- **Project-scope plugins:** `claude plugin install <plugin> --scope project` writes `enabledPlugins` into the project's `.claude/settings.json`.
- **Hooks on Windows:** a hook command such as `python -I -S ~/.claude/...; exit 0` ran through the hook shell with `~` expanded.

## Tools in this setup (proven 2026-11-29)

- **Playwright MCP:** `@playwright/mcp@0.0.86` via `cmd /c npx`, with `--browser msedge --headless --isolated`. Edge ships with every Windows 11 PC; the user agent read `HeadlessChrome ... Edg/158`.
- **YouTube transcripts:** a plain web fetch gets none, and the timedtext URL from the page returns 404 without a token. yt-dlp with `--write-auto-subs --sub-format json3` works.
- **Antigravity (`agy` 1.5.19):** it has a `-p` print mode. Headless runs need `--dangerously-skip-permissions` (or permission allow rules) to run any command. The user's Plus quota ran out on 2026-11-29 and resets about 2026-12-04.
