# Agent `color` frontmatter and the mod API (engine 2.1.346, 2026-12-14)

Method: d.ts of 2.1.346 (engine.ps1 -Types, grep), binary strings (grep -a), docs by WebFetch. No probe run.

## 1. Allowed values, what the engine does
- PROVEN (read, docs): `red`, `blue`, `green`, `yellow`, `purple`, `orange`, `pink`, `cyan`. Docs (code.claude.com/docs/en/sub-agents): "Display color for the subagent in the task list and transcript." `--agents` JSON ignores `color` ("ignored rather than rejected").
- PROVEN (read, docs + binary): each value maps to a theme token `<color>_FOR_SUBAGENTS_ONLY` (terminal-config doc: "a subagent with `color: blue` ... is drawn using the `blue_FOR_SUBAGENTS_ONLY` value"). The eight token names are in the 2.1.346 binary string table; the binary has also `agentColorMap` in session state (name only).
- NOT FOUND: exact RGB in dark and light. Theme values are not greppable text in the binary (searched `X_FOR_SUBAGENTS_ONLY:` value forms, rgb(...) literals, ansi:). Docs give no values. Needs a probe (a mod or tree drawing the token, screenshot at `-Background #0C0C0C` and `#f6f5f3`).
- Custom themes can override the tokens (`~/.claude/themes/*.json` `overrides`).
- Mod drawing: `ThemeKey` lists only 23 keys, but d.ts says "Another key the theme holds resolves too, typed as any string is (Color)". So `<Text color="blue_FOR_SUBAGENTS_ONLY">` should follow the user's theme. READ, not observed.

## 2. Does a mod receive the colour
- REFUTED (read, d.ts 2.1.346): no `color` on `AgentInfo` (`$.agent.list()`), on `AgentRow` props (= AgentInfo + rowIds, columns, body, isHidden, label...), on `AgentSpawnInput`/`AgentSpawnResult`, `AgentOfferInput` (agent, description, source, provider), `AgentReportInput`. grep for color near agent types hit only unrelated lines.
- `$.agent.register`'s `AgentSpec` has no `color` field either, although its doc says "every field an agent file may carry".
- Reading the definition instead (read, not observed):
  - Type name: `agent.spawn.subagentType`, `AgentInfo.type`, `AgentRow.type`. Plugin agent = `<plugin>:<name>`, folders between joined with `:`; `provider.plugin` names the plugin (`engine` for built-ins).
  - `$.fs.read(path)` takes an absolute path (relative to cwd or absolute; text up to 4 MiB).
  - Plugin root: the `plugin.register` hook input carries `name`, `root` (absolute) and `provides.agents` (`<plugin>:<agent>` list) for each loaded plugin; `$.plugin.root` is only the mod's own. So map `designer:design-critic` to `<root>/agents/design-critic.md` (nested folder `a/b.md` is `plugin:a:b`). Whether a hook sees `plugin.register` for other plugins at the mod's load time is unverified.
  - User/project agents: `~/.claude/agents/<name>.md`, `<cwd>/.claude/agents/<name>.md` (cwd from AgentInfo.cwd); frontmatter name may differ from filename, so scan and match `name:`. `source` on `agent.offer` says the origin only.
  - Overrides by priority and `--agents` JSON have no file; no colour there.

## 3. Built-in types
- NOT PROVEN. Docs' Explore/Plan/general-purpose sections state no colour and no auto-assignment; the terminal-config doc says each subagent "is shown in one of eight named colors", and `agentColorMap` exists, so the engine may assign by spawn. Built-in definitions are compiled (no greppable `color:`). Needs a probe: spawn each built-in with `-Tools`, screenshot the agent row.

## Friction
none
