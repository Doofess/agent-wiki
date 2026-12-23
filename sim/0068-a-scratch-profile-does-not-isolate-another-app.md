---
id: 0068
name: a scratch profile does not keep another app off the files it shares across profiles
opened: 2026-12-23
---

Related: [0061](0061-a-probe-reaches-for-the-users-credentials.md) (what a probe may leave on the real config, Claude Code's alone), [0066](0066-a-demo-registers-with-remote-control.md) (a scratch demo that leaks through an inherited setting), [0009](0009-guard-reach-has-gaps.md) attempt 7 (the interactive session of the same round). No earlier record's root cause explains it: a read of the whole store on 2026-12-23 found resemblances only.

## Attempt 1 (2026-12-23, better-tui)
- what: in `.claude/agents/engine-scout.md`'s live-probe step: before a probe starts another app (an editor, a browser) in a scratch profile, the scout finds what that app writes outside the profile, puts no setting in the scratch profile that changes one of those files, records them before the first launch and reports after the last what changed and what it left. Doofess/better-tui#23, mod-dev, after a case pass.
- why: on 2026-12-23 the engine-scout's first live round for Doofess/better-tui#17, briefed "only scratch instances", ran VS Code 1.151.1 and Cursor 3.32.10 each with its own `--user-data-dir` and `--extensions-dir`. VS Code's `~/.vscode/argv.json`, shared by every copy, lost crash reporting, as the scratch settings held a telemetry level; its shared recent list gained six scratch folders; `~/.cursor/projects` gained one folder ([note](../shared/notes/claude-code/2026-12-23-vscode-terminal-live-windows-2.1.357.md), "Side effects on the real config"). The second round, with those points in its briefs, left only seven folders under `~/.cursor/projects`, and VS Code set `argv.json` back itself ([note](../shared/notes/claude-code/2026-12-23-cursor-terminal-live-windows-2.1.357.md), "Left on the PC").
- predicted: the next probe that starts another app in a scratch profile reports, with its result, the shared files it found and their state before and after, and leaves the owner's start-up arguments as they were.
- accepted: by the owner, 2026-12-23 ("Yes to both").
- provenance: better-tui, lead session `better-tui-lead-2ad4` (Fable 5.2), 2026-12-23; Doofess/better-tui#23.
- observed: due at the next probe that starts another app in a scratch profile, once Doofess/better-tui#23 lands.
- status: current
- 2026-12-23, later: the case pass on Doofess/better-tui#23 left 30 open cases ([page](../better-tui/2026-12-23-scout-rule-case-pass.md)). The lead offered the owner another shape, an agent starts another app only through the live check's script ([design](../better-tui/2026-12-23-vscode-live-check-design.md), part B); he did not answer it and closed the session, saying "I don't mind what you do with Cursor or VS Code because I don't really use them myself." Not built.
- 2026-12-23, last: the owner accepted the reshaped rule ("yes", asked whether agents open other apps only through the live check's script). It is to be built inside Doofess/better-tui#17's spec; this attempt's `what` reads in that form from then on. Not built.
