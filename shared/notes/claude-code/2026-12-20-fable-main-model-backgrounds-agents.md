# A Fable main model backgrounds a demo's Agent call even with fork mode off (Claude Code 2.1.353, 2026-12-20)

Answer: `-ForegroundAgents` did its job (`CLAUDE_CODE_FORK_SUBAGENT` "0" in the demo's settings env). The run backgrounded because the demo's MAIN model was Fable: `~/.claude/settings.json` had `"model": "fable"` when the live-checker ran (22:21 local), and the install of 54f0954 (22:45) put the template's `"model": "opus"` back. With a Fable main model the engine starts an Agent call in the background unless the model passes `run_in_background: false`. Fork mode is a second, separate cause.

## Evidence
- **observed** the live-checker's own transcript (`...\subagents\agent-af694bba7e01debbd.jsonl`, 22:21): its `grep -n model ~/.claude/settings.json` printed `17:  "model": "fable"`, and its report says "the demo's default model is Fable 5.2". It ran `capture.ps1 -Worktree <a24b7df worktree> -Tools -ForegroundAgents -NoStatusLine -Background ... -Then "use the Agent tool with subagent_type general-purpose and model fable, telling it to read livecheck-hold.txt ..."`.
- **observed** its demo transcripts (`~/.claude/projects/C--dev-livecheck-scratch-claude-setup-lead-e0c0-fa/`): main `message.model` `claude-fable-5-2`; the Agent call had no `run_in_background`; result "Async agent launched successfully"; the subagent's `.meta.json`: `"requestShape":"background","requestNonInteractive":true,"launchedOnNamedModel":true`. The Agent schema there DID offer `run_in_background` ("Agents run in the background by default ... Set to false only when your very next action depends on this agent's result"), so fork mode was off (fork on drops the parameter).
- **read** capture.ps1 lines 804-810: `if ($ForegroundAgents) { Set-DemoEnv 'CLAUDE_CODE_FORK_SUBAGENT' '0' }`, unchanged by #473 (7d80404) and #474 (54f0954) (`git diff 9499c7b 54f0954` on the file shows no fork or env change). `~/.claude/settings.json` env holds only NATIVE_CURSOR and ENABLE_PROMPT_SUGGESTION; nothing overrides the demo's env. The template `model` is `opus`.

## Reproduction (observed; this PC, `capture.ps1 -Tools -ForegroundAgents`, dontAsk, same `-Then` as above, main model Opus 5.5 unless noted)
| Run | Main model | Prompt asks | Agent call | Subagent meta |
|---|---|---|---|---|
| a | opus (user setting) | fable subagent, hold | no `run_in_background` | foreground, `requestNonInteractive:false`; "Running Subagent ... (ctrl+b to run in background)" |
| b | opus | + "and run_in_background false" | `run_in_background:false` | foreground |
| c | opus, e0c0's exact flags (`-Worktree -NoStatusLine -Background #0C0C0C`) | as a | none | foreground |
| d | Fable 5.2 (`ANTHROPIC_MODEL=fable` set in the capture's launching process; wt hands it on) | as a | none | `background`, `requestNonInteractive:true`; row ends `Backgrounded agent`; turn ended with "Waiting for 1 background agent to finish" (no hold) |
| e | Fable 5.2 | as b | `run_in_background:false` | foreground, held |
So: not the Fable subagent (`model: fable` on the call, c), not the worktree, `-Background` or `-NoStatusLine` flags (c); the main model's being Fable, with the model not passing `run_in_background:false`, is the trigger (d), and the explicit `false` beats it (e). Opus as main model passed foreground without being asked (a, c).
Pictures: scratchpad `...\095010093805\scratchpad\fg\{a,b,c,d,e}.png`, logs beside.

## What a demo should do
1. Keep `-ForegroundAgents` (fork off still needed: `2026-12-20-agent-call-background-fork-mode.md`).
2. Have the `-Then` say the call must be foreground: "... with run_in_background false" (e). It worked with Fable as main and with Opus.
3. Or take the main model off Fable: the user's `model` setting (here the install had since reset it to `opus`); a demo has no `-Model` and `-Flags` takes none. Check `~/.claude/settings.json` `model` before a Fable-subagent check, and the banner's model in the picture.
Suggested for the skill (not done, repo unchanged): in "Foreground agents", say a Fable main model backgrounds the call past `-ForegroundAgents` and the prompt then names `run_in_background false`.

## Unknown
Why the engine picks background for Fable main (binary code is not greppable; only `requestShape`, `requestNonInteractive`, `launchedOnNamedModel` and the prompt strings are). Whether it is Fable alone or any model of that request path (not tried: other models). Whether Fable main with fork mode ON differs (not probed). The probe used `ANTHROPIC_MODEL`, which a demo's own settings do not set; a demo launched with the user's setting at `fable` behaves the same as shown by the live-checker's run.

## Leftovers
Real-config probes: transcripts under `~/.claude/projects/C--dev-livecheck-scratch-scout-fg-{a..e}`; scratch folder removed; `enabledPlugins` and `known_marketplaces.json` unchanged (marketplaces file mtime 21:21, before the probes).
