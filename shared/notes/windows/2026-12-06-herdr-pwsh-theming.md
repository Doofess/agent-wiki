# How herdr themes pwsh inside its own tabs (from source)

Date: 2026-12-06. Scout: platform-scout. Question: marshell#345 (restyle pwsh tabs without touching the user's pwsh settings).

## Answer first
herdr injects no colour into pwsh. No `$PSStyle`, no `Set-PSReadLineOption`, no `COLORFGBG`, no temp profile, no `-NoProfile`. The visual change comes from the terminal emulator: pwsh and PSReadLine write 16-colour ANSI (SGR 30-37, 90-97), and herdr repaints those 16 indices with its own theme palette. It also answers colour queries (OSC 10/11, CSI ? 996 n, mode 2031) from the theme. The one thing injected into pwsh is a prompt wrapper, and it only reports the cwd.

Searched: pwsh|powershell|PSReadLine|PSStyle|COLORFGBG|NoProfile|COLORTERM|TERM_PROGRAM|Set-PSReadLineOption in all three clones (src, crates, vendor, defaults). No hit sets a colour.

## Versions compared
Local clones (2026-11-28) against GitHub `master` on 2026-12-06:

| Repo | Clone HEAD | GitHub master |
|---|---|---|
| herdrdev/herdr-app | 4c14b47 | a5b0c75 (196 ahead) |
| herdrdev/herdr-core | c0a21b9 | 23bae62 (19 ahead) |
| herdrdev/herdr | e8d7d97 | fc0f99a (5 ahead) |

I re-read the newer files through `gh api .../contents/...?ref=<head>`. Every mechanism below is unchanged at the new heads. Line numbers are the clone's; the new head's lines are given where they moved.
- herdr-core `windows_exec.rs`: `PROMPT_HOOK` L92, `own_shell` L96-100, identical at 23bae62.
- herdr-core `ghostty-vt/src/lib.rs`: `set_display` L570, `on_color_scheme` L370, mode 2031 L590 at 23bae62 (clone: L568, L368, L588).
- herdr-app `vt.rs`: `set_theme` L828, `apply_theme` L837, palette set L849, `minimum_contrast` L1973 at a5b0c75 (clone: L800, L809, L821, L1903).
- herdr-app `terminal.rs`: `display_update` L280, `refresh_theme` L302 at a5b0c75 (clone: L230, L252).
- herdr-app `window.rs`: `shell()` L103, `is_dark(window.appearance())` L4588 at a5b0c75 (clone: L102, L4356).
- The core's Windows ConPTY code was rewritten between the two core commits (new `windows_pty.rs`, `windows_console.rs`). That does not touch theming.

## 1. Mechanisms

herdr-app is the GUI window. herdr-core (`hc`) runs the terminals. The older `herdr` repo is a separate TUI multiplexer that draws inside a host terminal. Its panes show the host's palette, and it has its own pwsh prompt hook (below).

### a. Its own 16-colour palette (the main mechanism)
- herdr-app `src/settings.rs` L30-94: built-in `Palette { background, foreground, selection, cursor, ansi: [u32;16] }` presets. Dark: graphite, ink, moss. Light: `PAPER` (L68-78). Theme files in `themes/<name>.json` carry the same `ansi: [String;16]` (L104-114).
- herdr-app `src/vt.rs` L83-102, `theme()` builds `Theme { fg, bg, cursor, selection_bg, palette16, minimum_contrast }` from the settings' `ansi0..ansi15`.
- herdr-app `src/vt.rs` L809-823, `apply_theme`. It takes the 256-entry base palette, overwrites indices 0-15 and sets fg, bg and cursor on the emulator (libghostty-vt):
  ```rust
  let mut palette = self.base_palette;
  for (i, rgb) in t.palette16.iter().enumerate() { palette[i] = c(*rgb); }
  ghostty_terminal_set(self.term, GHOSTTY_TERMINAL_OPT_COLOR_PALETTE, &palette ...);
  ```
  Indices 16-255 stay Ghostty's defaults (L537 comment: "The built-in 256-color palette, which the theme's 16 colors override"). A program can still recolour them with OSC 4.
