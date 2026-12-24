# Desktop PC health pass (2026-12-20)

A second health pass on the desktop, on 2026-12-20, after the user reported Claude Desktop dropping the whole desktop to about 10 fps and a general slowdown in games and apps since the Marshell and claude-setup work. It follows the [2026-10-09 baseline](desktop-health-2026-10.md). When asked about PC performance again, check this page and the baseline before re-surveying.

## Claude Desktop stall

- On 2026-12-20, a 13.7 s recording of an idle Claude Desktop window (Claude Code tab, nothing streaming) showed the screen falling to 12-18 updates per second for about 4.5 s, cursor included.
- Most likely cause, not reproduced live: windowed G-Sync following the app's uneven frames. On that day the NVIDIA global profile had G-Sync on for windowed and full screen (the user confirmed it with a screenshot), and Windows "Variable refresh rate" was on. NVIDIA's predefined Claude Desktop profile binds to `claude.exe`, while the driver records the MSIX install as `claude_pzs8sxrjxfjjc` (package `Claude_19.46022.0.0`, Electron 45.8.2).
- Matching user reports: `anthropics/claude-code` issues #26302 and #79220 (open on 2026-12-20), neither by the repo's owner nor answered by Anthropic.
- Ruled out that day: load (busiest process 40% of one core, GPU process 6%), GPU crashes, software rendering.
- On 2026-12-20 the user decided the global G-Sync setting stays as it is (CS2 runs borderless and needs windowed G-Sync). Candidate fixes offered, none applied as of this page: a per-app NVIDIA profile for `claude_pzs8sxrjxfjjc` with G-Sync off; or `"chromiumFlags": ["disable-direct-composition"]` in `%LOCALAPPDATA%\Claude-Data\claude_pzs8sxrjxfjjc\claude_desktop_config.json`.

## General slowdown

Found on 2026-12-20: no orphaned processes and no memory pressure. The load was:

- **Defender.** `MsMpEng` averaged 56% of a core since the 2026-12-18 boot, 1-2 cores while test suites ran. After the changes below, 70% of its remaining scan time was random-named test folders directly under `%TEMP%` (`capture temp *`, `claude-plugin-test-*`, `tmp*`) from the Marshell and claude-setup test suites, 18% AMSI and process-start scans (python launching PowerShell 5.1), 7% the Python313 install. Pointing the suites' temp directory at an excluded folder was offered to the user and not decided as of this page.
- **`%TEMP%`**: 69 GB in 4.19 M files; about 275,630 `.tmp*` folders left by the Marshell test suite between 2026-12-04 and 12-13, `pytest-of-Home Office` 19.7 GB, `Temp\claude` 20 GB.
- **Background CPU**: Corsair iCUE and services about 9% of a core, Marshell and its WebView about 12%, an open Task Manager 10-17%, `dwm` 13.6% with Wallpaper Engine running.
- **Heat and stability**: CPU package 80-91 °C at 162-203 W with radiator fans at 100% and coolant 41 °C; Vcore up to 1.43 V; five Kernel-Power 41 shutdowns without dumps since the baseline (2026-10-17, 11-03 twice, 12-08 twice); stability index 4.3/10.
- **Disk**: `C:\dev\Airport\.claude\worktrees` 248 GB (six Rust `target` dirs make 230 GB; 145 registered worktrees, 110 unregistered folders, 8 with a HEAD on no remote). Left in place; offered to the user.

Healthy that day: NVIDIA driver 621.47 (current), AW3423DW at 3440x1440 175 Hz HDR, PCIe 4.0 x16, RAM at XMP 5200 40-40-40-77 dual channel, BIOS A.I0 (2025-07-31) with microcode 0x12F, both SSDs' SMART clean.

## Baseline items on 2026-12-20

- Boot SSD firmware: still 620241WD. 45 stornvme 11 events since 2026-10-11, each at a boot timestamp. SMART: 2% used, 0 media errors, 42 unsafe shutdowns.
- BitLocker: unchanged (encrypted, protection off, no key protectors).
- Memory integrity (HVCI): still on. FACEIT's `FACEIT_IOMMU` driver is loaded, so check it and Vanguard before turning it off.
- PSD renders: the Temp folder was gone.

## Changed on 2026-12-20

Defender preferences, at the user's request for its lowest effort with protection on (real-time, cloud and tamper protection stay on):

| Preference | Before | After |
|---|---|---|
| `ScanAvgCPULoadFactor` | 50 | 5 |
| `EnableLowCpuPriority` | False | True |
| `DisableCpuThrottleOnIdleScans` | True | False |
| `ThrottleForScheduledScanOnly` | True | False |
| `ScanScheduleDay` | 0 (daily) | 1 (Sunday, quick, 02:00) |
| `DisableScanningNetworkFiles` | False | True |

`DisableArchiveScanning` did not stick (presumably Tamper Protection) and was left.

Path exclusions added (`C:\Riot Games` predates them):

