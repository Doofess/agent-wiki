# VS Code terminals on macOS and Linux, and remote windows: the facts for Doofess/better-tui#17 (2026-12-23)

Versions: VS Code tag `1.151.1` (commit 5333c1dd67, the same as `release/1.151` and the installed build), Electron 43.8.13 (`cgmanifest.json`), Chromium 150.0.7871.250 (Electron `DEPS`), Claude Code 2.1.357. All dated 2026-12-23. **No macOS or Linux machine exists: every fact here is read from source or docs, none observed.** No probe ran and nothing on the PC was changed.

Marks: **read** = source or docs text at the URL; **inferred** = follows from read text, not stated by it; **not settled**.

URL prefixes:
- VS = `https://github.com/microsoft/vscode/blob/1.151.1/`
- DOCS = `https://github.com/microsoft/vscode-docs/blob/main/docs/`
- EL = `https://github.com/electron/electron/blob/v43.8.13/`
- CR = `https://chromium.googlesource.com/chromium/src/+/150.0.7871.250/`

## 1. VSCODE_GIT_IPC_HANDLE

**Form (read)**, VS `extensions/git/src/ipc/ipcServer.ts`:
```ts
if (process.platform === 'win32') { return `\\\\.\\pipe\\vscode-git-${id}-sock`; }
if (process.platform !== 'darwin' && process.env['XDG_RUNTIME_DIR']) {
	return path.join(process.env['XDG_RUNTIME_DIR'] as string, `vscode-git-${id}.sock`);
}
return path.join(os.tmpdir(), `vscode-git-${id}.sock`);
```
- macOS: `$TMPDIR/vscode-git-<id>.sock` (`/var/folders/../T/`). Linux: `$XDG_RUNTIME_DIR/vscode-git-<id>.sock`, else `/tmp/...`. No `-sock` suffix there. Take `<id>` from the file name (`vscode-git-([0-9a-f]{10})`), never compare the directory.

**Hash (read)**, same file: `hash.update(context)` then `.digest('hex').substring(0, 10)` with SHA-256; no context = 20 random bytes. `extensions/git/src/main.ts`: `createIPCServer(context.storagePath)`.

