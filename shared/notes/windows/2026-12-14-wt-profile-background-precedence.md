# Windows Terminal: a profile's background colour precedence

Date: 2026-12-14. Product: Windows Terminal 1.25.3131.0 (this PC, `Get-AppxPackage Microsoft.WindowsTerminal*`; `wt --version` printed nothing in the tool shell). Source read is microsoft/terminal `main` on the same date, not the 1.25 tag: a source finding is **documented**, may differ slightly from 1.25.

## Answer: precedence, highest first (documented, source)

1. profile's own `background`
2. `profiles.defaults`' `background`
3. the scheme named by the profile's `colorScheme`
4. else the scheme named by `profiles.defaults`' `colorScheme`
5. else built-in default `colorScheme` = "Campbell" (`#0C0C0C`)

Why: `background` and `colorScheme` are separate inheritable settings, each resolved profile -> defaults -> built-in on its own (`AppearanceConfig.h`: `INHERITABLE_NULLABLE_SETTING(... Background, nullptr)`, `INHERITABLE_SETTING(... DarkColorSchemeName/LightColorSchemeName, L"Campbell")`). Then `TerminalSettings::_ApplyAppearanceSettings` applies the resolved scheme first (`ApplyColorScheme` sets `_DefaultBackground = scheme.Background()`), and afterwards `if (appearance.Background()) _DefaultBackground = appearance.Background()`. So any resolved `background`, even one inherited from defaults, beats any scheme, even the profile's own `colorScheme`. Surprise: defaults `background` + profile `colorScheme` gives the defaults `background`, not the scheme's.
Learn agrees on the profile level: "This overrides `background` set in the color scheme if `colorScheme` is set" (https://learn.microsoft.com/windows/terminal/customize-settings/profile-appearance, section Color settings, fetched via search 2026-12-14).

Source URLs (fetched with the GitHub API, 2026-12-14):
- https://github.com/microsoft/terminal/blob/main/src/cascadia/TerminalSettingsAppAdapterLib/TerminalSettings.cpp (`_ApplyAppearanceSettings`, `ApplyColorScheme`)
- https://github.com/microsoft/terminal/blob/main/src/cascadia/TerminalSettingsModel/AppearanceConfig.h and `.cpp` (inheritable settings, defaults "Campbell", JSON parse of `colorScheme`)
- https://github.com/microsoft/terminal/blob/main/src/cascadia/TerminalSettingsModel/defaults.json (Campbell `background` is `#0C0C0C`; no profile-level `colorScheme` there, so the "Campbell" default comes from the C++ default)

## (a) A profile with none of these set

Gets Campbell, background `#0C0C0C` (documented: Learn profile-appearance page lists colorScheme default `"Campbell"`; source above; defaults.json Campbell `background` `#0C0C0C`). Caveat: if the resolved scheme name matches no scheme, `schemes.TryLookup` fails, nothing is applied and `_DefaultBackground` stays unset (the terminal then uses its own built-in default, not verified here). A user scheme with the same name as a built-in one replaces it (not tested).

## (b) `colorScheme` as `{ "light": ..., "dark": ... }`

Documented (Learn profile-appearance page; FAQ): the Terminal switches by the app's theme, following `theme.applicationTheme` of the selected theme; if that is `system`, the OS theme decides. Source: `_ApplyAppearanceSettings` takes `currentTheme.RequestedTheme()`; if `Default` it uses `Theme::IsSystemInDarkTheme()`; then Light looks up `LightColorSchemeName`, Dark looks up `DarkColorSchemeName`. A plain string sets both names to the same value. Note: the root `theme` key picks the theme, which is the "Windows app mode" input: the string `theme` (`system`/`dark`/`light`, or a custom theme name) and a custom theme's `window.applicationTheme`. Default for `theme` is `system` (Learn appearance page), but the Terminal's default theme is dark on a light OS per the FAQ (v1.16+); a reader should resolve: root `theme` -> if a custom theme, its `window.applicationTheme` -> if `system`/absent, the OS "app mode" (`HKCU\Software\Microsoft\Windows\CurrentVersion\Themes\Personalize\AppsUseLightTheme`, not read in this job).

## (c) `unfocusedAppearance` and focused windows

The profile's focused look is its top-level keys (no `appearance` JSON key exists; `Profile.cpp` only knows `unfocusedAppearance`). `unfocusedAppearance.background` applies only to a pane not in focus: `TerminalSettings::CreateWithProfile` builds a child settings object from `UnfocusedAppearance` and only that one is used for the unfocused state; it takes unset values from the profile's focused appearance (`AddLeastImportantParent(defaultAppearance)`). It does not matter for a focused pane. Its own `colorScheme` and `background` follow the same order as above, within the unfocused object.

## This PC (read-only)

`C:\Users\Home Office\AppData\Local\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json`: `profiles.defaults` = `colorScheme: "Campbell"`, font, startingDirectory; no `background` anywhere; no `schemes` array; no `themes`; no `theme` key; no profile (12, including Git Bash and the two Marshell ones) sets `colorScheme`, `background` or `unfocusedAppearance`. `defaultProfile` is `{574e775e-...}` (PowerShell). So every profile here resolves to Campbell `#0C0C0C`. Other PC unknown.

## Not found / unverified

- The 1.25.3131 tag's source (read `main`).
- The built-in fallback colour when the scheme name does not resolve.
- Runtime check of the rendered colour (not done; no UI probe).
- `WT_PROFILE_ID` handling: a profile GUID can come from a fragment or a dynamic profile; settings.json then may not list it (not searched).
