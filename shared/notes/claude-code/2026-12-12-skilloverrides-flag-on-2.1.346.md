# skillOverrides: user-level off, --settings flag on (2.1.346, 2026-12-12)

Method: scratch CLAUDE_CONFIG_DIR (user settings.json with `skillOverrides` zz-probe-a and zz-probe-b "off", two scratch user skills), `claude -p --model haiku --permission-mode dontAsk --allowedTools Skill`, Claude env vars stripped. Flag file: `{"skillOverrides":{"zz-probe-a":"on"}}`. Real settings untouched. Git Bash needs MSYS_NO_PATHCONV=1 for a `/name` prompt.

1. **observed**: the flag-file "on" turns the user-level "off" back on for that session.
   - Listed: with the flag, the model lists zz-probe-a (not zz-probe-b); without, NONE.
   - Skill tool: with the flag it returns PROBE-a-RAN. Without the flag: "Skill zz-probe-a is disabled for model invocation in skillOverrides settings." zz-probe-b (still off) gets the same error.
   - `/zz-probe-a` with the flag: PROBE-a-RAN. Without: "Skill "zz-probe-a" is disabled via skillOverrides. Remove the override ..." So off blocks the user's `/name` too.
   - **read**, binary schema text: values are "on", "name-only", "user-invocable-only", "off" ("Absent = on"). **observed**: `"enabled"` is rejected, and the whole flag file fails to load: "(skillOverrides.zz-probe-a): Invalid value. Expected one of: "on", "name-only", "user-invocable-only", "off"".
2. **observed**: `--agent probe` with `initialPrompt: "/zz-probe-a"` runs the skill with the flag on (PROBE-a-RAN). Without the flag it ran the prompt and hit the "disabled via skillOverrides" error. (Print mode.)
3. **observed**: sessions without the flag hide it from the model's listing (NONE) and refuse Skill and `/name`. **Not proven**: the interactive /skills menu (print mode leaves it out; no demo run). **read**: the binary text "Re-enable it in /skills" suggests the menu shows off skills as togglable.
4. **observed**: a subagent spawned from the flagged session (tools: Skill) invoked zz-probe-a and got PROBE-a-RAN. The same subagent in an unflagged session got the "disabled" error. So the flag-level override is inherited.
5. Other lever, **observed**: a `--plugin-dir` plugin's skill exists only in the session started with it, namespaced (`zzplug:zz-probe-c` listed with the flag; NONE without). A name-collision-free alternative, but renames the skills and moves them out of `~/.claude/skills`. Agent frontmatter `skills` is ignored in --agent mode (prior wiki note); not re-probed. No per-agent skill scope found in the binary.

Unknown: the /skills menu look; behaviour with `enabledPlugins`/designer-settings merging (designer-settings.json keys merge with the same flag file, only one `--settings` per launch assumed).