**The path (read)**:
- VS `src/vs/workbench/api/common/extHostExtensionService.ts`: `get storagePath() { return ...workspaceValue(extensionDescription)?.fsPath; }`
- VS `.../extHostStoragePaths.ts`: `URI.joinPath(this._environment.workspaceStorageHome, storageName)` then `URI.joinPath(this._value, extension.identifier.value)`, so `<user data>/User/workspaceStorage/<id>/vscode.git`.
- VS `src/vs/base/common/uri.ts`, `uriToFsPath`: the drive letter is lower-cased **only** for a path shaped `/X:`; `if (isWindows)` turns `/` into `\`. A POSIX path is returned unchanged: **no case change, no realpath, no other edit**.
- The user-data part is `path.resolve`d (VS `src/vs/platform/environment/node/userDataPath.ts`): a trailing slash in `XDG_CONFIG_HOME` disappears, symlinks stay. Hash the normalised string.

## 2. User-data and extensions folders

**Order (read)**, `userDataPath.ts`: `VSCODE_PORTABLE` -> `<it>/user-data`; else `VSCODE_APPDATA` -> `<it>/<nameShort>`; else `--user-data-dir`; else
```ts
case 'darwin': appDataPath = join(homedir(), 'Library', 'Application Support');
case 'linux':  appDataPath = process.env['XDG_CONFIG_HOME'] || join(homedir(), '.config');
return join(appDataPath, productName);   // productName = product.nameShort
```
- Names (**read**): VS `src/vs/platform/agentHost/node/copilot/copilotBuiltinSkills.ts`: "`%APPDATA%\Code` (Insiders: `Code - Insiders`...) macOS: `~/Library/Application Support/Code` Linux: `~/.config/Code`". Docs agree: DOCS `configure/settings.md` ("User settings.json location").
- Devin Desktop (**read**, docs.devin.ai/desktop/devin-desktop-faq): `~/Library/Application Support/Devin/`, `~/.config/Devin/`; legacy `.../Windsurf/` "(read)". "If the new path exists, we will read from it". Not installed here.
- Cursor (**inferred**: installed Windows `product.json` `nameShort: Cursor`, `dataFolderName: .cursor`, plus VS Code's rule; community sources agree; no official doc found): `~/Library/Application Support/Cursor`, `~/.config/Cursor`.

**Extensions folder (read)**, VS `src/vs/platform/environment/common/environmentService.ts`, `extensionsPath`: `--extensions-dir`, else `VSCODE_EXTENSIONS`, else `<VSCODE_PORTABLE>/extensions`, else `~/<dataFolderName>/extensions`. `.vscode` / `.vscode-insiders` (VS `src/vs/base/common/product.ts`: "e.g. ~/.vscode-insiders"; DOCS `configure/extensions/extension-marketplace.md`: `~/.vscode/extensions` on macOS and Linux). `.cursor` (**read**, installed product.json). `.devin`, legacy `.windsurf` (**read**, the Devin FAQ). XDG variables do not move it (flatpak excepted, section 3).

**What reaches the terminal (read)**: VS `src/vs/workbench/contrib/terminal/common/terminalEnvironment.ts` calls `sanitizeProcessEnvironment(env, 'VSCODE_IPC_HOOK_CLI')`; VS `src/vs/base/common/processes.ts` removes `/^VSCODE_(?!(PORTABLE|SHELL_LOGIN|ENV_REPLACE|ENV_APPEND|ENV_PREPEND)).+$/`.
- So `VSCODE_APPDATA` and `VSCODE_EXTENSIONS` set for the editor are **not** in its terminal (unless the shell's own startup sets them). `VSCODE_PORTABLE` is. The git variables come back through the extension's environment collection.
- `--user-data-dir` leaves no variable.

**Portable (read)**: DOCS `setup/portable.md` and VS `src/bootstrap-node.ts` `configurePortable`: Linux `<install folder>/data`; macOS a sibling of the `.app` named `code-portable-data` (Insiders `code-insiders-portable-data`); never on a build whose product.json has `target`.

## 3. Program folders (built-in themes)

Built-ins are `<program>/resources/app/extensions/theme-*` (macOS: `<App>.app/Contents/Resources/app/extensions`).

**Best route on macOS and Linux (read + inferred):** `VSCODE_GIT_ASKPASS_MAIN` minus `/git/dist/askpass-main.js` **is** the built-in extensions folder, for every install kind, AppImage included.
- VS `extensions/git/src/askpass.ts`: `VSCODE_GIT_ASKPASS_NODE: process.execPath`, `VSCODE_GIT_ASKPASS_MAIN: askpassPaths.askpassMain`.
- VS `extensions/git/src/askpassManager.ts`: the copy into user storage is only for `process.platform === 'win32'` setups; "otherwise returns paths relative to the source directory". So on these systems `_MAIN` says nothing about the user-data folder.

**`_NODE` (the extension host's own executable):**
- macOS (**inferred**): `<App>.app/Contents/Frameworks/Code Helper (Plugin).app/Contents/MacOS/Code Helper (Plugin)`. Read: VS `src/vs/platform/extensions/electron-main/extensionHostStarter.ts` `allowLoadingUnsignedLibraries: true`; EL `docs/api/utility-process.md`: then "launched via the `Electron Helper (Plugin).app` helper executable on macOS". Not the `.app`'s main binary, so do not derive folders from its file name alone; cut at the first `.app/Contents/`. The editor's name is still in it.
- Linux (**inferred**): the main binary, e.g. `/usr/share/code/code`.
- Both absent when `git.terminalAuthentication` or `useIntegratedAskPass` is off (round 2 note): then try the usual places.

**Usual places:**
| Install | Program folder | Source |
|---|---|---|
| macOS | `/Applications/Visual Studio Code.app`, `/Applications/Visual Studio Code - Insiders.app` (also `~/Applications`, or anywhere) | read DOCS `setup/mac.md`; Insiders name read in VS `src/vs/platform/agentHost/test/node/missionControlHost.test.ts` |
| deb, rpm | `/usr/share/code`, `/usr/share/code-insiders` | read VS `build/gulpfile.vscode.linux.ts` (`usr/share/' + product.applicationName`), `resources/linux/debian/postinst.template`, `resources/linux/rpm/code.spec.template` |
| snap (classic) | `/snap/code/current/usr/share/code` (`_MAIN` holds the revision number instead of `current`) | read VS `resources/linux/snap/snapcraft.yaml` (`$SNAP/usr/share/@@NAME@@`, `confinement: classic`); `/snap/<name>/current` inferred |
| flatpak | `/app/extra/vscode` (as seen inside the sandbox only) | read github.com/flathub/com.visualstudio.code `code.sh` |
| tarball | wherever unpacked | read DOCS `setup/portable.md` |
| Devin | macOS `Devin.app`, Linux binary `Devin`/`devin` (package `devin-desktop`); exact folders **not settled** | docs.devin.ai FAQ, getting-started |
| Cursor | `/Applications/Cursor.app`, `/usr/share/cursor`, or an AppImage mount that changes each start | **not settled** (not from official docs) |

