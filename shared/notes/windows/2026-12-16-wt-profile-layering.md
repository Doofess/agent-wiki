# Windows Terminal profile layering: fragment/generator vs profiles.defaults

Date: 2026-12-16. Terminal: 1.25.3131.0 (this PC, `Get-AppxPackage Microsoft.WindowsTerminal*`). Source read at tag v1.25.3131.0, the same build (microsoft/terminal, `src/cascadia/TerminalSettingsModel/`).

## Answers

1. **profiles.defaults beats the fragment/generator.** (documented, from source; this PC's files match the case). A profile's own entry in settings.json wins first, then `profiles.defaults`, then the fragment/generator profile, then the built-in `defaults.json` base. So the Ubuntu tab here resolves `font.face` to "JetBrainsMono Nerd Font" and `colorScheme` to "Campbell". Neither "Ubuntu Sans Mono" nor the Ubuntu purple `#300A24` is used.
2. **Full order, most to least important parent** (CascadiaSettingsSerialization.cpp, `FinalizeLayering`, `MergeInboxIntoUserSettings`, `_addUserProfileParent`, `_parseFragment`):
   1. the profile's own entry in `profiles.list` (the child itself);
   2. user `profiles.defaults` (`baseLayerProfile`), added with `AddMostImportantParent`;
   3. fragment profiles with `"updates": <guid>` aimed at that profile, also `AddMostImportantParent`, but added before step 2 so step 2 ends up ahead of them;
   4. the generator/fragment profile with the same guid (WSL's generated profile, and a fragment such as `Microsoft.WSL`), added with `AddLeastImportantParent`;
   5. built-in defaults: `defaults.json`'s `profiles.defaults` (inbox `baseLayerProfile`, a least-important parent of the user's `profiles.defaults`), then hard-coded setting defaults.
   Resolution is per setting, and nested `font` is per field (`FontConfig` parents set in Profile.cpp ~l.254-263). In the code comment: "Layer default profile defaults -> user profile defaults", then "Layer user profile defaults -> user profiles".
   Order of loading in `CascadiaSettings::LoadAll`: generators run, then `MergeInboxIntoUserSettings`, then `FindFragmentsAndMergeIntoUserSettings`, then `FinalizeLayering`.
3. **What the Ubuntu tab here gets** (this PC's settings.json + fragment, applying the order above):
   - `font.face` JetBrainsMono Nerd Font (defaults), `font.cellHeight` 1.25 (defaults), `font.size` 12 (fragment; defaults sets none).
   - `colorScheme` Campbell (defaults). The fragment's "Ubuntu" scheme is registered but not used by this profile.
   - `startingDirectory` `C:\dev` (defaults beats the fragment's `~`).
   - From the fragment, since neither the user's entry nor defaults sets them: `cursorShape` filledBox, `suppressApplicationTitle` true, `commandline`, `icon`, `pathTranslationStyle` wsl.
   - The user's Ubuntu entry in settings.json is only `guid`, `hidden`, `name`, `source`, so it overrides nothing.
4. **A bare `wt ... <command>` tab with no profile runs as the "Defaults" profile, i.e. `profiles.defaults` itself.** `CascadiaSettings::GetProfileForArgs` (CascadiaSettings.cpp ~l.726-771): with a commandline and no profile name or index (and no commandline match to a profile), it returns `ProfileDefaults()` (the user's base layer profile), and the source comment says it launches "in the Defaults profile". Only when there is no commandline does it use `defaultProfile`. Yes, it is drawn from `profiles.defaults` plus the inbox base.
   - `{3ad42e7b-e073-5f3e-ac57-1c259ffa86a8}` is that profile's runtime guid: the base layer clears its guid and name, and `Profile::_GenerateGuidForProfile` gives it a v5 UUID in namespace `{f65ddb7e-706b-4499-8a50-40313caf510a}` of the name "Default" (UTF-16LE). I computed it with Python and it prints exactly `3ad42e7b-e073-5f3e-ac57-1c259ffa86a8`. That is why it is in no settings file. (The inference that the base layer's name reads "Default" rests on this match, not on a line of source I read.)
   - Caveat: `wt ... <command>` where the commandline matches an existing profile's commandline (`_getProfileForCommandLine`, console hand-off) picks that profile; passing `-p` or `--profile` picks that profile.

## Evidence
- This PC: `Get-AppxPackage Microsoft.WindowsTerminal*` -> 1.25.3131.0. settings.json (`%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json`, 2026-12-15) has `profiles.defaults` = colorScheme Campbell, font {cellHeight "1.25", face "JetBrainsMono Nerd Font"}, startingDirectory `C:\dev`; the Ubuntu entry `{623493e3-49f5-5489-a6d8-815ba8983059}` has no font or scheme. The fragment `...\Fragments\Microsoft.WSL\{623493e3-...}.json` sets colorScheme Ubuntu, font Ubuntu Sans Mono size 12, cursorShape filledBox, and has a `"hidden": true` `updates` entry for the generated `{2c4de342-...}` profile. No `ProgramData` fragments exist.
- Source: `gh api repos/microsoft/terminal/contents/src/cascadia/TerminalSettingsModel/CascadiaSettingsSerialization.cpp?ref=v1.25.3131.0` (and CascadiaSettings.cpp, Profile.cpp, Profile.h). Release tag v1.25.3131.0 exists (also v1.26.3133.0 is newer).
- Learn (https://learn.microsoft.com/en-us/windows/terminal/json-fragment-extensions, profile-general): says `defaults` applies to all profiles and fragments can add or modify profiles via `updates`. **Learn does not state the layering order**; it is from source only. Not found: a Learn page that gives the order explicitly (searched "profiles defaults inheritance order").

## Unverified
- How the Ubuntu tab actually renders on screen: not checked, as no window may be opened and no process API exposes a tab's resolved font or scheme. The answer is the source's, applied to this PC's files. A way to check later: open the tab and compare the background with `#0C0C0C` (Campbell) against `#300A24`, or Settings UI > Ubuntu > Appearance (opens a window).
- Other PC (laptop): not looked at; same version needed for the same source.
