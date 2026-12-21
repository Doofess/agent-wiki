# winget install --force --version <older> over an installed portable (astral-sh.ruff)

Date: 2026-12-21. winget v1.30.320, Windows 11 Pro 10.0.26300. Nothing installed, upgraded or uninstalled.

## Findings

1. **this PC**: astral-sh.ruff is a portable (zip) package, user scope.
   - `winget show --id astral-sh.ruff -e --version 0.17.1` printed `Installer Type: portable (zip)`, Url `.../ruff-x86_64-pc-windows-msvc.zip`, dependency Microsoft.VCRedist.2015+.x64.
   - `winget list --id astral-sh.ruff --details`: `Installer Category: portable`, `Installed Scope: User`, Location `C:\Users\<user>\AppData\Local\Microsoft\WinGet\Packages\astral-sh.ruff_Microsoft.Winget.Source_8wekyb3d8bbwe`, ARP `...\astral-sh.ruff_Microsoft.Winget.Source_8wekyb3d8bbwe`. Installed 0.17.1, available 0.17.8 (`winget show --versions` lists 0.17.8 down to 0.17.4 and below).
   - `ruff --version` printed `ruff 0.17.1`, resolved to that WinGet\Packages folder.

2. **documented (winget-cli source, master, read 2026-12-21)**: without `--force`, `install <id> --version <older>` over an installed package converts to the upgrade flow (`SelectSinglePackageVersionForInstallOrUpgrade`: "Found installed package, converting to upgrade flow", unless `--no-upgrade`, which exits `APPINSTALLER_CLI_ERROR_PACKAGE_ALREADY_INSTALLED`). In the upgrade flow with `--version`, `EnsureUpdateVersionApplicable` refuses a downgrade (`installedVersion < updateVersion` is false): prints "No applicable upgrade found", exit `APPINSTALLER_CLI_ERROR_UPDATE_NOT_APPLICABLE`. So plain install cannot downgrade. Source: https://raw.githubusercontent.com/microsoft/winget-cli/master/src/AppInstallerCLICore/Workflows/UpdateFlow.cpp

3. **documented (source)**: `InstallCommand::ExecuteInternal` opens the installed-packages composite source only `if (!context.Args.Contains(Force))`. So with `--force` no InstalledPackageVersion is found, the flow stays a fresh install, and the downgrade guard (upgrade flow only) never runs. This is why `--force` gets past the upgrade/downgrade logic. Source: https://raw.githubusercontent.com/microsoft/winget-cli/master/src/AppInstallerCLICore/Commands/InstallCommand.cpp

4. **documented (source)**: portable install of an existing package: `VerifyPackageAndSourceMatch` in PortableFlow.cpp errors `APPINSTALLER_CLI_ERROR_PORTABLE_PACKAGE_ALREADY_EXISTS` only when an ARP entry exists with a different package id or source (and `--force` downgrades that to a warning). Same id and same source (our case): no error, `portableInstaller.Install()` runs. No explicit overwrite logic is in that file; file-level behaviour is in PortableInstaller (not readable: path 404 on master). So whether the new files replace the old in the same package folder, and the resulting exit code (0 expected), is **inferred, not observed**. Source: https://raw.githubusercontent.com/microsoft/winget-cli/master/src/AppInstallerCLICore/Workflows/PortableFlow.cpp

5. **documented**: Learn's `--force` text is only "Direct run the command and continue with non security related issues"; it mentions no downgrade. `--version` on `install` says "exact version to install". `--uninstall-previous` is an upgrade option. Learn pages (en-us, newest winget): https://learn.microsoft.com/en-us/windows/package-manager/winget/install and .../upgrade.

## Exit codes (from source names; numeric values not read)
- Plain install, older version, installed newer: UPDATE_NOT_APPLICABLE (0x8A150... family; not verified numerically).
- `--no-upgrade` with installed: PACKAGE_ALREADY_INSTALLED.
- Portable ARP collision, different id/source, no --force: PORTABLE_PACKAGE_ALREADY_EXISTS.
- `--force`, same package: not observed; expected 0.
- Elsewhere in install.ps1 `-1978335107` (0x8A15007D) is the admin-token refusal for portables.

## Not found
- No winget-cli issue or doc stating that `install --force --version <older>` replaces a newer portable. Searched Learn (install, upgrade), winget-cli source, and web searches on "install --force downgrade portable".
- Did not run the install (read-only brief), so replace vs. leave-both is unverified on this PC. An upgrade would also leave the machine at 0.17.1 here, which already equals the target.

## Recommendation
- Reliable route: `winget uninstall --id astral-sh.ruff -e` then `winget install --id astral-sh.ruff -e --version X`. Uninstall of a portable removes the package folder and link; the install is then a clean fresh install with no installed-state logic involved. Not run, but each step is standard documented behaviour.
- To keep `--force`, have the builder prove it once in a scratch environment (a PC where ruff is newer than the pinned version) and compare `ruff --version` after; also check `$LASTEXITCODE`.
