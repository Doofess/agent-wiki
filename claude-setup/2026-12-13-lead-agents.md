# 2026-12-12/13 lead agents: the grilling's decisions

On 2026-12-12 the user reported the designer's five skills listed in a Marshell session (screenshot in the lead's session) and asked for focused context: each session loads only what its job uses. A grilling (Q1 to Q31, in the lead's session of 2026-12-12 and 2026-12-13, at `Doofess/claude-setup@f9320bc`) reached the shared understanding below; the user confirmed it on 2026-12-13, with an ADR (`docs/adr/0001-lead-agents.md`, uncommitted in the main checkout at that date). Engine facts: the four 2.1.346 notes cited from [the designer agent page](2026-12-04-designer-agent.md).

## Decisions (2026-12-13)

1. User level keeps the template's status bar, theme, bypassPermissions, compaction and the 10 skill trims; it adds `disableClaudeAiConnectors: true` and turns Matt's plugin on (official plugin, every CLI session). claude-setup's `.claude/settings.json` is deleted.
2. Global skills: `chief-of-staff`, `advisor-switch`. The global rules stay but for the Scope line: `## The lead` binds a lead agent session, or a plain main session only in a project without a lead agent.
3. Each project gets a lead agent in its own repo: `.claude/agents/<name>.md`, `.claude/<name>-settings.json` and a project plugin in `.claude/plugin/` (skills named `<project>:<skill>`, like Matt's). The roster stays in `.claude/agents/` (plugin agents lose hooks and MCP servers); session-wide items go in the lead's settings file. Skills only the roster uses stay in the project plugin, listed in the lead (Q31).
4. `.claude/settings.local.json` stays for the advisor and shared memory; lead settings files never set those keys.
5. One `lead` command in every shell: finds the repo's single `.claude/<name>-settings.json` and runs `claude --agent <name> --settings <file> --plugin-dir <project plugin> --plugin-dir <lead plugin>`, passing typed arguments on; none or several stops with a one-line message.
6. claude-setup's plugins live in the clone and load by `--plugin-dir`: the lead plugin (`plugins/lead/`, `pre-merge-review` with the gate as a plugin hook, fail-open) and the designer plugin (`plugins/designer/`, the designer, the design critic and the five skills as `designer:*`, Recraft in the plugin's MCP file; the `designer` launcher sends `/designer:loop` as the first turn; logo-design and frontend-design stay off at user level).
7. `install.ps1 -Project` reads the lead settings file; `setup-check` moves into claude-setup's project plugin.
8. The user-level `pre-merge-review` and `gate.py` stay until the user confirms Marshell (Airport is the same project, an alias) and omnichannel-platform have moved, each through a ticket in its own repo; Marshell's ticket also moves its `marshell` skill.
9. Out of this spec: the status bar port into the mod (decided 2026-12-06, [page](2026-12-06-light-mode-and-mod-status-bar.md)), which the user asked on 2026-12-13 to take up next, and moving `## The lead` out of the global rules.
10. Glossary (uncommitted in the main checkout, 2026-12-13): Designer toolset, Lead agent, Lead launcher, Lead plugin, Project plugin; Global layer, Team lead, Project toolset and Matt's plugin reworded.

## Next

Case pass, then `/mattpocock-skills:to-spec` (typed by the user), the manifest-only pull request, `to-tickets`.

## Facts after the case pass (2026-12-13)

- `Doofess/marshell` and `Doofess/omnichannel-platform` protect `main` with an active ruleset (`gh api repos/<r>/rulesets`, 2026-12-13); claude-setup's protection is branch protection.
- The designer as a plugin agent (2.1.346, [note](../shared/notes/claude-code/2026-12-13-designer-as-plugin-engine-facts-2.1.346.md)): `tools:` must name `Agent(designer:design-critic)`; the plugin's Recraft server is `plugin:designer:recraft`, its tools `mcp__plugin_designer_recraft__*`, and it needs its own `/mcp` sign-in once per PC; `/designer:loop` as the positional prompt runs as the interactive first turn.
- The case pass (a fresh Plan agent, 2026-12-13) returned 41 open cases; the lead put them to the user as C1 to C37.
- On 2026-12-13 the user answered "yes to all" to C1 to C37, each as the lead recommended in the session: notably the Scope line keyed on a session started by `lead` (C1); a plain session in a lead project does the ask directly and points lead work at `lead` (C3); a project keeps a `.claude/settings.json` only for protections every session needs (C9); the lead and designer plugins load from copies the install takes from main, not the clone's working tree (C16); `lead` refuses worktrees and typed `--settings`/`--agent`/`--plugin-dir` (C17, C29); Matt enabled by `claude plugin enable --scope user`, not the template (C28); the 2026-12-09 ruling keeping `disableClaudeAiConnectors` out of the template is overruled (C33); the lead agent sits outside the 11-agent roster (C34); `live-check` moves into the project plugin (C35); the retirement of the user-level `pre-merge-review` is a planned entry and a blocked ticket filed now (C27). The full list is the lead's round in the session; `to-spec` writes every answer into the spec.
