# Light backgrounds on Windows, and can a no-TTY process learn the real one (2026-12-06)

Versions: Windows Terminal 1.25.3131.0 (Get-AppxPackage), VS Code 1.149.0, Claude Code 2.1.337 binary, Windows 11 10.0.26300. Follows (does not repeat) 2026-12-06-light-mode-terminal-signals.md.

## Answer first
- Light terminal backgrounds you will meet span #F8F8F8 to #FFFFFF, with warm ones (#FDF6E3 Solarized, #F6F5F3 Marshell). Default fg spans #121212 to #657B83 (contrast 4.1 to 17.6). Nothing ships light by default on Windows: WT, conhost and PowerShell consoles are dark out of the box.
- THIS PC's default WT profile ("PowerShell") is already light: scheme "Ubuntu Light" (bg #F8F8F8, fg #121212), whose ANSI "black" is #F2F2F2 and "white" is #1B1B1B (inverted). The earlier note said Campbell only because it read profiles.defaults.
- A statusLine child cannot safely ask OSC 11 (not proven unsafe, but no safe path). The most reliable signal is WT's own config: WT_PROFILE_ID plus settings.json plus defaults/fragments, with caveats.

## 1. Light schemes (bg / fg)
Windows Terminal built-ins, read from `C:\Program Files\WindowsApps\Microsoft.WindowsTerminal_1.25.3131.0_x64__8wekyb3d8bbwe\defaults.json` (this PC; Learn lists only One Half Light and Tango Light as "included": learn.microsoft.com/windows/terminal/customize-settings/color-schemes):

| Scheme | bg | fg | fg/bg contrast |
|---|---|---|---|
| One Half Light | #FAFAFA | #383A42 | 10.86 |
| Solarized Light | #FDF6E3 | #657B83 | 4.13 |
| Tango Light | #FFFFFF | #555753 | 7.31 |
| VSCode Light Modern (1.25 built-in) | #FFFFFF | #3B3B3B | |
| Ubuntu Light (WSL fragment, this PC: `%LOCALAPPDATA%\Microsoft\Windows Terminal\Fragments\Microsoft.WSL\{623493e3-...}.json`) | #F8F8F8 | #121212 | 17.64 |
| Marshell (reference, given) | #f6f5f3 | n/a | |

Dark built-ins for contrast: Campbell #0C0C0C/#CCCCCC, One Half Dark #282C34/#DCDFE4, Solarized Dark #002B36/#839496, Tango Dark #000000/#D3D7CF, Campbell Powershell #012456/#CCCCCC, Vintage, Dark+, VSCode Dark Modern #1F1F1F, CGA, IBM 5153, Dimidium, Ottosson.

Default: WT's own theme/scheme default is dark regardless of the OS theme; Learn FAQ (learn.microsoft.com/windows/terminal/faq) says option 3 "default ... Dark, regardless of OS theme" was chosen; profile `colorScheme` default `"Campbell"` (profile-appearance page). A light/dark scheme pair is opt-in (`{"light":..,"dark":..}`, 1.17+).

ANSI trap (this PC, Ubuntu Light): ANSI 0 "black" #F2F2F2 is 1.05:1 against bg #F8F8F8, i.e. invisible; "white" is #1B1B1B. So 16-colour "white/black" are not stable across light schemes. Contrast of the 16-colour set differs per scheme; only default fg (39) and truecolor are predictable.

conhost / Windows PowerShell console: this PC `HKCU:\Console` ColorTable00=789516 (0x0C0C0C), ColorTable07=13421772 (0xCCCCCC), ScreenColors=7, ForceV2=1: Campbell dark, grey on black. Legacy PS 5.1 shortcut blue #012456 is the same as WT's "Campbell Powershell". No light console default exists (documented/observed; not in Learn as a table).

VS Code terminal, unpinned (read from the installed 1.149.0 `extensions/theme-defaults/themes/*.json` and `workbench.desktop.main.js`):
- Light Modern: terminal.foreground #3B3B3B; terminal.background is not set by the theme and its registry default is null (falls back to the panel colour, from VS Code behaviour; not verified in the minified source); panel.background #F8F8F8, editor #FFFFFF. So terminal bg #F8F8F8, fg #3B3B3B (contrast 10.55).
- Light+ / Light (Visual Studio): no terminal or panel colours in the theme, so panel = editor #FFFFFF; terminal.foreground default (light) #333333 (contrast 12.63).
- Default light ANSI palette (registry defaults, light): ansiBlack #000000, ansiWhite #555555, ansiBrightBlack #666666, ansiBrightWhite #a5a5a5 (2.46:1 on white). Again "white" is dark.
- This PC pins a dark terminal (see prior note), so none of this shows here.