**snap data:** classic snaps keep `HOME` (read, github.com/canonical/snapd `snap/snapenv/snapenv.go`: `HOME` and `XDG_RUNTIME_DIR` are overridden only `if !info.NeedsClassic()`), and VS Code's `electron-launch` exports no `XDG_CONFIG_HOME`, so user data stays `~/.config/Code`.

**flatpak data (read):** flatpak sets `XDG_CONFIG_HOME=~/.var/app/<id>/config`, `XDG_DATA_HOME=~/.var/app/<id>/data` (github.com/flatpak/flatpak-docs `docs/conventions.rst`); the launcher passes only `--extensions-dir="${XDG_DATA_HOME}/vscode/extensions"`. So user data `~/.var/app/com.visualstudio.code/config/Code`, extensions `~/.var/app/com.visualstudio.code/data/vscode/extensions`. A Claude Code started on the host through `flatpak-spawn --host` does not get those variables: **not settled** which variables it has.

**Commit folder (read):** VS `build/lib/util.ts`: `const useVersionedUpdate = platform === 'win32' && productJson.win32VersionedUpdate; return useVersionedUpdate ? commit.substring(0, 10) : '';`. **Windows only.**

## 4. Light, dark and high contrast, from outside

**What VS Code takes (read)**, VS `src/vs/platform/theme/electron-main/themeMainServiceImpl.ts` `getColorScheme`:
- macOS: high contrast if `shouldUseInvertedColorScheme || shouldUseHighContrastColors`; dark = `shouldUseDarkColors`.
- Linux: `shouldUseHighContrastColors` -> `{ dark: true, highContrast: true }` (the HC **light** theme is never picked on Linux); else dark = `shouldUseDarkColors`.
- Linux `themeSource` is always `system` (`updateSystemColorTheme`).

**What Electron reads (read):**
- macOS dark: `NSApp.effectiveAppearance` best match DarkAqua (CR `ui/native_theme/os_settings_provider_mac.mm`). High contrast: `NSWorkspace...accessibilityDisplayShouldIncreaseContrast` (same file). Inverted: `CFPreferences` key `whiteOnBlack` in `com.apple.universalaccess` (EL `shell/browser/api/electron_api_native_theme.cc`).
- Linux dark: first the GTK theme (dark if its window background is dark, CR `ui/gtk/os_settings_provider_gtk.cc`), then the portal `org.freedesktop.appearance color-scheme`, which wins once read (CR `chrome/browser/ui/views/dark_mode_manager_linux.cc`: "it should always take precedence over the toolkit color scheme"; built by EL `shell/browser/electron_browser_main_parts.cc`). "No preference" (0) is not dark, so light.
- Linux high contrast: GTK `gtk-theme-name` contains both "high" and "contrast" (`os_settings_provider_gtk.cc`). The dark mode manager reads no portal `contrast` key.

**For `$.process.run(argv)`** (read in the 2.1.357 d.ts: no shell; resolves on any exit code; **rejects** when the command cannot start or times out; default 30 s, so pass a short `timeoutMs`). Commands not run here:

| Question | argv | Read of the answer |
|---|---|---|
| macOS dark | `defaults read -g AppleInterfaceStyle` | exit 0 `Dark` = dark; exit non-zero (key absent) = light. Community sources (e.g. docs.rs/crate/dark-light 0.2.0 `src/macos.rs`); the key is listed in EL `docs/api/system-preferences.md`; no Apple doc found |
| macOS invert | `defaults read com.apple.universalaccess whiteOnBlack` | `1` = on; key name read in Electron source |
| macOS contrast | `defaults read com.apple.universalaccess increaseContrast` | `1` = on. **Not settled**: community sources only; whether a terminal without Full Disk Access may read that domain on current macOS was not confirmed. Treat any failure as off |
| Linux dark (first) | `gdbus call --session --dest org.freedesktop.portal.Desktop --object-path /org/freedesktop/portal/desktop --method org.freedesktop.portal.Settings.Read org.freedesktop.appearance color-scheme` | prints `(<<uint32 N>>,)`; 1 dark, 0 and 2 light. `ReadOne` (interface v2) prints one `<>`; `Read` is deprecated but also in v1. Parse `uint32 (\d)`. Read: github.com/flatpak/xdg-desktop-portal `data/org.freedesktop.portal.Settings.xml` |
| Linux dark (fallback) | `gsettings get org.gnome.desktop.interface color-scheme` | `'prefer-dark'` dark; `'default'`, `'prefer-light'` light (GNOME gsettings-desktop-schemas) |
| Linux contrast | `gsettings get org.gnome.desktop.a11y.interface high-contrast`, then `gsettings get org.gnome.desktop.interface gtk-theme` | `true`, or a theme name with "high" and "contrast". Check the a11y key first: on X11 gnome-settings-daemon sends `HighContrast` to GTK while the `gtk-theme` key keeps its value (read: `gsd-xsettings-manager.c`; GTK `gdk/wayland/gdkscreen-wayland.c` does the like) |

