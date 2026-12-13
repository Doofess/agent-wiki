# Turning off Claude artifacts (claude-artifacts MCP, Artifact tool, artifact-* skills)

Engine 2.1.346 (`claude.exe` in `~/.local/bin`, 309195424 bytes), 2026-12-13, Windows. Scout notes, nothing changed outside the probe scratch folder (deleted scripts; json/logs left in the session scratchpad `art-probe/`).

## 1. Where claude-artifacts comes from (observed)
- Built-in server, not a claude.ai connector, not a plugin. Debug log of a probe: `MCP server "claude-artifacts": Initializing HTTP transport to https://api.anthropic.com/api/artifacts/mcp`, with `hasAuthProvider:false`.
- It loaded with the user's real `~/.claude/settings.json` (`disableClaudeAiConnectors: true`) in force. So `disableClaudeAiConnectors` does not touch it (observed, probe `b1`). Refuted as a connector.
- Gate, from the debug line `Artifacts MCP server not added: artifact_tool_off (<reason>)` (binary reason strings at offset ~110351332: `sdk_default_off`, `surface_excluded`, `admin_policy`, `growthbook_off`, `subscription_ineligible`, `nested_child_session`, `org_policy_*`, ...; `artifact_tool_off`, `feature_flag_off`, `tengu_artifact_mcp_laptop_entry_skipped` at ~110868232-265).
  - `claude -p` without `CLAUDE_CODE_ARTIFACT=1`: `artifact_tool_off (sdk_default_off)`, so the server is absent. With `CLAUDE_CODE_ARTIFACT=1` it connects (all probes below set it, to make the server present). Interactive sessions on a paid claude.ai login get it by default.
  - Switch reasons: `(switched_off)` for the settings key / env var, `artifact_tool_denied (deny_rule)` for a deny rule.
