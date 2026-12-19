# Opening a Windows Terminal window without taking focus (live-check demos)

Date: 2026-12-19. Windows Terminal 1.25.3131.0 (`Get-AppxPackage Microsoft.WindowsTerminal`), Windows 11 `10.0.26300`, UBR 10253 (**this PC**). No window was opened for this note. Tags: **this PC** = read here; **documented** = Learn / Terminal source; **unknown** = needs a live probe.

Source caveat: the Terminal source facts below were read from `microsoft/terminal` `main` through WebFetch (a summarising fetch, not the 1.25.3131 tag). Check them against the release tag before you build on one.

## 1. Why the new window takes the foreground

Chain, in order (documented, `main` source):
1. `Start-Process wt ...` starts the `wt.exe` app-execution alias, which starts a new `WindowsTerminal.exe` process. `wWinMain(..., int nCmdShow)` passes `nCmdShow` to `WindowEmperor::HandleCommandlineArgs(nCmdShow)` (`src/cascadia/WindowsTerminal/main.cpp`). For a GUI process `nCmdShow` is the launcher's `STARTUPINFO.wShowWindow` when `STARTF_USESHOWWINDOW` is set (Learn, STARTUPINFOW and ShowWindow remarks). `Start-Process` with no `-WindowStyle` gives a normal show.
2. If Terminal already runs (the owner's), `acquireMutexOrAttemptHandoff` in `WindowEmperor.cpp` finds the running emperor's window, calls **`AllowSetForegroundWindow(<emperor pid>)`**, sends the command line, environment, cwd and `nCmdShow` in a `WM_COPYDATA`, and the new process ends itself. The running Terminal process creates the window. `_dispatchCommandlineCommon` stores `nCmdShow` as `CommandlineArgs.ShowWindowCommand`.
3. `AppHost::_HandleCommandlineArgs` sets `_launchShowWindowCommand = args.ShowWindowCommand()` for a plain command line (`SW_NORMAL` only for persisted layouts, startup content or startupActions). The window is created hidden (GH#11561). `AppHost::_WindowInitializedHandler` waits for XAML's first layout, then calls `ShowWindow(hwnd, nCmdShow)` and then **`SetForegroundWindow(hwnd)`**, except when `nCmdShow` is `SW_SHOWMINIMIZED`, `SW_SHOWNOACTIVATE`, `SW_SHOWMINNOACTIVE`, `SW_SHOWNA` or `SW_FORCEMINIMIZE`. `IslandWindow` never calls `ShowWindow` at creation.

So the focus steal is Terminal asking for it, not a side effect. Whether Windows allows it (SetForegroundWindow remarks, Learn): the foreground-lock time-out has expired, or the calling process is the foreground process, or it was started by the foreground process, or there is no foreground window, or it got the last input event (and `AllowSetForegroundWindow` can pass the right on). Applied here:
- Owner typing in their own Terminal window: the emperor process that runs the new window **is** the foreground process, so `SetForegroundWindow` is allowed. Likely the case behind the lost keystrokes (inference, **unknown** until probed).
- Owner in a game: the emperor is not foreground; it is allowed only through the right the launcher passes with `AllowSetForegroundWindow` (that call itself needs the launcher to hold the right, and a launcher that descends from the owner's foreground Terminal may), or after the lock time-out. `ForegroundLockTimeout` on this PC = 200000 (ms) (`HKCU:\Control Panel\Desktop`, read), i.e. 200 s since the last user input. Whether the stub or the agent's shell holds the right: **unknown**.
- `ShowWindow(h, 4)` in `capture.ps1` (line 846) comes after the window is up and active; it changes nothing about that.
- "It is possible for a process to be denied the right ... even if it meets these conditions" (same page): the rules are not exact.

This PC's Terminal `settings.json` has none of `launchMode`, `windowingBehavior`, `initialPosition`, `centerOnLaunch`, `firstWindowPreference`, `startOnUserLogin`, `allowHeadless` (regex read of `LocalState\settings.json`): all defaults. `Get-Process WindowsTerminal` found 0 processes at the time of the read (this sandbox session; the owner's own Terminal may sit elsewhere), so the handoff path was not observed here.

## 2. Routes

| Route | Stops activation? | `PrintWindow` captures it? | Verdict |
|---|---|---|---|
| `CreateProcess` (P/Invoke, works in 5.1 and 7) with `STARTF_USESHOWWINDOW` and `wShowWindow = SW_SHOWNOACTIVATE (4)` | Per source, yes: `AppHost` skips `SetForegroundWindow` and `ShowWindow(…,4)` does not activate. **Unknown**: whether the alias stub forwards the startup info to `WindowsTerminal.exe` (the `nCmdShow` it gets). | Window is normal size, visible (not minimized): the path `capture.ps1` uses now. Same as today. | Best candidate. Needs a probe. |
| `SW_SHOWMINNOACTIVE (7)` / `Start-Process -WindowStyle Minimized` (= `SW_SHOWMINIMIZED (2)`, activating per ShowWindow doc but in the skip list) | Likely, same `nCmdShow` caveat. | Poor, documented: a minimized window shrinks to taskbar-button size (Learn, Window Features), so `GetWindowRect` gives a tiny rect, and a minimized XAML/DirectX window may not render. `PrintWindow` on a minimized Terminal: **unknown**, expect blank or stale. | Reject for capture. |
| `Start-Process -WindowStyle Hidden` (`SW_HIDE`) | Not in the skip list: Terminal would still call `SetForegroundWindow` on a hidden window. | Window never shown. | Reject. |
| `-WindowStyle Maximized`, `wt --maximized/-M`, `--fullscreen/-F` | No; activates and covers the screen. | n/a | Reject. |
| `wt --pos x,y` (documented option, "launches the terminal at the given position"), or settings `initialPosition` | No effect on activation. Window is still foregrounded. Terminal's own placement code may clamp to a monitor: **unknown**. | A normal, non-minimized window off the visible area is still composed by DWM, so `PrintWindow(…, 2)` should work (**unknown**, not tested). `PW_RENDERFULLCONTENT` (2) is not on the PrintWindow Learn page, which lists only `PW_CLIENTONLY`. | Only an add-on to the 4 route, to avoid a visible flash. |
| Settings `launchMode` (`default`, `maximized`, `fullscreen`, `focus`, `maximizedFocus`), `windowingBehavior` (`useNew`, `useExisting`, `useAnyExisting`) | No minimized or no-activate value exists. `windowingBehavior` only picks window vs tab (and `-w new` already overrides it). `wt --focus/-f` means focus mode (hidden tab bar), not "take focus". | n/a | No help. Also a settings write. |
| Launch through Task Scheduler or `explorer.exe` | Does not stop it: the emperor still calls `SetForegroundWindow` (step 3) with `nCmdShow` of that launcher (normal). It only changes whether the launcher's `AllowSetForegroundWindow` succeeds, and the emperor may be foreground anyway. A scheduled task can pass no `wShowWindow` either. | n/a | Not worth it. |
| `LockSetForegroundWindow` | Documented to work only for the foreground process (SetForegroundWindow remarks); the launcher is not it. | n/a | Not available. |
| Take the foreground back at once (`GetForegroundWindow` before, `SetForegroundWindow(prev)` after) | Does not prevent it. The launcher lacks the right to set foreground, so it needs a trick (a synthesized Alt key, `AttachThreadInput`). | Window active and normal, capture fine. | Last resort. Keystrokes typed between steal and give-back (typically 100 ms to 2 s while Terminal draws) land in the demo; a fullscreen game minimizes or leaves exclusive mode at the steal and may not come back as it was. Synthesized input is the kind the owner's memory rule says to guard. |

## 3. Recommendation and risks

Recommended route: start `wt` with `CreateProcess` through P/Invoke, `dwFlags = STARTF_USESHOWWINDOW`, `wShowWindow = 4` (`SW_SHOWNOACTIVATE`), the same quoted command line `Open-Demo` builds (`capture.ps1` already has `Add-Type` blocks; 5.1 compatible), close the process and thread handles, keep `wt`'s command line unchanged. Keep `ShowWindow(h, 4)` and the `PrintWindow` call as they are. Optionally add `--pos` toward a spot nobody types in, only if a probe shows a visible flash matters.

Risks:
- The alias stub may drop the startup info; then the window still takes the foreground (probe 1 tells).
- A no-activate window still appears on top of other non-topmost windows; over a borderless-fullscreen game that can be a visible flash, and for an exclusive-fullscreen game a window appearing may drop it out of exclusive mode even without activation (**unknown**). `--pos` offscreen may help or be clamped.
- The in-tab `claude.exe` and the console host may still pull focus inside the Terminal window (microsoft/terminal #17168 reported OpenConsole child windows stealing parent focus; relevance to the 1.25 ConPTY **unknown**).
- No lost keystroke is expected if activation never happens; with route F, keystrokes can be lost.

Stays unknown until a live probe (each opens a window, so the owner must agree and not be typing or gaming):
1. Does `wShowWindow=4` survive `wt.exe` (alias) to `ShowWindow` in the emperor, in the handoff case (Terminal already running) and the cold-start case? Probe: a small script samples `GetForegroundWindow()` every 20 ms into a scratch file, while a second stand-in window (any app the owner agrees to, left focused) is foreground; launch once with the current `Start-Process`, once with the P/Invoke route; compare the samples and `IsWindowVisible/IsIconic/GetWindowRect` of the demo.
2. `PrintWindow(…, 2)` of the demo window: unmodified, with `--pos` offscreen, and (for the record) minimized.
3. Whether the capture route behaves the same when the launcher is the agent's shell under the owner's foreground Terminal vs under a background one.

## Evidence (URLs)
- https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setforegroundwindow (conditions, AllowSetForegroundWindow, LockSetForegroundWindow)
- https://learn.microsoft.com/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfow and https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-showwindow (wShowWindow becomes the first ShowWindow's value; SW_SHOWNOACTIVATE 4, SW_SHOWMINNOACTIVE 7)
- https://learn.microsoft.com/en-us/windows/terminal/command-line-arguments (options: `--maximized`, `--fullscreen`, `--focus`, `--pos`, `--size`, `--window`; no minimized option)
- https://learn.microsoft.com/en-us/windows/terminal/customize-settings/startup (`launchMode`, `windowingBehavior`, `initialPosition`)
- https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-printwindow (only `PW_CLIENTONLY` listed)
- https://learn.microsoft.com/windows/win32/winmsg/window-features (minimized window is the size of its taskbar button)
- microsoft/terminal `main`: `src/cascadia/WindowsTerminal/AppHost.cpp` (`_WindowInitializedHandler`), `WindowEmperor.cpp` (`acquireMutexOrAttemptHandoff`, `_dispatchCommandlineCommon`), `main.cpp`, `IslandWindow.cpp`
- Searches that found no microsoft/terminal issue on `start /min wt` or on no-activate launches: "wt start minimized nCmdShow", "windows terminal new window steals focus SetForegroundWindow".
