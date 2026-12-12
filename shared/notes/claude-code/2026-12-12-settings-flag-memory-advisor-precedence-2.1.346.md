# --settings file vs settings.local.json: memory dir, advisor, precedence, plugin dirs (2.1.346, 2026-12-12)

Follows 2026-12-12-settings-flag-plugins-subagents-2.1.346.md and 2026-12-12-skilloverrides-flag-on-2.1.346.md (not re-proved).
Method: scratch `CLAUDE_CONFIG_DIR` (empty settings, credentials copy deleted afterwards), `claude -p --model haiku --permission-mode dontAsk`, Claude env vars stripped (incl. CLAUDE_CODE_PLUGIN_DIRS), `--debug-file`. Real `~/.claude`, repo and wiki untouched. All **observed** unless marked.

## 1. autoMemoryDirectory from a flag file: works
Flag `{"autoMemoryDirectory":"C:/.../mem1"}`, folder `mem1/MEMORY.md` holding `FLAGMEM-ALPHA`: the session quoted that word and named `...\mem1\` as its memory directory.

## 2. advisorModel from a flag file: works
Flag `{"advisorModel":"opus"}`: debug `[AdvisorTool] Advisor model: opus` then `Server-side tool enabled with claude-opus-5-5`; the tool list gained `advisor`. Without the flag the list had no `advisor` (the log still has one `Server-side tool enabled ... opus` line there, so judge by the tool list or the `Advisor model:` line). `fable` also took effect (`claude-fable-5-2`).

## 3. Flag vs `.claude/settings.local.json`: the flag wins, for both keys
- memory: local `memL` (word LOCALMEM-BRAVO) alone -> memL; local memL + flag mem1 -> mem1 (FLAGMEM-ALPHA).
- advisor: local fable + flag opus -> `Advisor model: opus`; local opus + flag fable -> `Advisor model: fable`.
So `--settings` outranks local, as docs say; a leftover local file is harmless while the flag sets the key, but it still applies for any key the flag omits. advisor-switch's `advisor.py` writes only `settings.local.json`; a flag file with `advisorModel` would override that switch, so the switch would need to edit the flag file (or the flag file must omit the key).

## 4. Plugin dirs
- User-level `env.CLAUDE_CODE_PLUGIN_DIRS` = A, plus `--plugin-dir B`: both load (`pla:sa`, `plb:sb`).
- `--settings` file with `env.CLAUDE_CODE_PLUGIN_DIRS` = C while user-level = A: only C loads (`plc:sc`); A is gone. The flag value REPLACES the user value (env block key-by-key override), it does not add.
- Flag env C + `--plugin-dir B`: C and B load.
- Two dirs in one env value on Windows: separator `;` works (`C;B` -> `plc:sc`, `plb:sb`).

## 5. Plugin skill in agent `skills:` and positional slash prompt
- Subagent: project agent `.claude/agents/ag.md` with `skills: [plb:sb]`, plugin from `--plugin-dir`: debug `[Agent: ag] Preloaded skill 'plb:sb'`, and the subagent quoted the skill body. Works.
- Same agent as main session (`--agent ag`): NOT preloaded (the model saw only the listing line of `plb:sb`, "body not preloaded"), matching the earlier notes. The lead cannot get a skill body by agent frontmatter.
- `claude -p --agent ag2 --plugin-dir plb "/plb:sb"`: ran the skill (reply `TOKEN-b`). Without `--plugin-dir` the same prompt answered that `/plb:sb` "isn't installed in this session". So a plugin-namespaced slash prompt works as a positional prompt with `--agent`, print mode.
- Interactive first turn from the positional `/plb:sb`: NOT checked. A scratch-config demo (own launcher, `--agent ag2 --plugin-dir ... /plb:sb`) stopped at the folder-trust prompt (scratch config has no trust record for `C:\dev\livecheck-scratch\ip`); left unanswered, demo stopped via stop-demo. One launcher gotcha: an array passed as `-Extra` through `pwsh -File` arrives as one string (`--agent` "argument missing"); call the script with `&` instead.

## Unknown
Interactive slash positional prompt; interactive memory/advisor from a flag (print mode only); whether `/advisor` typed in a session with a flag-set advisorModel writes back to a settings file (not probed).

Cleanup: credentials copy deleted, `C:\dev\livecheck-scratch` emptied, demos stopped. Scratch files stay in the scratchpad `sf` folder.
