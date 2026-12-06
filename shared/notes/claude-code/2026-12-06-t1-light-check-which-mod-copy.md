# #231 T1 light-mode live check: which session-cards copy loaded, who draws what

Engine 2.1.337, 2026-12-06. Scout: engine-scout. Nothing in the repo, worktree or settings changed. Probe scratch: `...\scratchpad\pd-probe\`.

## 1. Which copy loaded: the worktree's (0e6e6a6) only (observed, by a probe that reproduces the setup)

- The user's own `~/.claude/settings.json` has `env.CLAUDE_CODE_PLUGIN_DIRS = C:/dev/claude-setup/mods/session-cards` (main), set there by install.ps1; it is a settings `env` entry, not a Windows user env var. My shell also carried the same value as a process env var.
- Probe: `claude -p --model haiku --permission-mode dontAsk --disallowedTools Agent --settings <t1-light-check.json> --debug-file dbg.log "say hi"`, CLAUDE_CODE_* stripped (run 1 kept the main value in the process env, run 2 stripped it).
  - Both runs, debug log: exactly one `--plugin-dir C:\dev\claude-setup\.claude\worktrees\agent-abd2d2253349b695a\mods\session-cards is one plugin`, one `Loaded inline plugin from path: session-cards`, one `hooks module session-cards@inline loaded`. Main's folder never appears.
  - Control run, no `--settings`: `--plugin-dir C:\dev\claude-setup\mods\session-cards` (main).
- So a `--settings` file's `env.CLAUDE_CODE_PLUGIN_DIRS` replaces (does not union with) user-settings env and a process-level value. Binary: preAction reads `process.env.CLAUDE_CODE_PLUGIN_DIRS` after settings env is applied (`vRe()`/`PAa()`, `j1e(PAa(),He)`; "preAction: CLAUDE_CODE_PLUGIN_DIRS inline plugins" in the log). Only install.ps1's own writer unions (`Merge-PluginDirs`), the engine does not.
- The user's own transcript (`~/.claude/projects/C--Users-Home-Office/04f452b1-e611-42be-8c71-3caa2c2e5d45.jsonl`) holds no path: only `data-flow-records ... ModLoaded plugin_id:"unknown"` (a mod loaded) and no "mod reloaded" line. So the user's session itself is unproven by its own record, only by the reproduction (same file, same user settings, same version). Worktree HEAD is 0e6e6a6; it differs from c245c3e in register.tsx, neon.ts, tests, types, manual.md.

## 2. Who draws each element (screenshot 1.png, 735x1233, bg #F6F5F3 = light)

Built-in `light` theme values read from the binary: claude rgb(215,119,87), permission rgb(87,105,247), success rgb(44,122,57), error rgb(171,43,63), inactive rgb(102,102,102), text rgb(0,0,0), warning rgb(150,108,30), autoAccept rgb(175,135,255) (same in all copies).
Pixel sampling (python, PNG by path; ClearType fringes make the edges noisy, the dominant colour is what counts). Bold orange text is drawn at 0.72 of the key (155,86,63 for 215,119,87), the same factor on the status bar's "Opus 5.5": the terminal darkens it, not the mod.

| Element | Drawn by | Key / colour in light | Pixels |
|---|---|---|---|
| "You prompted · 18:47" / "· 18:48" cards (round border, person glyph) | mod `ui.render UserMessage` (register.tsx ~930-1004), identical at 0e6e6a6 and c245c3e | `claude` | header (155,86,63) = claude x0.72 |
| "Using Opus 5.5 (from .claude\settings.json) · /model" | engine (typed slash echo) | grey | not sampled |
| "Read 1 file, recalled 1 memory · 1 failed" | engine, a collapsed `ToolGroup` count line (the mod has no ToolGroup hook) | `inactive`; "1 failed" `error` | (102,102,102); (171,43,63) exact |
| "That made two Read tool calls...", bullet, bold, paths | engine `AssistantMessage` | text; paths/inline code take the `permission` family | bullet (0,0,0); path (78,94,222) |
| "Sautéed for 8s · done 6:47 PM" | mod `ui.render TurnDuration` (~839-893), identical in both copies; the engine line has no "done HH:MM" | star `claude`, "Sautéed for" dim (`inactive`), duration bold `text`, "· done ..." `success` | done (44,122,57) exact; dim (102,102,102) |
| "● Searching for ^##" with "└ "^##"" | engine, the live `ToolGroup` (isActive), not the mod's ToolUse (the mod's row would be a Nerd-Font icon + verb, no bullet, no └) | bullet and detail `inactive`, text `text` | bullet (102,102,102), detail (102,102,102) |
| Spinner "Blanching… (5s · ↓ 478 tokens · thinking with high effort)" and the Tip line | engine `Spinner` (the mod hooks none) | claude/shimmer; tip `inactive` | tip (102,102,102) |
| Prompt box | engine | `promptBorder` rgb(138,138,138) | not sampled |
| Status bar row 1 "Opus 5.5 ⚡ high ... 11% ... 7D ... 60%" | statusbar.py (the engine's statusLine) | its own spans | model (155,86,63); bar colours its own |
| Row 2 "⏵⏵ bypass permissions on · shield (shift+tab to cycle) · esc to interrupt" | the engine's mode label + the mod's `PromptHint` (shield and tail); statusbar.py only feeds the record | mode label `error` | (171,43,63) exact |

Nowhere in the picture is there a tool row with the `permission` blue-violet (87,105,247) on an icon or a verb.

## 3. Conclusion

- The screenshot is consistent with T1's code (and, as the visible elements are the same code, with main's too): T1 changes only the ToolUse rows (register.tsx ~1121-1131: icon and verb `permission`, detail `text`), agent rows (model/effort keys, neon.ts `warning`), PR badge and shimmer. None of those was on screen.
- Why there was no `permission` row: the user asked for a Read and the follow-up ran a Grep. The d.ts (claude-code.d.ts ~15290) says a run of reads, searches and listings is folded by the engine into one `ToolGroup` count line; a `ToolUse` hook sees those calls only when the group is unfolded (`--verbose`, ctrl+o transcript in non-fullscreen). The mod hooks no `ToolGroup` (grep of register.tsx: no match), so Read/Grep/Glob rows stay engine-drawn with no T1 colour. That is a coverage gap in the check (and arguably in the ticket's goal), not a wrong-copy load and not a T1 bug in the lines changed.
- Not tested: the `ToolUse` row itself in light mode. I did not run an interactive window.
- Reliable way to load only the worktree's copy: what the user did, `claude --settings <file with env.CLAUDE_CODE_PLUGIN_DIRS = the worktree's mods/session-cards>`, works (observed above). Or `claude --plugin-dir <worktree>\mods\session-cards` after clearing the setting; the settings file is the proven route.
- To confirm: start with `--debug-file C:\temp\x.log` and `findstr /c:"is one plugin" /c:"inline plugin" C:\temp\x.log`: the `--plugin-dir` line names the folder. In the window, prompt "Run `echo hi` with PowerShell, nothing else": T1's row is icon + "Ran" in blue-violet (87,105,247) and the detail in black; main's is all black.

## Not found / unknown
- Whether the user's interactive session loaded the same as the `-p` probe: the transcript carries no plugin path; the debug log was not on.
- How the terminal (Marshell?) darkens bold orange to 0.72; sampled only, source not checked.