- So pwsh's `ESC[93m` (CommandColor) lands on `ansi11` of the active theme. SGR 39/49 (default fg/bg) land on the theme's foreground and background.
- `minimum_contrast` (herdr-app `settings.rs` L411, default 1.0 = off; `vt.rs` L1903-1905) re-lightens or darkens any cell's fg that falls under the ratio: `fg = readable(fg, bg.unwrap_or(theme.bg), minimum_contrast)`. This is opt-in (range 1..21). It is the render-time safety net for text a program colours badly. Graphics keep their colours (`preserves_graphics_color`).
- The `PAPER` comment (settings.rs L66-67) states the design rule: "Every ANSI color stays readable on white (bright white is ink, not white: programs write it as 'strong' text)". Its `ansi7` is 0x5f6068 and `ansi15` is 0x111214.

### b. Env vars
herdr-core `crates/herdr-core/src/api/run.rs` L249-251 (`child_env`):
```rust
env.insert("TERM".into(), "xterm-256color".into());
env.insert("COLORTERM".into(), "truecolor".into());
env.insert("TERM_PROGRAM".into(), "ghostty".into());   // L265-266 adds TERM_PROGRAM_VERSION
```
herdr-app `src/hc.rs` L500 also sends `TERM_PROGRAM: "herdr"`, which the core rewrites to `ghostty` (run.rs L261-264). These are identity vars. `IDENTITY_VARS` is at `api.rs` L30. No `COLORFGBG`, no `NO_COLOR`. pwsh ignores all of these for colour choice.

### c. Colour queries answered from the theme (no effect on pwsh, which never asks)
- herdr-app `terminal.rs` L220-242 (`DisplayFacts`, `display_update`, `initial_display`). It sends `{"fg","bg","cursor","cell"}` as hex to the core. `hc.rs` L501 passes it as `display` in `terminal.run`. `hc.rs` L530 does the same on attach.
- herdr-core `ghostty-vt/src/lib.rs` L568-598 `set_display`. It sets the emulator's default fg, bg and cursor, and derives light or dark from the background's luma: `dark = (r*299 + g*587 + b*114)/1000 < 128` (L583). If mode 2031 is on and a colour changed, it queues `CSI ? 997 ; <1|2> n`. L368-372 `on_color_scheme` answers `CSI ? 996 n`. Tests: `ghostty-vt/src/tests.rs` L22-41 expect `ESC]10;rgb:...`, `ESC]11;rgb:...`, `ESC[?997;1n`. The core's built-in defaults are fg `#ffffff` and bg `#282c34` until a viewer sends its own.
- Programs that query (TUIs, agents) therefore see the theme's real bg, not a guess. pwsh and PSReadLine do not query.

### d. Shell start-up injection: a prompt wrapper, cwd only
herdr-core `platform/windows_exec.rs` L89-101:
```rust
pub(super) const PROMPT_HOOK: &str = "$global:__hc_prompt = $function:prompt; function global:prompt { $p = & $global:__hc_prompt; \
     $l = $ExecutionContext.SessionState.Path.CurrentLocation; \
     if ($l.Provider.Name -eq 'FileSystem') { try { [Environment]::CurrentDirectory = $l.ProviderPath } catch {} }; $p }";
vec![exe, "-NoExit".into(), "-Command".into(), PROMPT_HOOK.into()]   // exe = first pwsh.exe on PATH, else powershell.exe
```
Chosen in `config.rs` L55 (`None => own_shell()`), reached from `api/run.rs` L17 when no argv is given. herdr-app `window.rs` L102-108 `shell()` repeats the pwsh-else-powershell pick for agent lines.

The older `herdr` repo's hook (`src/pane.rs` L2080-2097, `WINDOWS_POWERSHELL_SHELL_INTEGRATION_COMMAND`, applied L2144-2150) is the same idea plus an OSC 9;9 cwd report:
```
$global:__HerdrOriginalPrompt = $function:prompt; function global:prompt { $out = @(& $global:__HerdrOriginalPrompt) -join ' '; ... $out += $esc + ']9;9;' + $loc.ProviderPath + $esc + '\' ...; $out }
```
Its comment: no double quotes allowed, because powershell.exe 5.1 mangles `\"` in the command line; and the original prompt must run first, or `$?` is reset (verified on 5.1).

Neither hook sets a colour, a PSReadLine option or `$PSStyle`. Neither uses `-NoProfile`, `-File`, a temp profile or env-var injection. The ghostty shell-integration scripts vendored in `herdr/vendor/libghostty-vt/src/shell-integration/` cover bash, elvish, fish, nushell and zsh only. There is no pwsh script.

