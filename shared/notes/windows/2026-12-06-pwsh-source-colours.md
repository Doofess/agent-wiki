# pwsh and PSReadLine colour defaults, from source (2026-12-06)

Sources: PowerShell/PowerShell master a9cd0454, PowerShell/PSReadLine master a2d143f7, PowerShell/MarkdownRender (read 2026-12-06 through `gh api` raw reads). "This PC" = pwsh 7.7.0, PSReadLine 2.4.5 (the 5.1 module is 2.0.0). Line numbers are for those commits.
Prior notes (not repeated): 2026-12-06-light-backgrounds-and-bg-query.md, 2026-12-06-light-mode-terminal-signals.md.

## Answer
No part of pwsh defines a background colour or detects the terminal's. Everything is a 16-colour ANSI code, so the terminal's palette decides what shows. The one truecolor default is a Markdown code block (below). The only light-theme code in the org is the Show-Markdown theme switch, which you pick by hand. PSReadLine has had an open request to detect the background since 2016 (#464) and has done nothing.

## 1. PowerShell/PowerShell
- Host: `ConsoleHostRawUserInterface.cs` line 1291/1293: `defaultForeground = ConsoleColor.Gray`, `defaultBackground = ConsoleColor.Black` (fields); lines 1338-1406: `BackgroundColor`/`ForegroundColor` just read and write `Console.*Color`. Lines 35-36 store the values read at start-up. No background is set by pwsh.
- Host message colours, `ConsoleHostUserInterface.cs` 1405-1427: FormatAccent Green, ErrorAccent Cyan, Error Red, Warning/Debug/Verbose Yellow, Progress fg Black on bg Yellow. These are ConsoleColor values, mapped to 16-colour codes.
- `NO_COLOR` (ConsoleHostUserInterface.cs line 83) sets `PSStyle.OutputRendering = PlainText`. There is no `COLORFGBG` or OSC 11 anywhere in the repo (code search for COLORFGBG found nothing; the OR-query issue hits were noise).
- `PSStyle.cs` (`src/System.Management.Automation/FormatAndOutput/common/PSStyle.cs`), all 16-colour ANSI:
  - Formatting: FormatAccent `ESC[32;1m` (l.356), TableHeader `ESC[32;1m` (367), CustomTableHeaderLabel `ESC[32;1;3m` (378), ErrorAccent `ESC[36;1m` (389), Error `ESC[31;1m` (400), Warning/Verbose/Debug `ESC[33;1m` (411/422/433), FeedbackName `ESC[33m` (445), FeedbackText `ESC[96m` (457), FeedbackAction `ESC[97m` (469).
  - Progress.Style `ESC[33;1m` (309). The bar is drawn with it reversed, so it is bold yellow in the terminal's palette.
  - FileInfo: Directory `ESC[44;1m` (486: bold, blue BACKGROUND), SymbolicLink `ESC[36;1m` (497), Executable `ESC[32;1m` (508), archives `ESC[31;1m` (623-629), .ps1/.psd1/.psm1/.ps1xml `ESC[33;1m` (632-635).
  - `ForegroundColor`/`BackgroundColor` classes (48-290) hold the 16 named codes (30-37, 90-97 and 40-47, 100-107); `FromRgb` (139, 264) builds `38;2;r;g;b` / `48;2;r;g;b` for the user, not for a default.
  - Only `Dim` (`ESC[2m`, 682) and `Reverse` (697) are not colours. Nothing in PSStyle uses `39m`/`49m`.
- This PC (pwsh 7.7.0, run with `pwsh -NoProfile`): `Directory = ESC[44;1m`, `Progress.Style = ESC[33;1m`, `Formatting.Error = ESC[31;1m`, `TableHeader = ESC[32;1m`, `$Host.UI.RawUI` fg/bg = `Gray/Black` (that is the hard-coded default; it is not the terminal's real colours).
- Issues: PowerShell#24089 "Text contrast issue ... macOS with light theme" (closed, answer: terminal, $PSStyle and PSReadLine settings decide; no code change). #13320 red text unreadable (closed as external; reply: "default background for PowerShell 6+ is black"). #18778 directory colours (closed; workaround `$PSStyle.FileInfo.Directory = "`e[34m"`).

## 2. PSReadLine (`PSReadLine/Cmdlets.cs`)
Defaults come from `ConsoleColor` constants (lines 85-96), turned into 16-colour codes by `VTColorUtils` (map at 1180-1214):
| Token | Constant | Code (this PC) |
|---|---|---|
| Default | `Console.ForegroundColor`, read at reset (l.556-557) | `ESC[37m` |
| Comment | DarkGreen | `ESC[32m` |
| Keyword | Green | `ESC[92m` |
| String | DarkCyan | `ESC[36m` |
| Operator, Parameter | DarkGray | `ESC[90m` |
| Variable | Green | `ESC[92m` |
| Command | Yellow | `ESC[93m` |
| Type, Member | Gray | `ESC[37m` |
| Number | White | `ESC[97m` |
| Emphasis | Cyan | `ESC[96m` |
| Error | Red | `ESC[91m` |
| ListPrediction | `ESC[33m` (l.101) | same |
| ListPredictionSelected | `ESC[48;5;238m` (l.102), 256-colour background | same |
| InlinePrediction, tooltip | `ESC[97;2;3m` (l.168), or `ESC[38;5;238m` (l.169) on Windows older than build 22621 outside WT (l.180-187) | `ESC[97;2;3m` |
| Selection | bg=`Console.BackgroundColor`, fg=`Console.ForegroundColor` (l.583) | `ESC[30;47m` |
- Light handling: none. `ResetColors` has the comment `// TODO: light vs. dark` (l.578) where fg/bg are unknown and fall back to Gray on Black. The code never reads the terminal's background.
- 256-colour or truecolor: `AsEscapeSequence` (l.1116-1157) accepts `#RRGGBB`. A value below 0x100 becomes a 256-colour index, otherwise truecolor. Only the prediction colours are non-16-colour defaults.
- `Set-PSReadLineOption -Colors @{...}` is the only light-mode route; there is no preset.
- Issues: PSReadLine#464 "Detect background color and use a light theme as appropriate" (open, opened 2016-11-09; copied from PowerShell#2183; reporters saw yellow input text on white backgrounds on macOS and CentOS). PSReadLine#3702 "Set DefaultTokenColor to 39m instead of 37m" (open, SteveL-MSFT, 2023-05-30): white text on a light theme is invisible, and `39m` is the terminal default. DHowett's reply: PSReadLine#1626 confirmed conhost supports `39;49` wherever VT is supported, and TypeColor and ContinuationPromptColor should be `39m` as well (MicrosoftDocs/PowerShell-Docs#9358, comment 1307597242). Not merged as of the master commit above.
- Code searches in PSReadLine for `COLORFGBG`, OSC and "light theme" found nothing.

## 3. Elsewhere in the org
- No `COLORFGBG` or OSC 11 query in any PowerShell org repo (`gh search code --owner PowerShell "COLORFGBG"`: 0 hits; the `\]11;?` query: 0 hits).
- `Show-Markdown` / `Set-MarkdownOption -Theme Light|Dark` (PowerShell/PowerShell `src/Microsoft.PowerShell.Commands.Utility/commands/utility/MarkdownOptionCommands.cs` 112-145) calls `SetLightTheme`/`SetDarkTheme` in PowerShell/MarkdownRender `src/VT100EscapeSequences.cs` (l.189-258). Dark is the default (l.193). It is not auto-detected. The Light palette is 16-colour (headers `ESC[4;33m`... `ESC[4;30m`, l.211-215), but the code block (`CodeLight`, l.216, same as Dark) is truecolor `48;2;155;155;155;38;2;30;30;30` and links are `38;5;117` (256-colour).
- PowerShell/DSC `resources/windows_personalization` reads and sets the Windows light/dark app theme. It is not a terminal palette.

## 4. 16-colour vs truecolor, for Ubuntu Light (ANSI black = #F2F2F2)
- Everything pwsh and PSReadLine default to is 16-colour ANSI, so the terminal scheme decides. Codes that vanish or wash out on a light scheme: PSReadLine Number `97` and Inline prediction `97;2;3` (bright white); Default, Type, Member, ContinuationPrompt `37` (Gray/white); and `FeedbackAction 97`. The Selection default `30;47` (black on gray) depends on how the scheme defines 0 and 7.
- Selection and any `Black` (30/40) mapping would turn near-white in Ubuntu Light, so pwsh's Progress bar (fg Black on bg Yellow in the host classes) and the `ESC[30;47m` selection depend on those values.
- Not hit: truecolor defaults, except Markdown code blocks (`48;2;155;155;155` fixed grey) and `38;5;238` prediction/selected-list colours (256-colour fixed dark grey, not palette-based).
- Setting `DefaultTokenColor`, `TypeColor`, `MemberColor`, `ContinuationPromptColor` to `ESC[39m` is the upstream-endorsed fix (not shipped).

## Unknown
- Whether pwsh 7.7's final PSStyle/PSReadLine on the laptop differs (laptop not checked).
- Whether PSReadLine 2.4.5 on this PC was built from the same master commit: the repo's master is newer than the release.
- The GitHub code search is rate-limited (10 per minute), so searches for other terms ("dark mode", "terminal background") were not run org-wide.