**No reliable way:**
- Linux with no portal: VS Code falls back to the GTK theme's background colour, which no command reports. A theme name ending `-dark` is a guess.
- KDE and other non-GNOME desktops: the portal covers dark; high contrast through GTK's settings there is **not settled**.
- A flatpak or a shell with no session bus: the commands may fail; fall back.

## 5. What differs for the design's parts 2 to 4

- Defaults are the **same on all systems** (read): `window.autoDetectColorScheme` false (desktop), `window.autoDetectHighContrast` true (VS `src/vs/workbench/services/themes/common/themeConfiguration.ts`), `terminal.integrated.defaultLocation` `'view'` (VS `src/vs/workbench/contrib/terminal/common/terminalConfiguration.ts`). The order HC, then auto, then `colorTheme` is shared (`getPreferredColorScheme`).
- DOCS `configure/themes.md` says "Windows and macOS support light and dark color schemes"; the code reads the Linux portal too. The docs trail.
- File names are the same: `User/settings.json`, `User/globalStorage/storage.json`, `User/profiles/<id>/settings.json` and `extensions.json`, `User/workspaceStorage/<id>/workspace.json`, `.vscode/settings.json`, `*.code-workspace`. `terminal.integrated.env.osx` / `.linux` are the only per-system setting names met, and the design needs neither.
- Paths are case-sensitive on Linux; `workspace.json` URIs are `file:///home/...` with no drive letter.
- Watching: VS Code writes `storage.json` atomically by rename (read: VS `src/vs/platform/state/node/stateService.ts`, `atomic: { postfix: '.vsctmp' }`). Round 2 saw Claude Code's watch survive a rename **on Windows**. Behaviour with inotify and FSEvents, and the missing-`.vscode` gap there: **not settled** (the engine's watcher source was not readable in the binary).

## 6. Windows with a remote side (WSL, SSH, dev container)