```
C:\dev
C:\Users\Home Office\.claude
C:\Users\Home Office\AppData\Local\Claude-Data
C:\Users\Home Office\AppData\Local\Temp\claude
C:\Users\Home Office\.marshell\logs
C:\Users\Home Office\AppData\Local\npm-cache
C:\Users\Home Office\AppData\Local\pnpm\store
C:\Users\Home Office\AppData\Local\pnpm-cache
C:\Users\Home Office\.cargo\registry
C:\Users\Home Office\AppData\Local\pip\Cache
C:\Users\Home Office\AppData\Local\NuGet
C:\Users\Home Office\.gradle\caches
C:\Users\Home Office\.m2\repository
C:\Users\Home Office\.bun\install\cache
C:\Users\Home Office\AppData\Local\Yarn\Cache
C:\Users\Home Office\AppData\Local\Docker\wsl
C:\Users\Home Office\AppData\Local\wsl
C:\Program Files (x86)\Steam\steamapps
A:\SteamLibrary
A:\World of Warcraft
```

Undo, elevated: `Set-MpPreference -ScanAvgCPULoadFactor 50 -EnableLowCpuPriority $false -DisableCpuThrottleOnIdleScans $true -ThrottleForScheduledScanOnly $true -ScanScheduleDay 0 -DisableScanningNetworkFiles $false`, then `Remove-MpPreference -ExclusionPath <path>` for each path above.

## Tooling notes from that day

- AIDA64 on this PC was Extreme 8.40.8500, an unregistered trial: no command-line reports (`/R` opens the GUI), and it masks GPU temperature and power, the +12 V rail and DIMM part numbers. The agent read its pages out of the window with window messages.
- No ffmpeg was installed; a portable one in the session scratchpad did the frame analysis.

## Temp cleanup on 2026-12-20

Everything in `%TEMP%` older than 48 hours was deleted: 70.55 GB in 3,924,133 files and 2,865,268 folders; C: free space went from 745.64 GB to 822.90 GB. Kept: entries written in the last 48 hours (about 2.15 GB, live session scratchpads among them), 185 unreadable entries, 71 loose agent notes and scripts in the `%TEMP%` root (`handoff-*.md`, `issue-*.md`, `pr*.md` and the like), and `marshell-scout` (0.2 GB). The Marshell test suite's leftover `.tmp*` folders were the bulk; its temp cleanup was not fixed that day.

## Later on 2026-12-20

- **Claude Desktop profile applied.** The user chose the per-app NVIDIA profile. The application `claude_pzs8sxrjxfjjc` was added to NVIDIA's predefined "Claude Desktop" profile beside `claude.exe`, with NVIDIA Profile Inspector 3.0.2.1; that profile already carried `GSYNC - Application State` (`0x10A879CF`) = 1 "Force Off", so no setting was written, and the Base Profile export was hash-identical before and after. Undo: remove that application from the profile in the tool. Whether it cures the stall was untested when this was written: it needs a full restart of Claude Desktop. The next candidate is the `disable-direct-composition` flag above.
- **Memory integrity left on.** Riot's "Vanguard Security Requirements" page (dated 2026-05-31) lists Memory Integrity (HVCI/VBS) among features Vanguard may require, and `VAN: RESTRICTION: 5` is the error for it; FACEIT requires VBS for all players and HVCI where its anti-cheat asks (FACEIT's pages returned 403, wording from search excerpts).
- **Airport build output deleted.** Seven cargo `target` directories under `C:\dev\Airport\.claude\worktrees` (232.4 GB by file size); no worktree, branch or source file was touched. C: had 977.7 GB free afterwards.
- **Core parking** left at the plan's default, on the lead's recommendation.
- **Test temp folders.** The user agreed to hand the fix to the claude-setup lead; the request went to session `claude-setup-lead-e0c0` that evening, with no reply when this was written.
- **Idle temperatures.** On 2026-12-21 the user reported idle CPU temperatures were fine after the cleanup. The 80-91 °C readings above were taken at 162-203 W under Defender and agent load, not at idle, so they describe load temperatures only.
- **BitLocker decryption started.** On 2026-12-21 the user decided they do not need BitLocker. `manage-bde -off` was run on C: and A: (both had been fully encrypted with protection off and no key protectors), and `HKLM\SYSTEM\CurrentControlSet\Control\BitLocker\PreventDeviceEncryption` was set to 1 so that Windows device encryption does not re-encrypt them; remove that value to allow encryption again. About eight minutes in, C: stood at 61.3% encrypted and A: at 11.5%; completion was not observed when this was written (`manage-bde -status` shows it).
- **Claude Desktop stall after the profile.** On 2026-12-21 the user reported that, after restarting Claude Desktop, the stall had not recurred; they suspect the load on 2026-12-20 played a part. The profile and the lower load changed together, so which one fixed it is not established.
- **BitLocker off.** On 2026-12-21 `manage-bde -status` showed C: and A: "Fully Decrypted", 0.0% encrypted, and the user confirmed the drives stay unencrypted.
- **Firmware tool name.** On 2026-12-24 the user pointed out that WD Dashboard is now SanDisk Dashboard and is installed on this PC; the boot SSD was still on 620241WD on 2026-12-23.
- **Boot SSD firmware updated.** On 2026-12-24 the user updated the 2 TB SN850X with SanDisk Dashboard and restarted: `Get-PhysicalDisk` showed 620361WD (was 620241WD). The boot at 09:23:50 that day logged no stornvme event, no BitLocker 24641 event and no Kernel-Power 41; every earlier boot since 2026-10-11 had logged a stornvme 11. One clean boot only: whether the errors and the unexpected shutdowns stay away was not established that day.
