# winget: "not permitted from an administrator context" on portable installs

Date: 2026-12-05. winget on this PC: v1.30.310 (`winget --version`). Laptop's version unknown (likely the same 1.30.x).
Marks: **this PC** = run here; **documented** = source or issue; **inference** = mine, untested.

## 1. The code and the conditions
- Exit code `0x8A15007D` = -1978335107 = `APPINSTALLER_CLI_ERROR_ADMIN_CONTEXT_ACTION_PROHIBITED` (documented: winget-cli `AppInstallerErrors.h` on master, line 148; the issue below quotes -1978335107).
- Message on master (resource `AdminContextActionProhibited`): "This operation is not permitted from an elevated process because it uses data writable without administrator privileges. Try again from a non-administrator context." The user's wording ("The requested operation is not permitted from an administrator context on packages installed within the user scope.") is the 1.30.310 string. Issue #6701 quotes a near-identical one. Same code, same guard.
- The guard is `EnsureNotRunningWithNonDefaultFullToken` (WorkflowBase.cpp). It fires when the process holds the FULL token of a split-token (UAC-filtered) account, i.e. it is elevated. It does NOT test mere Administrators-group membership (maintainer JohnMcPMS in #6363 and #6701; #6363 was a bug where it did, fixed in 1.29/1.30).
- For portables, PortableFlow.cpp (master) runs the guard in `InitializePortableInstaller`, `PortableInstallImpl` and `EnsureSupportForPortableInstall` whenever the portable scope is not `Machine`. The scope comes from: the uninstalled/installed record (upgrade only), else `--scope`, else the settings `installBehavior` scope requirement, else its preference. With none of those set, scope is Unknown, which is not Machine, so the guard fires. A FRESH install is therefore blocked from an elevated shell with no `--scope machine`. No existing record is needed. PR #6678 ("scoped portable blocker", merged 2026-11-13, in 1.30) and PR #6634 (1.31 notes, `user-scope-elevation-guards.md`) are the changes that added the block for portable installs and upgrades outside machine scope.
- Other callers of the same guard: uninstall, repair, upgrade-with-uninstallPrevious, font ops, and any operation on an installed user-scope package whose data is user-writable (`EnsureSupportForInstalledPackageOperation`). Rationale (#6344): the uninstall command and files sit in HKCU / %LOCALAPPDATA%, writable by a standard user, so an elevated process using them is an elevation-of-privilege path.
- Why ImageMagick and Inkscape worked: they are exe/msi, passed `--scope machine`, and are not portable. The guard only covers portable and user-scope data.

Fit to the laptop: the symptom (two portables, no `--scope`, others fine) matches "shell was elevated" exactly. Nothing else is needed to explain it.

## 2. Non-elevated cases
- Admin account, UAC "never notify" (ConsentPromptBehaviorAdmin=0), EnableLUA=1: the account still has a split token. A normal shell holds the limited token, so no error; an elevated shell holds the full one, so error. Setting only changes the prompt.
- UAC fully off (EnableLUA=0), or built-in Administrator with FilterAdministratorToken=0: no limited token exists, so no non-default full token; per the maintainer in #6363 "disabling UAC should also avoid the problem" (documented, not run).
- Stale user-scope record: does not matter for a fresh install (the decision is token + scope). It matters only for upgrade/uninstall/"already installed" paths run elevated, where the recorded scope is User. Inference: an elevated `winget install` of an already-user-installed portable hits the upgrade/installed-scope path and the same error.
- Yes, a non-elevated terminal can hit it: issue microsoft/winget-cli#6701 (open; opened for 1.30.310). Intune Endpoint Privilege Management (BeyondTrust) auto-elevates `winget.exe` while the parent pwsh/Windows Terminal show Elevated = No. The maintainer says winget logs `Level[1]` = IsRunningAsAdmin (group check), which is not the token test, so the log line alone does not prove elevation. Fix hoped for 1.31. Anecdotal workarounds there: Microsoft.WinGet.Client module, downgrade to 1.29.250.
- Another way: a terminal launched from an elevated parent, or "Run as administrator" saved on the shortcut or on Windows Terminal.

## 3. What an installer should do
Documented facts: winget `--scope machine` for portable installs to `%ProgramFiles%\WinGet\Packages` (root setting `portablePackageMachineRoot`) and links to `C:\Program Files\WinGet\Links` (**this PC**: `winget --info` prints "Portable Links Directory (Machine) C:\Program Files\WinGet\Links", "Portable Package Root C:\Program Files\WinGet\Packages"). User scope: `%LOCALAPPDATA%\Microsoft\WinGet\Packages` and `...\Links`. Learn: https://learn.microsoft.com/windows/package-manager/winget/settings (portablePackageMachineRoot).
Recommended (inference, from the code above):
1. Test elevation: `([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)` (true only for a full token; **this PC**: False in this shell).
2. Elevated: pass `--scope machine` for portables (what ImageMagick/Inkscape already get). Another repo reached the same fix: CtrlCarlitos/dotfiles PR #371 (portables default to user scope; moved to machine). The machine Links dir may not be on the running shell's PATH: re-read the Machine PATH or call the exe by full path (not verified here: whether winget adds it to Machine PATH).
3. Not elevated: omit `--scope` (user scope), the pre-existing path. `--scope machine` from a non-elevated shell is expected to fail or prompt for elevation (not tested).
4. Never mix: a package already recorded in user scope cannot be changed from an elevated shell. Check `winget list --id <id>` first; if it exists in user scope and the shell is elevated, skip it (it is installed) rather than reinstall.
5. Treat exit code -1978335107 (0x8A15007D) as its own case with a message: "run this step from a non-elevated terminal" or "this package must be machine scope". Match the code, not the English text.
6. Refusing to run elevated is the alternative; the guard exists because elevated + user-writable data is an escalation path, so for a user-scope-heavy toolchain (ruff, bun, jq here are user portables) a non-elevated run is the cleaner contract. Mixed (machine for Inkscape/ImageMagick needs UAC anyway) argues for: run non-elevated, let winget prompt for those, or run elevated and use machine for portables. User decision.
Stale user-scope portable record: detect with `winget list --id X` and the HKCU key (below). Clear from a NON-elevated shell: `winget uninstall --id X --scope user` (fails elevated). If that breaks, manual cleanup is: delete `%LOCALAPPDATA%\Microsoft\WinGet\Packages\<id>_Microsoft.Winget.Source_8wekyb3d8bbwe`, the link in `...\WinGet\Links`, and the HKCU Uninstall key of the same name (inference; not run; do it only with the user's consent).

## 4. Read-only commands for the laptop
```
# elevated now? (True = full token = cause)
([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
whoami /groups | Select-String 'Mandatory Label'     # Medium = limited, High = elevated
whoami /groups | Select-String 'S-1-16-12288'        # present only if elevated
Get-ItemProperty HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System | Select EnableLUA,ConsentPromptBehaviorAdmin,FilterAdministratorToken
winget --version
winget list --id linebender.resvg ; winget list --id sharkdp.pastel     # already installed? scope shown by 'winget list' details
Get-ChildItem HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall | ? PSChildName -match 'resvg|pastel'
Get-ChildItem HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall | ? PSChildName -match 'resvg|pastel'
Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages","$env:ProgramFiles\WinGet\Packages" | ? Name -match 'resvg|pastel'
Get-CimInstance Win32_Process -Filter "ProcessId=$PID" | select ParentProcessId   # then check parent's elevation in Task Manager
# Intune/EPM: any BeyondTrust or Endpoint Privilege Management service?
Get-Service | ? { $_.DisplayName -match 'Privilege|BeyondTrust' }
```
Reading it: Medium + error = EPM auto-elevation or #6701 (log: `%LOCALAPPDATA%\Packages\Microsoft.DesktopAppInstaller_8wekyb3d8bbwe\LocalState\DiagOutputDir`, line from `PortableFlow.cpp`). High = shell elevated, which is the plain cause. HKCU key present = stale/previous user-scope record.
**This PC** reference: Medium integrity, EnableLUA=1, ConsentPromptBehaviorAdmin=5, FilterAdministratorToken unset; `winget list --id sharkdp.pastel` shows pastel 0.12.0 in the user scope; HKCU Uninstall key `sharkdp.pastel_Microsoft.Winget.Source_8wekyb3d8bbwe` exists; package folder under `%LOCALAPPDATA%\Microsoft\WinGet\Packages`. So user-scope portable install works here non-elevated.

## Sources
- https://github.com/microsoft/winget-cli/issues/6701 (non-elevated hit; maintainer analysis)
- https://github.com/microsoft/winget-cli/issues/6363 (token vs group; fix)
- https://github.com/microsoft/winget-cli/pull/6344, /6634, /6678
- Source read: PortableFlow.cpp, WorkflowBase.cpp, AppInstallerErrors.h, winget.resw (raw.githubusercontent.com microsoft/winget-cli master, 2026-12-05). The definition of `IsRunningWithNonDefaultFullToken` was not located.
- https://github.com/CtrlCarlitos/dotfiles/pull/371
- Learn settings: https://learn.microsoft.com/windows/package-manager/winget/settings
Not found: Learn return-codes page (winget-cli returncodes.md path 404). Local 1.30.310 string not extracted from the .pri.
