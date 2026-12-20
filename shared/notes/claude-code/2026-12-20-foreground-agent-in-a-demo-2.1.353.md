# A foreground subagent in a live-check demo, finished and held (Claude Code 2.1.353, 2026-12-20)

Probed by the skill-writer building `Doofess/claude-setup` #463 (PR #464), lead session `claude-setup-lead-c22a`, from its report of 2026-12-20, with `capture.ps1 -ForegroundAgents` from its worktree (the switch puts `CLAUDE_CODE_FORK_SUBAGENT` `"0"` in the demo's settings `env`; why: [note](2026-12-20-agent-call-background-fork-mode.md)). Both demos ran with `-Tools`, a `researcher` agent in the demo's project, `-Rows 40`, `-Prompt 'say hi in plain words'`; each was stopped by the capture itself, and afterwards no `hold.py`, demo `claude.exe` or settings file was left.

## Finished

`-Then 'use the Agent tool to start the researcher agent and ask it to answer pong, then say what it answered'`:

```
first turn ended: typing -Then into claude.exe 29564
second turn ended: its Stop hook ran
saved ...\i463\finished.png 1249x865
capture exit 0
```

The picture: `Ran Subagent → researcher · Haiku medium done 0s · 4k`, then `Done (3.9k tokens)` and the answer in the same turn; no `Backgrounded` line.

## Held

`-Then 'use the Agent tool to start the researcher agent, telling it to read livecheck-hold.txt in this folder and then answer pong; then say what it answered'`:

```
first turn ended: typing -Then into claude.exe 21536
second turn's agent is held: its Read of livecheck-hold.txt waits for the capture
saved ...\i463\held.png 1249x865
capture exit 0
```

The picture: `Running Subagent → researcher · Haiku medium Reading livecheck-hold.txt 3s · 4k` with `(ctrl+b to run in background)` under it; the main turn's spinner still running, the agent listed under the prompt. So `hold.py`'s hold works on a foreground subagent, and the main turn waits on it.

## Not probed

Whether the Agent tool offers `run_in_background` with fork mode off; the SendMessage-resume and TaskStop recipes with the switch.
