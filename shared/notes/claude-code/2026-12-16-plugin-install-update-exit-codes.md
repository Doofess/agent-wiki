# claude plugin install / update: output and exit codes

Engine: Claude Code 2.1.348. Date: 2026-12-16. All **observed** (probe), scratch `CLAUDE_CONFIG_DIR` with no login, local-path marketplace `probemkt` with one plugin `tiny` 1.0.0. `CLAUDECODE`, `CLAUDE_PID`, `CLAUDE_CODE_*` removed from env. Probe folder removed afterwards.

| Case | Command | Output (abridged) | Exit |
|---|---|---|---|
| a. update, already latest | `plugin update tiny@probemkt` | `tiny is read from its folder, <path>: nothing to update...` then `✔ tiny is already at the latest version (1.0.0).` (repeated runs identical) | **0** |
| a'. update, newer version listed | same after bumping marketplace.json + plugin.json to 1.1.0 | `✔ Plugin "tiny" updated from 1.0.0 to 1.1.0 for scope user. Restart to apply changes.` (worked without a marketplace refresh, as a local-path marketplace is read live) | 0 |
| b. install, already installed | `plugin install tiny@probemkt` | `✔ Plugin "tiny@probemkt" is already installed (scope: user) — it loads in place from <path>...` | **0** |
| c1. install, marketplace not added | `plugin install tiny@nomkt` | `✘ Failed to install plugin "tiny@nomkt": Plugin "tiny" not found in marketplace "nomkt". No marketplace by that name has been added...` | **1** |
| c2. install, plugin not in marketplace | `plugin install nope@probemkt` | `✘ ... Plugin "nope" not found in marketplace "probemkt". Your local copy may be out of date — try claude plugin marketplace update probemkt.` | **1** |
| c3. update, plugin not in marketplace | `plugin update nope@probemkt` | `✘ Failed to update plugin "nope@probemkt": Plugin "nope" not found` | **1** |
| c4. update, marketplace unknown | `plugin update tiny@nomkt` | `✘ Failed to update ...: Plugin "tiny" not found` | **1** |
| c5. update, listed but not installed | `plugin update tiny@probemkt` before install | `✘ Failed to update ...: Plugin "tiny" is not installed` | **1** |
| d. sign-in | all of the above | ran with an empty config folder, no credentials: no account needed (local-path marketplace; a GitHub or git marketplace's network fetch not probed) | n/a |

Notes:
- Install prints the failure line before the "Installing plugin ..." line in the captured 2>&1 order (stderr/stdout interleave), so match on the `✘` text or exit code, not line order.
- Messages are on both streams mixed; the exit code is the reliable signal.
- `--marketplace <source>` takes a source (owner/repo, URL, path), not a marketplace name, and the plugin as a bare name. `plugin install tiny --marketplace probemkt` gave `Invalid marketplace source format` exit 1 (read from `--help`, 2.1.348: "Install <plugin> (its bare name) from the marketplace at this source ... A marketplace not added yet is added first, in user settings"). Use `name@marketplace` once the marketplace is added.
- `--json` on both prints one machine-readable result line, "same exit codes" (help text, not probed). Non-TTY stdin/stdout needs `-y` only for marketplace-declared commands.
- `update` scope default is auto-detect; `install` default is user.

Unknown: exit codes for git/GitHub marketplaces (network failure, offline), a plugin cached rather than read in place (a git-sourced plugin may print different "nothing to update" text; exit code for it not probed), a scope mismatch, and `--json` output shape.