## 2. Scoping, and the user's profile
- Nothing is written to `$PROFILE` or any global config. The theme lives in herdr's own `settings.json` and `themes/`. The pwsh hook is a command-line string passed per spawn.
- The user's profile does load. There is no `-NoProfile`, and `-NoExit -Command <hook>` runs the hook after the profile, so `$function:prompt` is whatever the profile defined. The hook captures it and wraps it.
- The hook is idempotent in the old repo (`if ($null -eq $global:__HerdrOriginalPrompt)`). The core's version is not guarded and would double-wrap on re-source. That is not a concern for a once-per-spawn command.
- Consequence for the user's own colour choices: a profile that calls `Set-PSReadLineOption -Colors @{ Command = 'Red' }` still wins for names, because the names map to indices. The theme only decides what `Red` looks like. A profile that sets 24-bit or 256-colour values bypasses the palette. herdr does nothing about that.

## 3. Light versus dark
- The theme is chosen from the person's `appearance` (System, Light or Dark; `settings.rs` L416-435, L583-590 `compose(..., system_dark)`). System follows the OS: `window.rs` L79-80 `is_dark`, L4356-4360 (`dark != self.system_dark` then `apply_look`). Defaults: dark is graphite, light is paper (L83-84).
- Live switch of a running tab: `apply_look` (window.rs L953-971) calls `term.view.read(cx).refresh_theme()` for every terminal. That runs `Grid::refresh_theme` (terminal.rs L252-259): `self.vt.set_theme(theme)` re-sets the palette (vt.rs L800-807; the row cache is cleared) and sends `display_update` facts to the core only if fg, bg, cursor or cell changed. The core's `set_display` then pushes the mode-2031 report (`CSI ? 997`) to programs that subscribed.
- Effect on pwsh: pwsh's text is stored as palette indices and default flags. The emulator re-renders the whole screen, scrollback included, with the new palette at once. No escape sequence is sent to pwsh and no prompt redraw is needed. Already printed output recolours too. That is the big advantage of palette-index rendering over baking RGB into the stream.
- herdr (the TUI) changelog: "Windows panes pick up the host terminal's light or dark colors from the start, so apps no longer default to dark mode inside a light terminal. (#1530, #4369)" (`CHANGELOG.md` L123). It also notes "Pane applications now receive semantic light/dark query responses and live Mode 2031 updates when the host appearance changes. (#714)" (L362).

## 4. What is fragile on Windows (evidence from this PC unless marked documented)
Tested 2026-12-06 on this PC (pwsh 7.7.0 with PSReadLine 2.4.5; Windows PowerShell 5.1.26100.10068 with PSReadLine 2.0.0):
- pwsh 7.7 / PSReadLine 2.4.5 colours: CommandColor `ESC[93m`, StringColor `36`, ParameterColor `90`, OperatorColor `90`, VariableColor `92`, KeywordColor `92`, CommentColor `32`, DefaultTokenColor `37`, TypeColor and MemberColor `37`, NumberColor `97`, ErrorColor `91`, EmphasisColor `96`. All are 16-colour, so a palette repaint covers them.
- Exceptions to the 16-colour rule on 7.7:
  - `ListPredictionSelectedColor = ESC[48;5;238m` is 256-colour index 238, outside the 0-15 override, so a palette repaint does not touch it.
  - `InlinePredictionColor = ESC[97;2;3m` is bright white, faint and italic. The `dim` attribute means the emulator's own faint rendering decides the look, and on a light theme `ansi15` is near-black so it still reads. A theme must keep ansi15 and ansi7 legible on the background.
