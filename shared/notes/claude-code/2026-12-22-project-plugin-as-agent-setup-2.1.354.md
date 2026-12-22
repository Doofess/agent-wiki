# Can a project plugin carry the lead agent, the roster and the guards? (Claude Code 2.1.354)

Date: 2026-12-22. Engine: 2.1.354 (binary `C:\Users\Home Office\.local\bin\claude.exe`). The `claude-code.d.ts` that `engine.ps1 -Types` printed is the 2.1.353 copy: facts read only from it are marked 2.1.353. Docs read: code.claude.com plugins/components, plugins/manifest-reference, plugins/loading.
Probe: a plugin `plug` loaded with `--plugin-dir` from the scratchpad (`...\scratchpad\agentplug\plug`: `agents/lead.md`, `agents/worker.md`, `hooks/hooks.json`, `settings.json`, `.mcp.json`), run in `dontAsk`, real config, `cwd` an untrusted scratch git repo. Models: haiku agents, `--model` omitted except probe A.

Short answer: the prompt, tools, model, effort (subagents), omitClaudeMd (subagents), skills, isolation and name move into a plugin. The guards can move only as the plugin's `hooks/hooks.json`, which is session-wide, so each script must pick its agent from the hook input. The frontmatter `hooks`, `mcpServers`, `permissionMode` and `initialPrompt` do not move: the engine ignores them and says so. The lead's settings do not move: a plugin `settings.json` honours `agent` alone, and the engine calls even that deprecated.

## 1. `--agent <plugin>:<agent>` for the main session

- **observed**: `claude -p --agent plug:lead ...` ran as the plugin agent. The request's system prompt was `You are a Claude agent, built on Anthropic's Claude Agent SDK.` plus the agent body (PINEAPPLE answered). The tool list was exactly the frontmatter `tools` (`Read`, `Write` first, `Agent, Read, Write` later). The transcript holds `agent-setting: plug:lead`.
- **observed**: with no `--model`, `model: haiku` in the plugin agent gave `claude-haiku-5-5`. With `--model sonnet` the flag won (`claude-sonnet-5-6`), as for a `.claude/agents` file.
- **observed**: the main-session `effort: low` was not applied (`medium` in the transcript). A `.claude/agents/ctl.md` control with the same frontmatter also gave `medium` and haiku. So a plugin and a project file match here; a subagent got `low` (below). The user's `effortLevel` is `high`, so neither value is the user's.
- **observed**: `initialPrompt` is ignored (debug log WARN, below). It could not be seen to run; the WARN is the evidence.
- **observed**: `omitClaudeMd: true` did not remove CLAUDE.md or the memory index from the main session, for the plugin agent and for the project-file control alike (`# Global rules` is in both transcripts). For subagents it works (item 2).

## 2. Frontmatter fields of a plugin agent

The docs (components page) list supported: `name`, `description`, `model`, `effort`, `maxTurns`, `autoCompactWindow`, `tools`, `disallowedTools`, `skills`, `memory`, `background`, `omitClaudeMd`, `isolation` (only `"worktree"`), `color`, `experimental.cacheTtl`. Ignored: `permissionMode`, `hooks`, `mcpServers`, `initialPrompt`.

**observed**, debug log at load, one WARN per field and file:
`Plugin agent file ...\agents\lead.md sets permissionMode, which is ignored for plugin agents. Use .claude/agents/ for this level of control.` The same line for `hooks`, `mcpServers`; and for `initialPrompt`: `...which is ignored for plugin agents. Define the agent in .claude/agents/ to use init...` (cut off in my grep).