## 2. Can a no-TTY statusLine process query the real background?
Desk research only; nothing written to a console.
- OSC 10/11/4 queries: WT added them in 1.22 Preview, 2024-08-27 (devblogs.microsoft.com/commandline/windows-terminal-preview-1-22-release; PR #17729, closes #3718: github.com/microsoft/terminal/pull/17729). Before 1.22 not supported. This PC has 1.25, so supported here. Stock Win10/11 conhost: a discussion reports chained OSC 10/11/12 failing on inbox conhost but working in openconsole (github.com/microsoft/terminal/discussions/14142); single-query on inbox conhost not confirmed. Learn's console VT page (updated 2026-11-09) lists OSC 4 (set) only, no OSC 10/11 query.
- The reply arrives on the console INPUT stream. A child that opens CONIN$ and sends OSC 11 to CONOUT$ shares that input queue with claude.exe's TUI (same console input buffer under ConPTY): either side can consume the other's bytes, i.e. it can steal or corrupt keystrokes/the reply. PR #17729 itself notes: no keyboard-lock mode, so typing during a reply corrupts it; without ENABLE_VIRTUAL_TERMINAL_INPUT the ESC was dropped in 1.22 replies (fixed in Canary per the thread). Third-party query libs send a DA1 sentinel because replies are ordered, which means reading to a deadline, and a timeout leaves stray bytes in the TUI's input.
- Whether the child even shares the console: depends on how claude.exe spawns statusLine (inherit console vs CREATE_NO_WINDOW/detached gets another or no console). NOT tested here; unknown. If it has no console, CONOUT$ open fails (no query possible); if it has the parent's, the input race above applies.
- Verdict: do not do it from the statusLine child. Documented risk (input stealing, mangled replies, 1.22 bugs, pre-1.22 and VS Code unsupported). Claude itself resolves its "auto" theme through a cached system theme with a fallback (2.1.337 binary: `Pct(){return dce().cachedSystemTheme()??i()??"dark"}`); the parent already does the safe query. Whether statusLine's stdin JSON exposes it was not checked here (engine-scout question).
- VS Code: terminal-survey claims VS Code answers OSC 11 and bare xterm.js does not (terminfo-dev.pages.dev/extensions/osc-11-bg-color-query, third party); not verified.

## 3. Other signals
- WT_SESSION (GUID) is set by WT; WT_PROFILE_ID is used by third-party modules to find the current profile (PowerShell Gallery MSTerminalSettings; value is a profile GUID or name) but is NOT in Learn (searched "WT_PROFILE_ID": no official page). Not verified on this PC (this session is not under WT; env has no WT_*; only COLORFGBG=0;15 and TERM=xterm-256color).
- A process could resolve the background itself: WT_PROFILE_ID -> `%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json` (Preview/unpackaged paths differ) -> profile colorScheme (or profiles.defaults, with a `{light,dark}` pair resolved by theme/OS), -> scheme in settings.json `schemes`, fragments (`%LOCALAPPDATA%\Microsoft\Windows Terminal\Fragments\<app>\*.json`, which is where Ubuntu Light lives), or the package's defaults.json. Fragile: JSONC with comments, `wt --colorScheme` and per-tab overrides, backgroundImage/opacity/acrylic change perceived bg, window may be a different profile than the env says, and it does not work in VS Code or conhost.
- Registry: `HKCU\...\Themes\Personalize` AppsUseLightTheme=0 / SystemUsesLightTheme=0 here: the OS mode only; matches WT only for a `system` theme with a light/dark scheme pair (prior note). conhost: `HKCU:\Console` holds the console palette (ColorTable00..15, ScreenColors) applicable to conhost only, and WT ignores it.
- COLORFGBG: the 2.1.337 binary does contain the name 5 times (the earlier note's 0 matches was wrong), in env-name lists and a symbol map; whether it parses it for "auto" theme was not determined. WT, VS Code docs set none.
- WT has no theme API for a child; `wt` CLI has no query verb (Learn command-line-arguments: none found).

## Unknown
- How claude.exe spawns the statusLine child (console inheritance); whether stdin JSON carries the theme.
- WT_PROFILE_ID presence and value inside real WT 1.25 (no WT window probed).
- Inbox conhost's single OSC 11 query behaviour.
- VS Code's terminal-bg fallback verified in source.
