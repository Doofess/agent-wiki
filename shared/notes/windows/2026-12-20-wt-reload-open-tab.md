# Windows Terminal: what an open tab keeps when settings.json reloads

Date: 2026-12-20. Product: Windows Terminal 1.25.3131.0 (this PC).
Method: READ FROM SOURCE and docs only. No probe was run and `settings.json` was not written (coordinator's correction: a scout writes nothing outside its scratchpad; a reload touches the owner's windows). Everything below is therefore **documented/source-read, unproved on this PC**.

Source: microsoft/terminal branch `release-1.25` (a branch, not a tag; that it matches build 3131 is unproved). Line numbers are from the files fetched on 2026-12-20 from
`https://raw.githubusercontent.com/microsoft/terminal/release-1.25/src/cascadia/<path>`. Copies are in the scratchpad folder `...\scratchpad\wt-reload\`.

## Answer
After a reload, from the command line:
- (a) `--title`: SURVIVES as the tab's starting title.
- (b) `--suppressApplicationTitle`: LOST (replaced by the profile's value, normally false).
- (c) `--colorScheme`: LOST (replaced by the profile's scheme).

Consequence for capture.ps1: the builder is right that b and c drop, and the reviewer is right to doubt that survival of `--title` helps. The title is still `LIVECHK...` right after the reload, but with suppress now false, the next title escape sequence from claude.exe replaces it, and the lookup by title misses. Survival of --title only holds until the app sets its next title.

Same three set in the profile (`tabTitle`, `suppressApplicationTitle`, `colorScheme`): all three are re-read from the profile on reload, so all survive (a changed `tabTitle` in the file does NOT update an open tab, see below). A profile-based launch is the robust way to keep suppression across reloads.

## Evidence (source)
1. `TerminalApp/TerminalPaneContent.cpp` L340-350, `UpdateSettings`: re-finds the profile by GUID (`settings.FindProfile(_profile.Guid())`, else ProfileDefaults), then `_cache->TryLookup(_profile)` and `_control.UpdateControlSettings(settings->DefaultSettings(), settings->UnfocusedSettings())`. It uses only the profile; it never re-applies the startup `NewTerminalArgs`. (The args are rebuilt only for persistence, in `GetNewTerminalArgs`, L113/L115.)
2. `TerminalApp/TerminalSettingsCache.cpp` L24-41, L44-61: the cache maps profile GUID to `TerminalSettings::CreateWithProfile(settings, profile)`, i.e. profile-only settings (no newTerminalArgs). `Reset` rebuilds it from the new settings.
3. `TerminalSettingsAppAdapterLib/TerminalSettings.cpp`: command-line overrides are applied only at creation, in the `CreateWithNewTerminalArgs` path: `--title` to `_StartingTitle` (L148), `--suppressApplicationTitle` (L169-172), `--colorScheme` via `ApplyColorScheme` (L174-182). The profile path sets `_StartingTitle = profile.TabTitle() or profile.Name()` (L312) and the profile's suppress (L314-316).
4. `TerminalCore/Terminal.cpp` `Terminal::UpdateSettings` (reached from `ControlCore::UpdateSettings`, ControlCore.cpp L922-943):
   - L102 `_suppressApplicationTitle = settings.SuppressApplicationTitle();` overwritten on every reload, so (b) is lost.
   - L96 `UpdateAppearance(settings)` re-applies the profile's colours, so (c) is lost.
   - L128-131 `if (!_startingTitle) { _startingTitle = settings.StartingTitle(); }` set once only, so (a) is sticky and later reloads do not change it.
5. `TerminalCore/TerminalApi.cpp` L90-100 `SetWindowTitle`: an application title is stored only when `!_suppressApplicationTitle`. While suppressed, `_title` stays empty and the starting title shows. After reload drops suppress, the next OSC title is accepted and takes over. (`GetConsoleTitle`'s body was not located in the files fetched; that the display falls back from `_title` to `_startingTitle` is inferred from the two fields' names and the docs, unproved.)
6. `--title` does not set the tab's rename override: `Tab.cpp` L504-506 `_runtimeTabText` is for the user's manual rename; grep of `TabTitle` in Tab.cpp/TerminalPage.cpp finds no use but TerminalPage.cpp L774 (default-terminal handoff).

Docs (Microsoft Learn), for the launch flags and settings: https://learn.microsoft.com/windows/terminal/command-line-arguments (`--title`, `--suppressApplicationTitle`, `--colorScheme`; tip: a changed title persists only with suppressApplicationTitle), https://learn.microsoft.com/windows/terminal/customize-settings/profile-advanced#suppress-title-changes, https://learn.microsoft.com/windows/terminal/tutorials/tab-title. The docs do not describe reload behaviour for open tabs.

## Does a reload fire on any write?
Source: `TerminalApp/AppLogic.cpp` L305-325 `_RegisterSettingsChange`: a folder watcher on the settings folder, events `FileName | LastWriteTime`; when the changed file's basename equals `settings.json` it calls `ReloadSettingsThrottled()` (the FileName event also catches the temp-file-then-rename that editors do). L137-147: the throttle is `delay = 100 ms, debounce = true, trailing = true`, run on the dispatcher thread. So: any write or rename that touches `settings.json` triggers a reload about 100 ms after the last event in a burst. The code seen does no content comparison before this; whether `ReloadSettings` (L375+) skips an unchanged file is unproved (not read in full). Other triggers: `LanguageProfileNotifier` (L149-155) also calls a reload on an input-language change.

## Unproved / not done
- No live probe (forbidden). Not confirmed on this PC that the running 1.25.3131 matches the `release-1.25` branch.
- Whether a content-identical write reloads; the `GetConsoleTitle` fallback body.
- A safe future probe, if the owner wants one: open an own window with `--title X --suppressApplicationTitle`, have a program set its title by OSC, then have the OWNER make a settings save, and read the window title.
