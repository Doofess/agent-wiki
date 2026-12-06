# Windows PowerShell 5.1 writes ModuleAnalysisCache into the cwd when USERPROFILE is overridden

Date 2026-12-07. Product: Windows PowerShell 5.1.26100.10068 (this PC), PowerShell 7.7.0 for comparison. All "this PC" unless marked documented. Context: SIM 0041.

## Answer
Mechanism proven on this PC. Culprit in the repo: strongly suspected, not run end to end.

Windows PowerShell 5.1 builds the cache folder from the known folder LocalApplicationData, which it resolves through the PROCESS's USERPROFILE. LOCALAPPDATA is ignored. If a child gets any USERPROFILE other than the real one, the cache is written to `<cwd>\Microsoft\Windows\PowerShell\ModuleAnalysisCache`, the exact stray path. (Guess on why: the override breaks the lookup so the base is empty and the path turns relative. Observed: `[Environment]::GetFolderPath('LocalApplicationData')` returns an empty string with USERPROFILE='.'. An absolute fake USERPROFILE also lands in cwd.)

Suspect: `tests/test_agent_hooks.py` line 2201, `env = {"USERPROFILE": home}` (home is a `tempfile.mkdtemp`), passed through `run_capture` (line 2111-2121) to `powershell.exe -NoProfile -NonInteractive -Command ... capture.ps1`. The child's cwd is the python process's cwd: the worktree root under `python tests/run.py`. I did NOT run that test (capture.ps1 opens a Windows Terminal demo window). Why a lone module run did not recreate it: guess, the cache is written on a background thread "sometime after a module is imported" (documented), so it needs the process to live long enough; capture.ps1 may or may not. No other test sets USERPROFILE for a 5.1 child (grep of tests/: test_advisor, test_pre_merge, test_statusbar set it for python children only). check_edit.py passes the full environment: not a cause.

## Evidence (scratch: `C:\Users\Home Office\AppData\Local\Temp\claude\s\760471114144\scratchpad\ps-cache2\`, child started with .NET ProcessStartInfo, cwd = an empty scratch folder, PSModulePath removed)
- LOCALAPPDATA unset, '', '.', 'sub', or an absolute scratch path: no file in cwd (cache stays in the real folder).
- PSModuleAnalysisCachePath='mycache' (relative): `\mycache` 77661 bytes in cwd. Documented: the variable is a full path including file name.
- USERPROFILE='.' or 'nowhere' or an absolute scratch folder, then `Get-Module -ListAvailable` and a 12 s sleep: `\Microsoft\Windows\PowerShell\ModuleAnalysisCache` 76959 bytes in cwd.
- Same with `Import-Module Microsoft.PowerShell.Utility -Force; Start-Sleep 20`: file of 2467 bytes (same order as the stray 4252). Same without the sleep: no file (background write is cut off at exit).
- USERPROFILE removed entirely: normal folder, no file. USERPROFILE='': `GetFolderPath` throws and `Get-Module` fails with "type initializer for AnalysisCache threw".
- Commands that did not trigger it with a 7 s sleep: ConvertFrom-Json, Get-CimInstance, Get-FileHash, Get-NetAdapter alone. It needs a module scan or import and a process that lives about 10 s or more.
- pwsh 7.7.0 with USERPROFILE overridden, same cwd test: no file.
- Fix check: USERPROFILE override plus `PSModuleAnalysisCachePath=<scratch>\fixcache\c`: cwd empty, cache (76959 bytes) in the named file.
- Side effect: my probes refreshed the real cache `%LOCALAPPDATA%\Microsoft\Windows\PowerShell\ModuleAnalysisCache` (LastWriteTime now 2026-12-07 01:33); harmless, PowerShell does this itself.
- Docs (Learn, about_Environment_Variables, PSModuleAnalysisCachePath section, 7.6 view): 5.1 default `$Env:LOCALAPPDATA\Microsoft\Windows\PowerShell`, written on a background thread after a module is imported. https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-7.6 . The page says LOCALAPPDATA; this PC shows 5.1 does not read that variable.

## Smallest fix (suggest)
1. In `tests/test_agent_hooks.py` `run_capture`: add `PSModuleAnalysisCachePath=os.path.join(folder, "cache")` to `env` (folder is the per-call temp dir already cleaned up). One line, covers every capture test and any later one that overrides USERPROFILE. Alternative: `cwd=folder` on that `subprocess.run`, but capture.ps1 may read its cwd.
2. Safety net: ignore `/Microsoft/` in `.gitignore`, so `git add -A` cannot commit it again. The roster test that caught it stays.
3. Rule for new tests: any 5.1 child with an altered USERPROFILE gets PSModuleAnalysisCachePath set.

Not verified: that this exact test writes the file (needs a run of that test from a scratch cwd, with a window; only the lead or live-checker should run it).
