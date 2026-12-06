# Light-mode signals on Windows (2026-12-06)

Versions: Windows Terminal (wt --version not captured; docs page cites 1.24), Python 3.13.15, Windows 11 10.0.26300, VS Code (user settings read).

## 1. Windows Terminal schemes (documented + this PC)
- Light schemes exist: built-in `One Half Light`, `Tango Light` (Learn: customize-settings/color-schemes).
- Light/dark pair per profile is supported: `"colorScheme": {"light": "One Half Light", "dark": "One Half Dark"}`. It follows `theme.applicationTheme`; if that is `system`, it follows the OS theme (Learn: customize-settings/profile-appearance).
- Repo today (this PC): `terminal/profile.json` = `{"font": {...}, "colorScheme": "Campbell"}`, a single dark scheme. `terminal/README.md` says the status bar and mod use "the scheme's own 16" colours, so another scheme is another screen. This PC's WT `settings.json` defaults hold `"colorScheme": "Campbell"`; no `theme` key found. install.ps1 writes profile.json into profiles.defaults (`-KeepScheme` keeps the machine's own).
- A pair would need the installer/profile.json/test to accept an object, not just a string (not checked in install.ps1).

## 2. Signals for a no-TTY subprocess
- Windows app mode, this PC: `HKCU\...\Themes\Personalize` AppsUseLightTheme=0, SystemUsesLightTheme=0 (dark).
- winreg read cost, this PC: 0.0097 ms per open+query+close (1000 loops, Python 3.13). Negligible. Caveat: it reports the OS app mode, which matches the terminal only if WT uses `system` theme with a light/dark pair; a fixed scheme ignores it.
- OSC 11 needs a TTY on the terminal's stdin/stdout; a status line subprocess has none. Not tested; no cheap route.
- COLORFGBG: this session has `COLORFGBG=0;15` (also visible to Python's os.environ). Not set at User or Machine env level. The parent chain is pwsh -> cmd -> claude.exe -> pwsh -> marshell-app.exe (not Windows Terminal), so the source is unknown. It reads 0;15 although the actual Campbell background is dark, so it is not a reliable background signal. Searching the Claude binary with rg found 0 matches, but the Grep tool may not search binaries well: unverified. Treat as unreliable.
- Windows Terminal: documented as setting WT_SESSION/WT_PROFILE_ID, no documented COLORFGBG (not found in the two Learn pages fetched). Not verified inside a real WT window on this PC.
- Other env here: COLORTERM=truecolor, TERM=xterm-256color.

## 3. VS Code terminal
- The 16 ANSI colours "are determined by the active color theme"; override with `workbench.colorCustomizations` (code.visualstudio.com/docs/terminal/appearance). The docs do not mention COLORFGBG; advanced page does not mention OSC 10/11 or env vars (not found).
- `terminal.integrated.minimumContrastRatio` adjusts fg luminance to 4.5:1 by default; set to 1 to disable.
- Repo `terminal/vscode.json` pins a dark palette: terminal.background #0C0C0C, foreground #CCCCCC, all 16 ansi* = Campbell, minimumContrastRatio 1, font. So in VS Code the terminal is dark regardless of the VS Code theme. This PC's user settings carry the same pin, with workbench.colorTheme "Tomorrow Night Blue". A light VS Code theme would still show a dark terminal; the pin would need removing/pairing for light mode.

## 4. ANSI 16 vs truecolor (documented, general behaviour)
- The 16 colours are indices the terminal maps through the active scheme (WT schemes define all 16 + fg/bg), so they re-map when the scheme changes; 24-bit `38;2;r;g;b` is literal and never remapped. 256-colour indices 16-255 are fixed (cube/grey), not scheme-mapped. WT's `adjustIndistinguishableColors` (always/indexed/never) can still nudge fg for contrast, indexed = only scheme colours (Learn profile-appearance). Not run against a light scheme here (changing settings is out of scope).
- Caveat: a light scheme's "white"/"brightWhite" are usually dark-ish or near-bg, so white text on 16-colour output can vanish; use default fg (39) instead of white.
