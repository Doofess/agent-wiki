# plugin.register and how a mod finds plugin roots (for #331)

Engine 2.1.346, 2026-12-14. d.ts: `...\bundled-skills\2.1.346\...\plugin-authoring\types\claude-code.d.ts`.

## Answers

1. **No replay, but the gap is narrow (observed).** A mod's `plugin.register` hook hears every plugin judged after it. Plugins WITHOUT a hooks module (agent/skill/MCP-only: designer, marketplace plugins, `--plugin-dir` data plugins) are all judged after every module has loaded, whatever their `--plugin-dir` order. Missed: the builtins, the mod itself, and any plugin with a hooks *module* ordered before the mod.
   - Probe: `--plugin-dir p0(module) --plugin-dir p1(agents only) --plugin-dir mod` and a second run with `p1, mod, p2`. Debug log (`reg-probe/debug2.log`): `plugin.register: pzero ... judged by core alone: admitted`, `regprobe ... judged by core alone`, then `session-cards ... judged by regprobe`, `pone ... judged by regprobe`, `mattpocock-skills ... judged by regprobe`. Mod's log lists session-cards, pone, ptwo (listed AFTER the mod), mattpocock-skills; not pzero, not itself.
   - Each event: `e.name`, `e.root` (Windows backslashes), `e.provenance` (`name@inline` / `name@marketplace`), `e.provides.agents` (`["pone:foo"]`). Covers marketplace, `--plugin-dir` and `CLAUDE_CODE_PLUGIN_DIRS` plugins alike.
   - Reload cost (**read**, d.ts line 6760, `session.start` doc): a reload loads "changed modules only; all if one hooks `engine.create`/`plugin.register`". Not probed (needs an interactive session). Own handler cost: 30 ms the first time (debug: `plugin.register settled in 30.4ms`, log write included).
   - Self: a mod's own plugin is read from `$.plugin.root` (d.ts 3191), no event needed.

2. **Other routes.**
   - `$.plugin` is this plugin only (name, root). No list of plugins (**read**, grep of d.ts: no `plugin.list`).
   - `$.agent.list()` returns running agents (`AgentInfo`: id, type, description, status, cwd, ... no path). `$.agent.register` only adds agents. `$.config.list` is `/config` rows. (**read**)
   - `$.settings.read({key:'enabledPlugins'})` works but gives names only: `{"mattpocock-skills@claude-plugins-official":true,...}` (**observed**).
   - `$.env.get('CLAUDE_CODE_PLUGIN_DIRS')` works (**observed**: returned `C:/dev/claude-setup/mods/session-cards`, the value the probe inherited). It does NOT show `--plugin-dir` values: three `--plugin-dir` plugins were absent from it. Covers the install's dirs only (lead/designer plugins are passed by `--plugin-dir`, so missed).
   - `$.fs` takes any absolute path (d.ts "An absolute path is used as given"). `~/.claude/plugins/installed_plugins.json` (version 2) lists `plugins["<name>@<marketplace>"][] = {scope, projectPath?, installPath, version}`: marketplace plugins only, several scopes per plugin, project-scope entries tied to `projectPath`; no `--plugin-dir`, no dev mods (**observed**, file read here). Needs scope picking; enabled state from `enabledPlugins`.
   - Dev mods: `~/.claude/dev-mods/<session>/<mod>/`, guessable path but not an agent source.

3. **agent.spawn / AgentRow give no path (observed + read).** `agent.spawn` keys logged: `tool_use_id,prompt,description,subagentType,provider,model,parentModel,permissionMode,background,fork,name,cwd`. `AgentInfo` (the AgentRow props) fields: id, teammateId, description, type, status, parentId, spawnedBy, name, kind, taskStatus, label, startTime, cwd, model, effort, token/usage/cost fields, hasRow; AgentRow adds rowIds, columns, body, isHidden. Only the type (`pone:foo`) identifies the definition. (AgentRow not drawn in `-p`; read from d.ts lines 190-360, 16119.)

## Recommendation

Keep `plugin.register`: it is the only source covering marketplace, `--plugin-dir` and install-dir plugins with the root and agent list. Its gap (module plugins ahead of the mod, builtins) does not hit plugin agents like `designer:*`, which load after. Accepted cost: hot reload of any mod reloads all modules (read, not probed). To soften the miss, fall back for an unknown plugin prefix: read `installed_plugins.json` (+ `CLAUDE_CODE_PLUGIN_DIRS` roots, each `<root>/.claude-plugin/plugin.json` name) and keep the first match; leave the colour unset otherwise. Skip the fallback if the reload cost is judged not worth the hook: then it is the only route and misses `--plugin-dir` plugins (lead, designer), so not recommended.

Unknown: measured reload cost; whether a plugin with a module ordered before the mod stays missed under the user-level install order (probe order only).