- `$PSStyle` (7.x): `Formatting.ErrorAccent = ESC[36;1m`, `TableHeader = ESC[32;1m`, `FileInfo.Directory = ESC[44;1m`. This last one is a blue background plus bold. It is a 16-colour index, but dark-blue-on-light-theme legibility depends on the theme's ansi4 and bg.
- 5.1 / PSReadLine 2.0.0: option colours are legacy `ConsoleColor` names (e.g. CommandColor `[93m`, ErrorColor `[91m`; `DefaultTokenColor` `[37m`). There is no inline prediction (`InlinePredictionColor` is empty). `Host.UI.RawUI.BackgroundColor` and `ForegroundColor` report `Black` and `Gray`. 5.1's `Write-Host -ForegroundColor` goes through the console API. ConPTY translates it to SGR 30-37 and 90-97, so the same 16 slots apply (ConPTY translation: documented behaviour, not re-proved here).
- `DefaultTokenColor`, `TypeColor` and `MemberColor` are `37` (index 7, "white/grey"), not SGR 39. So on a light theme the user's plain typed text is index 7, and the theme must make `ansi7` dark. herdr's `PAPER` does exactly that.
- Other fragile points:
  - A user who sets 24-bit values (`#rrggbb`), uses oh-my-posh or starship with hard-coded RGB or 256 colours, or sets `$PSStyle` to RGB, bypasses the palette. Only an opt-in `minimum_contrast` pass (render-time) rescues unreadable cells.
  - `-NoExit -Command <string>` on 5.1 needs the snippet free of double quotes (herdr `pane.rs` L2087-2092, verified there on 5.1).
  - Stock Windows ConPTY swallows some replies to programs. herdr-core ships Microsoft's `conpty.dll` and `OpenConsole.exe` beside its exe (`16-core-platform-schema.md` ConPTY section; `platform/windows.rs`). That matters only for programs that query colours, not for pwsh.
  - Running as `-Command` leaves `$?` and `$LASTEXITCODE` clean only if the wrapped prompt is called first (herdr's note).
  - PSReadLine's `Set-PSReadLineOption -Colors` is session-global and never touched, so there is nothing to undo on exit.

## Not found or not examined
- No herdr code path that sets pwsh colours through PSReadLine, `$PSStyle`, `COLORFGBG`, a temp profile or a `-File` start. If there is a mod or plugin that does, it is in none of the three repos' `src`, `crates` or `defaults`.
- I did not run herdr itself. The light-versus-dark runtime path is read from source only.
- GitHub compare lists only 300 files per call. For herdr-app (196 commits, 300 files) the diff view may be truncated. I re-read the specific functions at the new head instead (above) and found them unchanged in substance.
- The laptop's pwsh and PSReadLine versions are unchecked.

## Lessons for Marshell (safe to paste into the public issue)
1. Restyle by repainting the 16 ANSI palette slots, not by changing pwsh. Both PowerShell 5.1 and 7 (with PSReadLine 2.0 to 2.4) write their syntax, prediction, error and `$PSStyle` colours as SGR 30-37 and 90-97. Replace slots 0-15 and the default foreground, background and cursor in the tab's own emulator, and every such colour follows the theme with no change to the shell. This PC's pwsh 7.7 and 5.1 confirm it: every colour in `Get-PSReadLineOption` is a 16-colour code, except the selected list-prediction background, which is 256-colour index 238.
2. Keep light and dark as two full palettes, and make each pass a legibility check. PSReadLine uses `ESC[37m` (index 7) for plain tokens and `ESC[97m` (index 15) for numbers and the dimmed inline prediction. On a light background those slots must be dark ink, not white.
3. Store colour as palette indices, not baked RGB. On a theme or OS-appearance change, swap the palette and repaint the screen and scrollback. Nothing is sent to the shell, no prompt redraw is needed, and the output already printed recolours.
4. If you also answer colour queries (OSC 10, 11, `CSI ? 996 n`, mode 2031), feed them from the same theme and derive dark or light from the background's luminance. Push `CSI ? 997 ; 1|2 n` on change. pwsh does not ask, but TUIs and agents running in the tab do.
5. Leave the user's profile alone. Do not use `-NoProfile`, and do not write `$PROFILE`. If a hook is needed (for example cwd reporting), pass it per spawn as `-NoExit -Command <snippet>`. It then runs after the profile, wraps the `prompt` function the profile defined, calls the original first so `$?` survives, and uses no double quotes, because 5.1 mangles them in the command line.
6. Guard against what a palette cannot cover: 24-bit and 256-colour values from prompt themes (oh-my-posh, starship), or from a user's own PSReadLine settings. Offer an opt-in minimum-contrast pass at render time (recolour any cell whose foreground falls below a ratio against its background, default off). Keep graphics and images untouched.
7. Set `TERM=xterm-256color` and `COLORTERM=truecolor` in the tab's environment. Neither pwsh nor PSReadLine reads them to choose colours, so they are not a styling lever.
