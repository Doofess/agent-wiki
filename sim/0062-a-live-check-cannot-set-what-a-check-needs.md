---
id: 0062
name: a live check cannot give the demo a condition the check needs, so the checker patches the script
opened: 2026-12-16
---

Related: [0061](0061-a-probe-reaches-for-the-users-credentials.md).

## Attempt 1 (2026-12-16, claude-setup)
- what: `capture.ps1 -NoColor` sets `NO_COLOR=1` for the demo (process environment and the demo settings' `env`), refuses `-Theme`, keeps `-Background`; the live-check skill skips the contrast script on such a capture; live-checker.md lists the switch. Skill-writer ticket #364.
- why: on 2026-12-16 #353's end-to-end check needed a `NO_COLOR` demo; capture.ps1 strips `NO_COLOR` from the demo's environment with no option, so the live-checker ran a patched copy from its scratchpad (its friction line).
- predicted: the next live check that needs `NO_COLOR` runs capture.ps1 from the repo with `-NoColor`, and no patched copy appears in its report.
- accepted: by the owner, 2026-12-16 ("fix those 2").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-16.
- observed: due at the next live check that needs NO_COLOR.
- status: current

## Attempt 2 (2026-12-19, claude-setup)
- what: `capture.ps1` and the live-check skill gain what four checks lacked: a `-Tools` demo may run a narrow shell (printing commands, one failing with stderr, in Bash and PowerShell), Glob in its project folder and WebFetch of one fixed page; a Terminal scheme on #d0d0d0; `-Theme` takes a plugin theme (`custom:<plugin>:<slug>`); a background shell so the background-tasks pill shows; windows taller than about 68 rows. One skill-writer ticket on the `capture-tools` integration branch, after a case pass.
- why: 2026-12-18 and 2026-12-19 ([page](../claude-setup/2026-12-18-better-tui-bundled-font.md)): #419's live check could not show shell results (a `-Tools` demo denies Bash and PowerShell), and engine-scout could not picture how Claude Code draws Bash, Glob, WebFetch and errors for the same reason; the 1.1.8 pill check had no background shell; a #d0d0d0 check had no scheme; `-Theme` refused plugin themes; a check needing more rows was cut at about 68.
- predicted: the next live check or probe that needs one of these runs `capture.ps1` from the repo with the new option, and its report has no "cannot show" line and no patched copy of the script. The first event: #419's tool-result captures.
- accepted: by the owner, 2026-12-19 ("yes to all", Q1 option A and Q5b).
- provenance: claude-setup, lead session `claude-setup-lead-f522` (Opus 5.5), 2026-12-19.
- observed: 2026-12-20, partly as predicted (lead `claude-setup-lead-c22a`, [page](../claude-setup/2026-12-18-better-tui-bundled-font.md)): #419's tool-result captures and spec #409's end-to-end check ran `capture.ps1` from the repo with `-Tools` (shell, Edit, Read, Grep, WebFetch), `-Keys` and `-Flags`, with no patched copy; but the plugin-theme capture of #419's review fixes was skipped as "`-Theme` refuses plugin themes", as that part of this attempt (#434) merged only later that day (PR #459, `Doofess/claude-setup@8fbc913`); its live check then drew a scratch plugin's theme and refused two bad ones before a window. Taller windows (#435) are still open.
- status: current

## Attempt 3 (2026-12-20, claude-setup)
- what: a live-check demo can run a subagent in the foreground. First an engine-scout finds what makes a demo's Agent calls run in the background (a setting, an environment variable, the tool's schema in that session, or the model); then a skill-writer ticket on `capture.ps1` and the live-check skill, built to what it finds.
- why: on 2026-12-20 every demo's Agent call ran in the background, even when the prompt asked for the foreground (the demo's model said "the Agent tool has no run_in_background setting"), so spec #409's end-to-end check and #456's docs picture could not show a finished foreground `Ran Subagent` row ([page](../claude-setup/2026-12-18-better-tui-bundled-font.md)). Same root cause as attempts 1 and 2: the capture cannot set up what a check needs. From the owner's retro of #419, 2026-12-20.
- predicted: the next live check of agent rows after the ticket lands captures a finished foreground `Ran Subagent` row, with no "not reached" line for it.
- accepted: by the owner, 2026-12-20 (retro of #419, "I'll go with you").
- provenance: claude-setup, lead session `claude-setup-lead-c22a` (Opus 5.5), 2026-12-20.
- landed: 2026-12-20, `Doofess/claude-setup@9499c7b` (PR #464, #463: `capture.ps1 -ForegroundAgents` puts `CLAUDE_CODE_FORK_SUBAGENT` `"0"` in the demo's settings `env`; why: [note](../shared/notes/claude-code/2026-12-20-agent-call-background-fork-mode.md)).
- observed: 2026-12-20, as predicted (lead `claude-setup-lead-c22a`): the live check after the merge captured `Ran Subagent → researcher · Opus high done 1s · 4k` with its answer in the same turn and no `Backgrounded agent` line, on dark and light; without the switch the row still read `Backgrounded agent`.
- status: current
