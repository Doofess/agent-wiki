# Syncing the setup through OneDrive

Which parts of the setup sync between the user's PCs through OneDrive, and why. History, with dates.

## The facts (2026-12-01)

- **Claude Code (2.1.333, engine-scout probes; [notes](notes/claude-code/2026-12-01-onedrive-sync-memory-and-config.md)):**
  - `autoMemoryDirectory` moves the auto-memory folder. It is honoured at user level and in a clone's local `.claude/settings.local.json`, which beats user level; the project file is ignored.
  - At user level, every project shares the one folder, with no per-project subfolder and no placeholders. Only a leading `~` expands; the path must otherwise be absolute.
  - A junction at `projects/<key>/memory` worked under bypass permissions but was refused under dontAsk.
  - The project key is the git root path with every non-alphanumeric character replaced by `-`, the same on any PC.
  - `CLAUDE_CONFIG_DIR` would move credentials and per-session state too.
- **OneDrive (platform-scout; [notes](notes/windows/2026-12-01-onedrive-sync-behaviour.md)):**
  - Microsoft says it doesn't sync through symlinks or junctions.
  - Git repos in it break, by community reports.
  - When both PCs edit a file, it keeps both copies, the second named `file-PCNAME`, with no merge.
  - `attrib +P` pins a folder on the device, and Files On-Demand is on here.
  - The client is running and signed in on the desktop, and Desktop and Documents aren't backed up.

## The user's decisions (2026-12-01)

1. **What syncs:** auto-memory and keybindings (plus user-level extras, empty today). The user already hands loose files over through `OneDrive\Projects` themselves. Repos, agent-wiki, credentials and per-session state stay off OneDrive.
2. **One shared memory, for this setup's projects only:** claude-setup and every clone installed with `install.ps1 -Project`, set through each clone's local `autoMemoryDirectory`. The desktop has memory in 9 project folders (80 files). Inwire, Aidan's Edits and the other projects outside the setup keep their own per-PC memory.
3. **Where:** `<OneDrive>\Claude`, pinned "Always keep on this device".
4. **First sync:** merge, and flag clashes. Each PC's files are copied in without overwriting, a same-name file with different text is kept as both and flagged, and `MEMORY.md` indexes are merged line by line. `-Check` reports OneDrive conflict copies.
5. **Keybindings:** kept in step with `<OneDrive>\Claude\keybindings.json`, the newer copy winning at each install. There's no file link, because Developer Mode is off.

Built as Doofess/claude-setup#143 (installer-dev). The marshell and omnichannel-platform leads were told the same day.
