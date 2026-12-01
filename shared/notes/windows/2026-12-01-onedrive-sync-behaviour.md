# OneDrive behaviour for syncing parts of a Claude Code setup (2026-12-01)

Client on this PC: OneDrive 26.212.1029.0006 (HKCU\Software\Microsoft\OneDrive Version). Windows 11 10.0.26300.

## 1. Links
- Documented: "OneDrive doesn't support syncing by using symbolic links or junction points." https://support.microsoft.com/en-us/office/restrictions-and-limitations-in-onedrive-and-sharepoint-64883a5d-228e-48f5-b3d2-eb39e07630fa
- Documented (community, conflicting): Q&A answer says it syncs the target, not the link; 2025 comments say it follows symlinks and uploads the target data, or stalls on them. https://learn.microsoft.com/en-us/answers/a/1284085 . Old KB 3018200 suggests a link as a workaround; applicability unclear.
- Outside junction -> into OneDrive (the intended design): NOT documented anywhere I found. Filesystem-wise the OS resolves the junction, so an app sees ordinary files; OneDrive just sees the real folder change. Untested here (read-only brief).

## 2. Files On-Demand
- Documented: `attrib +p <path>` = Always available (pinned), `-p` locally available, `+u` online-only. https://learn.microsoft.com/sharepoint/files-on-demand-windows . Same as Explorer "Always keep on this device". Pinning a folder downloads contents; new files from the other PC arrive hydrated, in practice (Q&A reports of iPhone-created files staying online-only exist, so verify).
- This PC: on. CldFlt service Running, Start=2; many OneDrive items carry ReparsePoint (placeholders). `attrib` on OneDrive\Projects shows `A R` (no P/U flag), so it is not pinned.

## 3. Conflicts
- Documented only through community/Q&A: when OneDrive cannot merge edits made on two devices it keeps both, adding the device name: `file-PCNAME.ext`. No merge for plain text; Office files co-author. https://learn.microsoft.com/en-us/answers/a/6493295 , https://techcommunity.microsoft.com/discussions/onedriveforbusiness/onedrive-saving-duplicate-files-with-computer-name/4422026
- Sync latency for a small text change: not found in official docs (typically seconds to a minute while both PCs are online and running; that is experience, not a source).

## 4. Git in OneDrive
- No official Microsoft guidance found. Microsoft forum reply: source control in OneDrive "never well-supported"; user reports of `.git` becoming invalid after sync (Sept 2023), duplicate FETCH_HEAD copies. https://techcommunity.microsoft.com/discussions/onedriveforbusiness/onedrive-is-corrupting-my-git-repositories/3898283 , https://techcommunity.microsoft.com/t5/onedrive-for-business/multiple-copies-of-git-fetch-head-files/td-p/2978499 . MathWorks advises keeping repos outside. git's own docs not searched.

## 5. Exclusions
- Documented: names not allowed: `.lock`, CON, PRN, AUX, NUL, COM0-9, LPT0-9, `_vti_`, `desktop.ini`, anything starting `~$`; chars `" * : < > ? / \ |`; leading/trailing spaces; TMP files do not sync. Support page above.
- Path: 400 characters decoded (OneDrive URL path incl. file name) https://learn.microsoft.com/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-limits ; Windows 260 also bites.
- Excluding a folder: users cannot (MS staff: "For folder is not available", Q&A above) except via choose-folders (selective sync) on the account's top-level folders. Admin policy for work accounts only (ignore lists: https://learn.microsoft.com/sharepoint/use-group-policy). Release notes mention new self-service file exclusions for work/school accounts only. Personal account: not found.

## 6. This PC
- OneDrive.exe running (PID 13396, C:\Program Files\Microsoft OneDrive). Personal account signed in (LastSignInResult 0, UserFolder C:\Users\Home Office\OneDrive; the Business value is empty). Subscription state 1, paid.
- Known folders: User Shell Folders Desktop, Documents, Pictures all point to C:\Users\Home Office\... (not OneDrive). So Known Folder Backup is NOT redirecting Desktop/Documents here (OneDrive has its own Documents/Pictures subfolders).
- Notes folder C:\dev\agent-wiki\shared\notes\windows did not exist before this file.
