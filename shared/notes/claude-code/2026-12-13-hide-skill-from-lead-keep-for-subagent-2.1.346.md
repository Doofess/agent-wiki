# Hiding a skill from the main session but not from a subagent's preload (2.1.346, 2026-12-13)

Method: scratch `CLAUDE_CONFIG_DIR` (credentials copy, deleted after), scratch plugin `zzh` loaded with `--plugin-dir`, project skills `ps-*`, project agents `subpre` (tools: Read, `skills:` all of them) and `subskill` (tools: Skill), `claude -p --model haiku --permission-mode dontAsk`, Claude env stripped, `--settings` flag file per run. The main model's listing was read from the transcript's `skill_listing` attachment (ground truth, not the model's word); preload from the debug log (`[Agent: subpre] Preloaded skill ...` / `Warning: Skill ... not found`) plus the markers the subagent quoted. Real `~/.claude` and repos untouched.

## Result table (all **observed**, 2.1.346)

| Skill kind | Setting | Main listing | Subagent preload via `skills:` | Subagent Skill tool |
|---|---|---|---|---|
| plugin skill (`--plugin-dir`, `zzh:x`) | `skillOverrides` any value, any key form, any scope | NO EFFECT: full entry (~190 chars) for name-only, user-invocable-only and off | preloaded | works |
| non-plugin skill (`.claude/skills`) | `name-only` | name only (`- ps-name`, 9 chars vs 182) | preloaded, body reached subagent | works |
| non-plugin skill | `user-invocable-only` | nothing | "not found", no body | "disabled for model invocation in skillOverrides settings" |
| non-plugin skill | `off` | nothing | "not found", no body | same error |
| plugin skill | frontmatter `disable-model-invocation: true` | nothing | "not found", no body | "cannot be used with Skill tool due to disable-model-invocation" |
| plugin skill | frontmatter `user-invocable: false` | full entry (still listed) | preloaded | works |
| any skill | `permissions.deny: ["Skill(<name>)"]` | full entry, unchanged | preloaded (body reached subagent) | "Skill execution blocked by permission rules" |

## Findings

1. **skillOverrides does not touch plugin skills** (observed). Keys tried in the flag file: `zzh:zs-off`, bare `zs-off`, `zs-off@zzh`, `zzh@inline:zs-uio`, `zzh/zs-off`, `/zzh:zs-on`, `zzh@zzh:zs-uif`, `zzh:zs-*`, `zzh:*`, `zzh`; also the qualified keys in the user settings file and in `.claude/settings.json`. The listing never changed, and the Skill tool ran the "off" skill (BODY-MARKER returned). A control key in the same file (`dataviz: off`) removed that built-in from the listing, so the file was loaded. Matches the open issues that report plugin-namespaced keys as silent no-ops (web search, not fetched). So the lead's plugin skills cannot be shrunk or hidden with `skillOverrides` here, and `name-only` is no help for the live-check plan.
2. **For a non-plugin skill, only `name-only` keeps preload alive.** `user-invocable-only` and `off` make `skills:` preload fail ("not found"), as on 2.1.332 (prior note 2026-11-30-setup-review-r1-engine-facts-2.1.332.md section 7); that is re-confirmed on 2.1.346. A `disable-model-invocation: true` skill is also "not found" for preload (plugin skill, observed).
3. **Cost** (observed, total input tokens of a "Say OK" run, same everything else): flag with `ps-name` name-only, `ps-uio`/`ps-off` off and `ps-on` full = 30089; with `ps-on` off too = 30027 (so a full 182-char entry ~62 tokens, a name-only entry ~3); no override = 30272. Rule of thumb: ~3 chars per token.
4. **Lever that does shrink every skill, plugin ones too: `skillListingMaxDescChars`** (setting name read in the binary string table; observed). `{"skillListingMaxDescChars":30}` in the flag file cut each entry to 30 chars plus an ellipsis; total listing 1675 chars for 36 skills (was ~17000), 30272 -> 25143 input tokens (-5129). It is global, so the lead's own skills lose their trigger text too; pick a value that still lets the lead choose its skills (not probed: 60 to 100). `skillListingBudgetFraction` also exists in the schema; not probed.
5. **Permission deny hides nothing but stops the lead calling it**: `Skill(name)` deny leaves the listing as is, blocks the main Skill tool, and leaves subagent preload working. Useful only as a guard, not for the listing cost.
6. **Agent `tools:` scoping**: `tools: Read, Agent, Skill(ps-on), Skill(zzh:zs-on)` on a `--agent` main session did NOT restrict the Skill tool or the listing (it called `zzh:zs-off` and `ps-name`; listing still full, 17035 chars). A subagent's `tools:` list without `Skill` still carries no listing and keeps preload (prior note, section 7; not re-probed here).
7. Not found: any per-agent skill scope, and any frontmatter field that hides a skill from the main listing but keeps it preloadable. Binary text searched: `skillOverrides`, `skills allowlist` ("... is not in this session's skills allowlist", likely an SDK option; `claude --help` shows only `--disable-slash-commands`), `skillListing*`.

## Consequence for the project-plugin plan

Plugin skills the lead never uses will stay in its listing at full size, and no `skillOverrides` value fixes that. Workable options: (a) keep `live-check`-type skills out of the plugin and give them a `tools:`-restricted subagent only if they live as non-plugin skills with `name-only` (3 tokens in the lead's listing, preload works); (b) shorten their `description:` text (the cost is that text) or lower `skillListingMaxDescChars`; (c) put the preloaded content in the agent body instead of a skill.

## Unknown
- `skillListingMaxDescChars` at 60 to 100, and `skillListingBudgetFraction`.
- The interactive /skills menu for plugin skills (print mode only).
- Whether an installed (marketplace) plugin, rather than `--plugin-dir`, honours overrides; the docs/issue text says plugin skills are not covered either way.

Scratch files: `C:\Users\Home Office\AppData\Local\Temp\claude\s\179338465480\scratchpad\skillhide\` (flag files, logs t*.log, run.sh); credentials copy deleted.