- The git extension runs in the remote extension host, and the remote server applies extensions' environment collections to its terminals (read: VS `src/vs/server/node/remoteTerminalChannel.ts`, `applyToProcessEnvironment`). So `TERM_PROGRAM=vscode`, `VSCODE_GIT_IPC_HANDLE` and the askpass names exist there, all pointing at the **remote** side (**inferred**). `VSCODE_IPC_HOOK_CLI` is set too (read, same file: `env.VSCODE_IPC_HOOK_CLI = ipcHandlePath`), only by the server: **the clearest sign of a remote window**. `_MAIN` under `.vscode-server` is a second sign.
- Server folders (read: VS `src/vs/server/node/server.main.ts`): `~/.vscode-server` (Insiders `-insiders`), user data `<it>/data`, extensions `<it>/extensions`, and `<data>/Machine/settings.json` (the "Remote" settings, which override User; DOCS `remote/ssh.md`). `VSCODE_AGENT_FOLDER` or `--server-data-dir` moves it.
- The handle's hash is of `~/.vscode-server/data/User/workspaceStorage/<id>/vscode.git`, so it matches no desktop user-data folder. The server's `<id>` folder holds `meta.json` (`id`, `configuration`, `name`), written by `extHostStoragePaths.ts`, not the desktop's `workspace.json` (**inferred**).
- **The window's user settings, profile and `storage.json` are on the local machine** (DOCS `remote/wsl.md`: "local user settings are also reused"). Over SSH or in a container a process cannot reach them. It can read the workspace's `.vscode/settings.json` and the Machine settings, which most often hold no theme.
- WSL: the Windows disk is mounted at `/mnt/c` (read, Microsoft WSL docs `filesystems.md`), so the files can be read in a default setup, but nothing in the env names the Windows user folder or the window. A route (ask `cmd.exe` for `%APPDATA%`, match `workspace.json`'s `vscode-remote://wsl+<distro>/...` to the folder) is **not settled** and was not read.
- So: remote window -> today's behaviour. Guard: a Linux machine with its own desktop VS Code, entered by Remote-SSH, has a `~/.config/Code` that is **not** this window's; the "editor known, no match -> user settings" fallback must be skipped when `VSCODE_IPC_HOOK_CLI` is set.
- Platform name (read, 2.1.357 d.ts, `SessionInfo`): `platform?: 'macos' | 'windows' | 'wsl' | 'linux' | 'unknown'`; "`wsl` is Linux under Windows". A dev container or SSH host reads `linux` (**inferred**). A hook answering `$.session.info` whole may leave it out.

## What this changes in the design
1. Part 1: on macOS and Linux the program folder comes from `_MAIN` (better than `_NODE`); the user-data folder only from the hash, never from `_MAIN`.
2. Part 1: the hash candidates add `$XDG_CONFIG_HOME`, `$VSCODE_PORTABLE/user-data` and the flatpak folder. `--user-data-dir` is not found by hashing known folders.
3. Part 2: Linux never takes the HC light theme; macOS takes HC on invert **or** increase contrast.
4. Skip the user-settings fallback when `VSCODE_IPC_HOOK_CLI` is set.
5. No commit folder outside Windows.

## Paths for test fixtures
`~` = home. `<cfg>` = `$XDG_CONFIG_HOME` or `~/.config`. User-data folders hold `User/...`.

| System | Editor | User data | User extensions | Program folder (built-ins in `resources/app/extensions`) | Mark |
|---|---|---|---|---|---|
| macOS | VS Code | `~/Library/Application Support/Code` | `~/.vscode/extensions` | `/Applications/Visual Studio Code.app/Contents` (then `Resources/app/extensions`) | read |
| macOS | Insiders | `~/Library/Application Support/Code - Insiders` | `~/.vscode-insiders/extensions` | `/Applications/Visual Studio Code - Insiders.app/Contents` | read |
| macOS | Cursor | `~/Library/Application Support/Cursor` | `~/.cursor/extensions` | `/Applications/Cursor.app/Contents` | inferred |
| macOS | Devin | `~/Library/Application Support/Devin` (legacy `Windsurf`) | `~/.devin/extensions` (legacy `~/.windsurf/extensions`) | `/Applications/Devin.app/Contents` | data read, program inferred |
| Linux deb/rpm | VS Code | `<cfg>/Code` | `~/.vscode/extensions` | `/usr/share/code` | read |
| Linux deb/rpm | Insiders | `<cfg>/Code - Insiders` | `~/.vscode-insiders/extensions` | `/usr/share/code-insiders` | read |
| Linux snap | VS Code | `<cfg>/Code` | `~/.vscode/extensions` | `/snap/code/current/usr/share/code` | read (`current` inferred) |
| Linux flatpak | VS Code | `~/.var/app/com.visualstudio.code/config/Code` | `~/.var/app/com.visualstudio.code/data/vscode/extensions` | `/app/extra/vscode` | read |
| Linux tarball, portable | VS Code | `<folder>/data/user-data` | `<folder>/data/extensions` | `<folder>` | read |
| Linux | Cursor | `<cfg>/Cursor` | `~/.cursor/extensions` | `/usr/share/cursor` or AppImage mount | inferred |
| Linux | Devin | `<cfg>/Devin` (legacy `<cfg>/Windsurf`) | `~/.devin/extensions` | not settled | data read |
| Windows | all | round 1 and 2 notes | | | observed there |
| remote server | VS Code | `~/.vscode-server/data` (`Machine/settings.json`) | `~/.vscode-server/extensions` | under `~/.vscode-server` | read |

Sample env values (shapes, **inferred** where section 3 says so):

```
# macOS
TERM_PROGRAM=vscode
VSCODE_GIT_IPC_HANDLE=/var/folders/ab/xyz/T/vscode-git-<10hex>.sock
VSCODE_GIT_ASKPASS_NODE=/Applications/Visual Studio Code.app/Contents/Frameworks/Code Helper (Plugin).app/Contents/MacOS/Code Helper (Plugin)
VSCODE_GIT_ASKPASS_MAIN=/Applications/Visual Studio Code.app/Contents/Resources/app/extensions/git/dist/askpass-main.js
# Linux deb
VSCODE_GIT_IPC_HANDLE=/run/user/1000/vscode-git-<10hex>.sock
VSCODE_GIT_ASKPASS_NODE=/usr/share/code/code
VSCODE_GIT_ASKPASS_MAIN=/usr/share/code/resources/app/extensions/git/dist/askpass-main.js
# hash input, both
<user data>/User/workspaceStorage/<id>/vscode.git
```

Downloaded source, for a re-read: `C:\Users\Home Office\AppData\Local\Temp\claude\s\582186495027\scratchpad\vsc17-unix\` (`tree\`, `dl\`).
