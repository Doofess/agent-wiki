# Why `wt --size` rows stop near 68, and routes to a taller capture

Date: 2026-12-19. Windows Terminal 1.25.3131.0 (Stable, `Get-AppxPackage Microsoft.WindowsTerminal`), Windows 11 Pro 10.0.26300, PowerShell 7.7.1. Nothing was opened or changed.

## This PC (read-only)
- One monitor, `\\.\DISPLAY1`: bounds 3440x1440, work area 3440x1392 (a 48 px taskbar), primary. NVIDIA reports 3440x1440. Scaling 100% (96 dpi; `GetSystemMetricsForDpi(.., 96)` and the bounds agree).
- `GetSystemMetrics`: SM_CXMAXTRACK 3460, SM_CYMAXTRACK 1460, SM_CYFULLSCREEN 1369, SM_CXSIZEFRAME/CYSIZEFRAME 4, virtual screen 3440x1440.
- Terminal settings.json: only a `font.face` ("JetBrainsMono Nerd Font"), no font size (so the default, 12 pt), default profile guid `{574e775e-...}`. No initialRows/initialCols/launchMode lines matched.

## What does the clamping (source, tag v1.25.3131.0, documented + inferred)
1. `wt --size c,r` is converted to pixels in `TerminalWindow::GetLaunchDimensions` (TerminalApp/TerminalWindow.cpp): `TermControl::GetProposedDimensions(<settings of the DEFAULT profile, nullptr new-terminal args>, dpi, cols, rows)`, plus a hard-coded 40 DIP tab row (`titlebarHeight = 40`) when tabs show in the title bar. It uses the default profile's font, not the `--profile` of the tab.
2. `AppHost::_initialResizeAndRepositionWindow` (WindowsTerminal/AppHost.cpp ~l.545-600) adds the non-client size and calls `SetWindowPos(..., SWP_NOACTIVATE | SWP_NOZORDER)`. The only clamp in it is `Utils::ClampToShortMax(.., 1)` (1 to 32767). `rcWork` is used only to position (top-left reset when the title bar is off-screen, centring, quake mode), never to limit size. So Terminal does not clamp to the work-area height.
3. `IslandWindow::_OnGetMinMaxInfo` (IslandWindow.cpp l.425-480) sets only `ptMinTrackSize`; it leaves `ptMaxTrackSize` at the system default.
4. Microsoft Learn: the max tracking size "is based on the size of the virtual screen" (MINMAXINFO, https://learn.microsoft.com/windows/win32/api/winuser/ns-winuser-minmaxinfo), and WM_GETMINMAXINFO is sent "when an application calls SetWindowPos to ... size the window" (https://learn.microsoft.com/windows/win32/winmsg/window-features). On this PC that default is 3460x1460 = virtual screen + 20 px.

**Conclusion (inference, not probed):** the cap is the system's default maximum tracking size, 1460 px of window height here (the virtual screen's 1440 + 20), applied to the `SetWindowPos` call. It is not the work area (1392): `wt` does no work-area clamp, and a window asked past 1460 px is cut at 1460. Arithmetic fits "about 68 rows": 1460 less the non-client frame, the 40 DIP tab row and 16 DIP padding leaves roughly 1390-1400 px of grid, and at 12 pt the JetBrainsMono Nerd cell is about 20-21 px, so about 66-69 rows. I did not measure the cell height. If the capture's `saved ... WxH` line shows a height near 1460 (or 1456), that confirms it; near 1392 would point to the work area instead.

## Routes to a taller capture, no move, no screen grab, no focus
- **Smaller font in the temporary profile (works).** The pixel window is capped, but rows = grid pixels / cell height. `capture.ps1 -Font` writes `"font": { "face": ... }` only; adding `"size": N` (profile font size, points, default 12; https://learn.microsoft.com/windows/terminal/customize-settings/profile-appearance) to that same entry gives more rows in the same window. Because `--size` is sized by the DEFAULT profile's font, the temp profile's smaller font does not shrink the window: asking `--size c,r` with r above the cap gives a window clamped to 1460 px, which the small font fills. So ask a large r (any r that overshoots 1460 px at the default font) and set the size to reach the wanted rows: rows ~ 1400 / cell_height_px. Roughly 9 pt gives about 90 rows, 8 pt about 100 (estimates, cell height unmeasured). The picture's text gets smaller, so a readable-picture check needs a size that still reads. The tab's font must differ in size only; a different face changes the cell height too. Not probed live.
- **A window taller than the screen: no.** Capped by the max tracking size (1460 here) unless Terminal handled WM_GETMINMAXINFO's max, which it does not (item 3). No Terminal setting raises it.
- **`--maximized` / `-M`: not taller.** It fills the work area (1392), shorter than the 1460 cap. **`--fullscreen` / `-F`:** hides the tab row and takes the whole 1440 px, so more client height than any sized window; but fullscreen goes through `SetFullscreen` after page init and may take focus or cover the game: not probed, so I would not use it unless a probe shows it does not activate.
- **Smaller gains:** `"padding": "0"` in the temp profile (+16 DIP, under one row), tab row off (`showTabsInTitlebar: false`, `alwaysShowTabs: false`; a global setting, so it edits the user's settings, a worse trade than font size).
- `PrintWindow(.., 2)` (PW_RENDERFULLCONTENT) captures the window's own surface, so a window that runs below the work area is still captured whole; the capture reads `GetWindowRect`, so the PNG may include the invisible resize border (not probed).

## Probe I did not run (it needs a window)
Open one demo with `wt -w new --size 120,200` (and, to separate font from window, with the temp profile at font size 8), and read `GetWindowRect` of it and `GetConsoleScreenBufferInfo`-style rows from the TUI (`tput lines`): height should equal about 1460 + the invisible border, and rows should rise as the font size falls. A window that opens at `--size` and is never activated is `SW_SHOWNOACTIVATE` in `capture.ps1` already, but WT's own first show may take focus: on this PC that is the open question for any such probe.

## Unknown
- Exact cell height of JetBrainsMono Nerd Font 12 pt here, so the exact row cap.
- Whether a laptop with another work-area / scaling behaves the same (the cap tracks that PC's virtual screen plus about 20 px at its dpi).
- Whether `font.size` accepts fractional points in 1.25 (docs say integer).