- Binary strings (offset 114899328): `Ignored: Artifacts are turned off here (the enableArtifact setting, CLAUDE_CODE_DISABLE_ARTIFACT, or a deny rule on Artifact), so this server, which connects to Artifacts, is not connected`. Settings keys `disableArtifact` and `enableArtifact` listed at 106379996-106380011; env name `CLAUDE_CODE_DISABLE_ARTIFACT` at 106322385.
- Docs agree (read, https://code.claude.com/docs/en/artifacts, section "Disable artifacts", fetched today): `/config` Artifacts row writes `"enableArtifact": false` to user settings; the file key; deprecated `"disableArtifact": true`; env `CLAUDE_CODE_DISABLE_ARTIFACT=1`; `Artifact` in `permissions.deny`. "Once you turn artifacts off in a --settings file or with CLAUDE_CODE_DISABLE_ARTIFACT, or managed settings, no settings file turns them back on."

## 2-3. Probe matrix (observed; `claude -p --model haiku --permission-mode dontAsk --allowedTools Read --disallowedTools Agent`, probe env stripped, `CLAUDE_CODE_ARTIFACT=1`, settings through `--settings <file>` on top of the real user settings)

| Switch | claude-artifacts server | mcp__claude-artifacts__* tools | built-in `Artifact` tool | artifact-* skills (design, diagramming, capabilities) | "MCP Server Instructions: claude-artifacts" in context |
|---|---|---|---|---|---|
| none (baseline) | connected (343 ms) | ~40 listed (publish_version, read_artifact, guide, db_*, ...) | not listed | n/a in -p run (model said none) | YES |
| `{"enableArtifact":false}` | not added (switched_off) | gone | gone | gone | NO |
| `{"disableArtifact":true}` | not added (switched_off) | gone | gone | gone | NO |
| env `CLAUDE_CODE_DISABLE_ARTIFACT=1` | not added (switched_off) | gone | gone | gone | not asked; same path |
| `permissions.deny: ["Artifact"]` | not added (artifact_tool_denied, deny_rule) | gone | gone | STILL listed (3) | NO |
| `permissions.deny: ["mcp__claude-artifacts__*"]` | still connects | hidden from the list | an `Artifact` tool APPEARS (fallback) | still listed | YES, instructions still in context |
| `permissions.deny: ["mcp__claude-artifacts"]` | still connects | hidden | `Artifact` appears | still listed | not asked |
| `disabledMcpServers: ["claude-artifacts"]` in --settings | still connects, tools listed | listed | no | no | not asked |

- Subagents share the session's settings and tool set, so a user-level switch covers them (read; not probed separately).
- `disabledMcpServers` is not a settings key (only an internal field name near offset 106903466); the probe had no effect. `/mcp` disable writes per-project state in `~/.claude.json`; NOT probed (would change config). Unknown whether `/mcp` lists the built-in server.
- The skills: `artifact-*` vanish only with the artifact switch (key, env), not with the Artifact deny rule. No `skillOverrides` needed then. If the user wants only the skills gone, `skillOverrides` key names were not tested (the skill names seen in print mode: `artifact-design`, `artifact-diagramming`, `artifact-capabilities`; interactive mode has more `artifact-*`, not enumerated here, and the user-level template's "no override reaches a plugin skill" is a separate question).

## 4. Side effects
- With `enableArtifact:false` the system prompt's session scratchpad directory line goes away: baseline reported `...\Temp\claude\<hash>\<session>\scratchpad`; with `enableArtifact:false` or `disableArtifact:true` the model reported the cwd instead (observed). Matches open issue "enableArtifact: false also disables the scratchpad directory" (claudeissues.com/issue/93746, reported on 2.1.186, read via search snippet, not opened). Consequence for this repo: agents lose the per-session scratchpad convention, which the lead's briefs and the scout rules lean on. Check before rolling out.
- Gone with it: the `Artifact` tool, `/artifacts`, `Ctrl+]`, the design-sync / `/design` artifact path (read from docs), comment watching.
- Does not touch the claude.ai connectors (`claude.ai Claude Docs` etc.); those need `disableClaudeAiConnectors` / `ENABLE_CLAUDEAI_MCP_SERVERS`.

## Recommendation
User level `~/.claude/settings.json` (and the template `settings.json`): `"enableArtifact": false` (same as `/config` Artifacts row off, same effect as the env var). Do not use `permissions.deny` on `mcp__claude-artifacts__*` (leaves the server connected, its instructions in context and swaps in the built-in Artifact tool); deny `Artifact` alone leaves the artifact-* skills. Open: scratchpad side effect above; the `/mcp` disable route; interactive skill list.

---
# Follow-up (same day, 2.1.346): keep the scratchpad, lose the artifacts

Probes as above (`claude -p --model haiku --permission-mode dontAsk`, `CLAUDE_CODE_ARTIFACT=1`, real user settings under `--settings <file>`), observed. Scratchpad = the "Scratchpad directory" path the model reports from its system prompt; kept = a `...\Temp\claude\<hash>\<session>\scratchpad` path, lost = the model says there is no such line.

| Route | Scratchpad | Server / tools / instructions | artifact-* skills |
|---|---|---|---|
| baseline | kept | all present | n/a in -p |
| `permissions.deny: ["Artifact"]` | KEPT | gone (`artifact_tool_denied (deny_rule)`; instructions NO; tools NONE) | still listed: artifact-design, artifact-diagramming, artifact-capabilities |
| `deny: ["Artifact"]` + `skillOverrides {artifact-design, artifact-diagramming, artifact-capabilities: "off"}` | KEPT | gone | gone (NONE) |
| `skillOverrides` of those three alone | kept | server still on | not provable: baseline already showed no skills in -p |
| `env.CLAUDE_CODE_DISABLE_ARTIFACT=1` in settings | LOST | gone (switched_off) | gone |
| `enableArtifact:false` / `disableArtifact:true` (earlier) | LOST | gone | gone |

1. Deny `Artifact` keeps the scratchpad and removes server, tools and instructions (observed).
2. Skill names in the binary: `artifact-design` at offset 109940052, `artifact-diagramming` 106586360 and `artifact-capabilities` 106586380 (adjacent bare strings, 106586060 region); other `artifact-*` hits (artifact-asset, -attached, -chat, -files, -html, -layout ...) are internal ids, not skills as far as the text shows. With deny, the three listed in -p; adding `skillOverrides` with those bare names removed all three (deny vs deny+override, observed). Print mode shows only these three, so any interactive-only `artifact-*` skill (earlier note: "the `artifact-*` ones") is unproven: check in an interactive session (`/skills` or the skill-name check in CLAUDE.md, interactive).
3. Env var in settings `env`: scratchpad LOST (observed), same as the settings key.
4. Condition not recovered from text: the binary is minified. Found only the names `isScratchpadEnabled` (offset 110402468, inside a message string `isScratchpadEnabled: ensureScratchpadDir failed`), `tengu_scratchpad_path_type` and `CLAUDE_CODE_HOST_SHORT_SCRATCHPAD`. Evidence for the dependency is behavioural: the line goes with the artifact switch (settings key, env var), not with the deny rule, matching upstream issue claudeissues.com/issue/93746 (read via search). Probable reading: the "switched off" gate (keys/env) also disables the scratchpad; the deny rule is a separate path that does not.
5. Subagent: probe with `deny: ["Artifact"]` + the three skill overrides, one general-purpose haiku Agent call. Its self-report: scratchpad path present (`...\Temp\claude\<hash>\<session>\scratchpad`), no claude-artifacts or Artifact tool, no artifact skills, no MCP instructions section. Debug log: `Artifacts MCP server not added: artifact_tool_denied (deny_rule)`. Observed, self-report only (tool list).

## Recommended route
User-level settings:
```json
{
  "permissions": { "deny": ["Artifact"] },
  "skillOverrides": { "artifact-design": "off", "artifact-diagramming": "off", "artifact-capabilities": "off" }
}
```
Scratchpad kept, server/tools/instructions gone, subagents covered. Caveats: skillOverrides merge key by key with the template's (never repeat template keys); any interactive-only artifact-* skills beyond the three are unchecked; `Artifact` deny means the `/artifacts`, Ctrl+] features may still show UI (not probed). Probe scripts and logs: scratchpad `art-probe/` (disposable).