| Field | Result |
|---|---|
| `hooks` (frontmatter, `onFailure: block`) | ignored, observed: the `fmhook` log line never appeared, for the main-session agent and for the subagent |
| `mcpServers` (frontmatter) | ignored, observed: its marker server never started |
| `permissionMode: bypassPermissions` | ignored, observed: the `dontAsk` session refused `Write` in the plugin agent |
| `initialPrompt` | ignored (WARN) |
| `model` | honoured, observed (subagent and main) |
| `effort` | subagent `low` applied, observed; main session `medium` (see item 1) |
| `tools` | honoured, observed (system request lists exactly them; `Agent` as a tool name works) |
| `omitClaudeMd: true` | subagent: honoured, observed (no `# Global rules` in `plug:worker`'s or the project `pworker`'s transcript; the first run's `plug:worker`, without the field, had it); main session: not applied |
| `isolation: worktree` | honoured, observed (see item 5) |
| `background: false`, `maxTurns`, `skills`, `memory`, `color` | accepted with no WARN; not exercised in a probe. `skills` and the rest: docs only |

Note on `omitClaudeMd`: the first worker (without it) had `# Global rules` in its transcript; the rerun worker (with it) had none. So the field has an effect in a plugin subagent.

A plugin agent's `name` is the file's `name:` (or the file name): the Agent tool and `--agent` take `<plugin>:<name>` (item 5).

## 3. Guards from the plugin's `hooks/hooks.json`

- **observed**: plugin hooks run in the untrusted scratch folder, for the main session and for subagents. (Trust gates the repository's own hooks and agent-file hooks, not a `--plugin-dir` plugin; not tested from a trusted folder.)
- **observed**: the hook input names the caller. Main-session agent: `agent_id: null`, `agent_type: "plug:lead"`. Subagent: `agent_id: "<id>"`, `agent_type: "plug:worker"` (a project-file agent: `"pworker"`). The d.ts agrees (2.1.353): `agent_id` is present only inside a subagent; `agent_type` is present in a subagent, or on the main thread of an `--agent` session.
- So a guard script can limit itself: read `agent_type` from stdin, exit 0 for agents it does not govern. No agent-scoping field was found: the `matcher` matched the tool name (`Read|Write` fired). I searched the binary for a matcher or field that selects an agent and found none: not found, not proof. (The agent-file `hooks:` block is the engine's own scoping, and it is ignored for plugin agents.)
- **observed**: `onFailure: "block"` works in plugin `hooks.json`. A hook `python -I -S -c "import sys; sys.exit(1)"` with `onFailure: block` stopped the `Write`; the debug log says `Hooks: PreToolUse command hook failed; blocking (onFailure: "block")`. Without it, status 1 would be a non-blocking error.
- **observed**: exit status 2 also blocks, so a missing script run through python (exit 2) blocks by itself.
- Every guard in the plugin governs every agent in the session, the lead and the user's own subagents among them. All roster guards fire for all agents unless the script returns early on `agent_type`.
- Plugin MCP servers (`.mcp.json`) are session-wide. **observed**: the plugin's `srv` started with the session (`MCP server "plugin:plug:srv"`, marker file written) whichever agent ran. A per-agent server (live-checker's browser, platform-scout's Microsoft Learn) cannot be scoped by the agent file; its tool name would be `mcp__plugin_<plugin>_<server>__<tool>` (docs) and an agent's `tools` list could name or leave it out (not probed).

## 4. Lead settings inside the plugin

- **observed**: a plugin `settings.json` holding `agent`, `skillOverrides`, `model`, `worktree.baseRef`, `env` loaded, and the log says `Cached plugin settings with keys: agent`: only `agent` survived. The binary also names `subagentStatusLine` as a plugin setting (read, binary strings: `subagentStatusLine is deprecated in favor of mods and will stop working in a future release`).
- **observed**: `agent` works without `--agent` (the session ran as `plug:lead`), and prints on stderr: `Plugin "plug" set this session's agent. That will stop working in a future release: set `agent` in your own settings or pass --agent.` The binary: `A plugin's `agent` setting is deprecated and will stop applying in a future release.`
- So `skillOverrides`, `enabledPlugins`, `worktree.baseRef`, `model`, `permissions` and `env` cannot come from a plugin; `--settings` stays. I did not probe each dropped key's effect; the single `keys: agent` line is the evidence. Later: the engine's own docs page on plugin settings was not found in my fetches.

## 5. Names

- **observed**: `Agent` with `subagent_type: "worker"` failed (`worker` is not a valid type); `plug:worker` ran. So a plugin agent is `<plugin>:<name>` everywhere (`agent_type` in hooks too). A project-file agent is bare (`pworker`). The docs agree: `@agent-my-plugin:security-reviewer`; a subfolder adds a segment (`my-plugin:review:security`).
- **observed**: `isolation: worktree` on a plugin agent created a worktree for the call: `Created agent worktree at ...\work\.claude\worktrees\agent-<agentid> on branch: worktree-agent-<agentid>`, then `Removed agent worktree` after the run (no change made). The worktree and branch are named by agent id, not plugin or agent name. With no `origin`, `[worktree] fetch of origin/main failed — basing worktree on local HEAD` (so `baseRef` was not tested; it cannot be set from a plugin anyway).
- `ListAgents`: the string appears once in the binary as a tool name; not exercised, so not known how it names a plugin agent.
- The engine's `claude plugin validate` reserves the names `claude-*`: a project plugin cannot be called after `claude-setup` (the repo's CLAUDE.md says so).

## What breaks if a setup moved today

1. Every guard on an agent file's `hooks:` (`git_guard.py builder|merger|scout`, `notes_guard.py`, `check_edit.py`) stops running: ignored with only a WARN in the debug log. They must become `hooks/hooks.json` entries, which fire for all agents and the lead; each script needs an `agent_type` check (names become `<plugin>:<agent>`; the merger and the builders' scripts must early-exit for the others), and `agent_id` null tells the lead's own calls. Keep `onFailure: "block"`.
2. `mcpServers` in `live-checker.md` and `platform-scout.md` stops: servers go to `.mcp.json` and start in every session including the lead's (the lead "has no browser tool" rule breaks unless the lead's `tools`/`disallowedTools` exclude them).
3. `permissionMode` on any agent is lost (agents run in the session's mode).
4. A lead's `initialPrompt` is lost; `--agent <plugin>:lead` alone does not run a first turn.
5. `omitClaudeMd` keeps working for subagents (merger, verifiers) but never applied to the main session in either place.
6. The lead's `--settings` file (`skillOverrides`, `worktree.baseRef`, plugin enables, model) must stay: a plugin `settings.json` cannot carry them, and its `agent` key is deprecated: the `lead` command keeps passing `--agent <plugin>:lead`.
7. All spawn instructions and tests that name agents (`subagent_type: merger`, `tests/test_roster.py`, briefs) need the `<plugin>:` prefix.
8. A plugin named for a product in this repo must avoid `claude-`.

## Not found, not probed

- A hook matcher or field that selects an agent: searched the binary for agent-type matcher text, found none.
- Whether plugin hooks and MCP servers need workspace trust when the plugin is from a repository folder via `--plugin-dir` (probed untrusted: they ran).
- `skills:` preload, `maxTurns`, `memory`, `background` in a plugin agent: docs only.
- Whether 2.1.353 differs: the binary was 2.1.354 only.
- Leftovers: real-config probe transcripts under `~/.claude/projects/C--Users-Home-Office-AppData-Local-Temp-claude-s-095010093805-scratchpad-agentplug-work`; I did not read `enabledPlugins` and the known marketplaces before the probes, so a diff is not possible.
