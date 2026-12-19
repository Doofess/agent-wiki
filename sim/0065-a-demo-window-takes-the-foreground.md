---
id: 0065
name: a live-check demo window takes the foreground from the window the owner is using
opened: 2026-12-19
---

Related: [0034](0034-a-demo-cannot-start-the-session-a-check-needs.md), [0035](0035-a-demo-folder-hits-the-trust-prompt-and-stays.md).

## Attempt 1 (2026-12-19, claude-setup)
- what: `capture.ps1` starts `wt` through `CreateProcess` with `STARTUPINFO.wShowWindow = SW_SHOWNOACTIVATE`, which Windows Terminal's `AppHost` honours by skipping its `SetForegroundWindow`; the capture compares the foreground window before and after the demo opens and says so when it changed, never handing the foreground back (that loses keystrokes and may drop a fullscreen game). A skill-writer ticket on the `capture-tools` integration branch, its probes settling what the scout left open.
- why: on 2026-12-19 the owner asked that a test terminal open in the background and never interfere with the window in focus. The `DD` and `d` a demo's prompt showed earlier that day were the owner's own keystrokes, landing in a demo that had taken the foreground. platform-scout (`shared/notes/windows/2026-12-19-wt-background-launch.md`, read from the Terminal source, untested): the new window takes the foreground because Terminal's `AppHost` calls `SetForegroundWindow` after showing it, which Windows allows as the launch descends from the owner's foreground Terminal; `capture.ps1`'s later `ShowWindow(h, 4)` comes too late.
- predicted: the next live checks open their demos without the owner's window losing the foreground, and each capture's output says the foreground stayed put; no keystroke of the owner's lands in a demo.
- accepted: by the owner, 2026-12-19 (their own request).
- provenance: claude-setup, lead session `claude-setup-lead-f522` (Opus 5.5), 2026-12-19.
- observed: 2026-12-19, did not hold: two cold-start probes of the no-activate launch took the foreground from the owner's game (below).
- status: closed 2026-12-20 by the owner's decision: no fullscreen check, no foreground probe, no windowless render; work pauses while the owner plays, as it already does. #438 closed as not planned, its branch dropped.
- 2026-12-19: #438's builder (ade4dc7, `worktree-agent-a97f6a21a234d7d95`) built the `CreateProcess` launch with `SW_SHOWNOACTIVATE` on every path (WindowsTerminal.exe received show command 4), but its two cold-start probes still took the foreground from the owner's fullscreen Counter-Strike 2 (about 21 s and 0.9 s). The attempt does not hold as built; a platform-scout is finding why, and whether a second desktop or a windowless render (ConPTY into xterm.js in headless Edge) avoids it. The branch is held out of `capture-tools`.
- 2026-12-19: platform-scout's follow-up (`shared/notes/windows/2026-12-19-wt-noactivate-followup.md`, from the Terminal v1.25.3131.0 tag, no window opened): Terminal's own code skips its `SetForegroundWindow` for show command 4 and the `wt.exe` shim makes no foreground grant, so the cause of the steal is unknown; candidates are the ConPTY handoff's `_summonWindow` and implicit `SetFocus` activations. A second desktop is not viable (Terminal's single-instance mutex); no Terminal setting or `wt` argument suppresses focus. Next: a foreground-event probe naming the caller, an interim check of `SHQueryUserNotificationState` before a launch, and a windowless render (ConPTY into xterm.js in headless Edge) as the one route that avoids activation by construction, a new dependency for the owner to decide.
