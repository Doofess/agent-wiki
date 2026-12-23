# Cross-platform installer facts: packages, Python, PATH, PEP 668, VS Code settings

Date: 2026-12-23. For the spec replacing `install.ps1` (wiki `claude-setup/2026-12-23-generic-installer.md`, I2 to I5).
Marks: **observed** = this PC (Windows 11 26300, winget 1.30.320, read-only); **read** = vendor page or package index, fetched 2026-12-23; **inferred** = not run. Nothing about macOS or Linux was observed.

## Contradicts or bends a decision

1. **G2, merge gate fails open.** `plugins/lead/hooks/hooks.json` runs `python -I -S ... check; exit 0` (observed in the repo). Where `python` does not exist, the gate passes silently. The agents' guard hooks in `.claude/agents/*.md` also say `python`; a missing command is a non-blocking error, so they fail open too unless `onFailure: "block"` is set (earlier engine notes `claude-code/2026-11-30-setup-review-r1-engine-facts-2.1.332.md`, not re-run). No bare name is safe on all three (section 2).
2. **I2, macOS.** Found no supported route that puts `~/.local/bin` on PATH with neither sudo nor a profile edit (section 3).
3. **I2, Linux.** Works only conditionally: stock `~/.profile`, only if the folder exists at login, so a new login is needed.
4. **I2, Claude Code.** Its native installer puts `claude` in `~/.local/bin` but does not change PATH; its docs tell the user to edit the shell config.
5. **I3, apt alone is not enough**: vendor repositories for `code`, `powershell`, `claude-code` (and in practice `gh`, Node); no `ruff` in any current stable/LTS release; several designer tools missing (section 1).
6. **I3, Homebrew** has no `vtracer` and no `rembg`. PowerShell is a community formula built from source, not Microsoft's supported route.
7. **I5.** Ubuntu 22.04 `python3` is 3.10. Current `rembg` (2.0.97) needs Python >=3.12, so Debian 12 (3.11) passes I5 but cannot run it.
8. Installing the designer tools does not make the designer portable: `cutout.py` calls `py -3.13` and `capture.js` reads `LOCALAPPDATA` (observed by grep).

## 1. Packages

### Core tools

| Tool | winget (observed `winget show`) | Homebrew (read, formulae.brew.sh) | apt (Ubuntu/Debian; every apt install needs sudo) |
|---|---|---|---|
| git | `Git.Git` | formula `git` | distro `git` |
| gh | `GitHub.cli` | formula `gh` | vendor repo `https://cli.github.com/packages stable main`; distro packages are old and the maintainers warn 2.45/2.46 are broken |
| Node LTS | `OpenJS.NodeJS.LTS` (26.15.1) | formula `node` (26.15.1 today; it follows Current, so it will leave LTS, inferred); `node@24` is keg-only | NodeSource: `https://deb.nodesource.com/setup_lts.x` (script sets `26.x`; run with sudo) |
| PowerShell 7 | `Microsoft.PowerShell` (7.7.1) | formula `powershell` (7.7.1, depends on `dotnet`); the cask is gone | vendor repo packages.microsoft.com, package `powershell` |
| VS Code | `Microsoft.VisualStudioCode` | cask `visual-studio-code` | vendor repo `https://packages.microsoft.com/repos/code`, package `code` |
| ruff | `astral-sh.ruff` | formula `ruff` | not in Ubuntu 22.04/24.04/26.04 or Debian 12/13 (only Debian testing) |
| Claude Code | `Anthropic.ClaudeCode` (no auto-update) | cask `claude-code` (stable channel) or `claude-code@latest` (no auto-update) | vendor repo `https://downloads.claude.ai/claude-code/apt/stable stable main`, package `claude-code`; or native installer `curl -fsSL https://claude.ai/install.sh \| bash` (no sudo, auto-updates; vendor's recommended) |
| Python 3.11+ | `Python.Python.3.13` / `.3.14`, or `Python.PythonInstallManager` | `python@3.13`, `python@3.14` | distro `python3` where new enough |

PowerShell on PMC (read from the `Packages` indexes): amd64 has 7.7.1 for Ubuntu 26.04, 24.04 and Debian 13, 7.6.11 for Debian 12. arm64 is listed for Debian 12/13, **not** in the Ubuntu 24.04/26.04 arm64 indexes (both answered 200 with thousands of packages and no `powershell`). For arm64 Linux, Learn's alternate-install page lists `powershell-7.6.6-linux-arm64.tar.gz` (its Ubuntu page's Arm note is about 32-bit). Learn's repo script: download `packages-microsoft-prod.deb` for `$ID/$VERSION_ID`, `sudo dpkg -i`, `apt-get update`, `apt-get install powershell`.
macOS without Homebrew: Microsoft's supported route is the signed `.pkg` from GitHub releases (needs admin).
Homebrew itself needs sudo once and asks the user to add `brew shellenv` to a profile. Its install page requires macOS Sequoia 15 or later and puts Intel Macs in Tier 3 (read), so I3 does not cover every Mac.
Claude Code requirements: macOS 13+, Ubuntu 20.04+, Debian 10+.

URLs: [PS Ubuntu](https://learn.microsoft.com/en-us/powershell/scripting/install/install-ubuntu), [PS Debian](https://learn.microsoft.com/en-us/powershell/scripting/install/install-debian), [PS macOS](https://learn.microsoft.com/en-us/powershell/scripting/install/install-powershell-on-macos), [PS alternate](https://learn.microsoft.com/en-us/powershell/scripting/install/alternate-install-methods), [gh Linux](https://raw.githubusercontent.com/cli/cli/trunk/docs/install_linux.md), [NodeSource script](https://deb.nodesource.com/setup_lts.x) (its GitHub DEV_README is stale: 22.x), [VS Code Linux](https://code.visualstudio.com/docs/setup/linux), [Claude setup](https://code.claude.com/docs/en/setup), [ruff](https://docs.astral.sh/ruff/installation/), [brew install](https://docs.brew.sh/Installation).

### Distro versions (read: [Debian madison](https://qa.debian.org/madison.php), [Ubuntu madison](https://people.canonical.com/~ubuntu-archive/madison.cgi))

| Release | python3 | gh | nodejs | ImageMagick | Inkscape | resvg | pastel | svgo (`node-svgo`) | vtracer |
|---|---|---|---|---|---|---|---|---|---|
| Ubuntu 22.04 | **3.10** | 2.4.0 | 12 | 6.9 | 1.1.2 | 0.8.0 (old) | none | none | none |
| Ubuntu 24.04 | 3.12 | 2.45.0 | 18 | 6.9 | 1.2.2 | none | none | none | none |
| Ubuntu 26.04 | 3.14 | 2.46.0 | 22 | 7.1.2 | 1.4.3 | 0.46.0 | 0.11.0 | none | none |
| Debian 12 | 3.11 | 2.23.0 | 18 | 6.9 | 1.2.2 | none | none | none | none |
| Debian 13 | 3.13 | 2.46.0 | 20 | 7.1.1 | 1.4 | 0.45.1 | none | none | none |

So Python 3.11+ is the distro `python3` on Ubuntu 24.04 and 26.04, Debian 12 and 13. Ubuntu 22.04 has only a `python3.11` package at `3.11.0~rc1` (universe). `rembg` showed in no Debian or Ubuntu row. git is fine everywhere (2.34 to 2.53).

### Designer tools (from `Get-DesignerTools` and step 10b of `install.ps1`, read only)

| Tool | winget (observed) | Homebrew | apt | Vendor route where none |
|---|---|---|---|---|
| Python 3.13 | `Python.Python.3.13` | `python@3.13` | distro only on Debian 13 | - |
| rembg `[cpu,cli]` | pip | none | none | pip in a venv, or pipx (PEP 668). Debian venv needs `python3-venv` |
| Playwright + Chromium | npm | npm | npm | `npx playwright install chromium`; Linux may need `install-deps` (system packages, sudo) ([browsers](https://playwright.dev/docs/browsers)) |
| resvg | `linebender.resvg` (0.51.0) | `resvg` | table above | [release tarballs](https://github.com/linebender/resvg/releases): linux x86_64/aarch64, macOS |
| ImageMagick 7 | `ImageMagick.ImageMagick` | `imagemagick` | 7 only on Ubuntu 26.04, Debian 13 | [releases](https://github.com/ImageMagick/ImageMagick/releases): AppImage x86_64, portable tar.xz linux/macOS |
| Inkscape | `Inkscape.Inkscape` | cask `inkscape` | `inkscape` | - |
| pastel | `sharkdp.pastel` | `pastel` | Ubuntu 26.04 only | [releases](https://github.com/sharkdp/pastel/releases): `.deb` amd64/arm64, tarballs |
| svgo | npm | `svgo` or npm | npm | `npm install -g` with a distro/NodeSource Node needs sudo or a user prefix (inferred) |
| vtracer 1.0.0 | none (pinned zip) | none | only unreleased Debian/Ubuntu | [1.0.0 release](https://github.com/visioncortex/vtracer/releases): macOS arm64/x86_64 and Linux musl arm64/x86_64 tarballs |

Recraft is a remote HTTP MCP server (no install).

## 2. The Python command

- **Homebrew (read, [Language runtimes](https://docs.brew.sh/Language-Runtimes-and-Packages)):** `python3` is in Homebrew's `bin`; bare `python` only in `$(brew --prefix python)/libexec/bin`, not on PATH by default. macOS also ships `/usr/bin/python3` from the Command Line Tools, "usually older" ([Python on macOS](https://docs.python.org/3/using/mac.html)); if brew's `bin` is not on PATH, `python3` may be that one (inferred).
- **Ubuntu/Debian (read, [python-is-python3](https://packages.debian.org/trixie/python-is-python3)):** `python3` only; the package `python-is-python3` (exists on all releases above) adds `/usr/bin/python`.
- **Windows, python.org installer (`Python.Python.3.x`):** the 3.13.15 `exe.msi` File table lists `python.exe` and `pythonw.exe`, no `python3.exe` (observed, read of the cached MSI). So on a fresh PC `python3` falls to the `WindowsApps` alias; without a manager, that is the Store stub, which returns an error when given arguments ([Learn](https://learn.microsoft.com/windows/dev-environment/python#frequently-asked-questions)). 3.14's MSI not checked. This PC has a `Python313\python3.exe` that is a byte-identical copy of `python.exe` dated two months later: a later copy (inferred; by what is unknown), so do not take this PC as proof.
- **Windows, Python install manager (`Python.PythonInstallManager`):** docs provide `python`, `py` and `python3` ("not meant to be widely used or recommended"); it calls the traditional installer deprecated ([Python on Windows](https://docs.python.org/3/using/windows.html)). Observed: its `WindowsApps\python3.exe` ran 3.15.0, from PowerShell and Git Bash.
- **Claude Code hooks (read, [hooks](https://code.claude.com/docs/en/hooks)):** shell form runs `sh -c` on macOS/Linux, Git Bash on Windows (PowerShell without it); exec form (`args`) looks `command` up on PATH and on Windows needs a real `.exe`.
- **Answer:** no single bare spelling is guaranteed. Options (inferred, untested): the installer writes the absolute interpreter path (`sys.executable`) into every command it installs, including the installed plugin copy (a Homebrew versioned path can break on upgrade); or a POSIX fallback that **selects** the interpreter first (`command -v python`, else `python3`) and runs the script once, never `python ... || python3 ...`, which reruns a script that exits non-zero (that order avoids the Store stub on Windows; fails under PowerShell). On stock Ubuntu with Python 3 only, `python3` is right.

## 3. PATH and `~/.local/bin`

### Ubuntu / Debian
- Debian's `skel.profile` (bash 5.2.37 and master, read from [sources.debian.org 5.2.37-2](https://sources.debian.org/data/main/b/bash/5.2.37-2/debian/skel.profile) and [salsa master](https://salsa.debian.org/debian/bash/-/raw/debian/master/debian/skel.profile)) prepends `$HOME/.local/bin` **if the directory exists**, in `~/.profile`: **login shells** only, and not if `~/.bash_profile` or `~/.bash_login` exists. Ubuntu's and bookworm's own files were not read (Launchpad 403).
- Desktop terminals (non-login) get it by inheriting the session's PATH, so a folder created after login appears after logging out and in (inferred). Launchpad [bug 1968007](https://bugs.launchpad.net/ubuntu/+source/bash/+bug/1968007) reports it missing on 22.04.
- zsh does not read `~/.profile` (inferred).
- No-profile-edit route: `~/.config/environment.d/*.conf` with `PATH=$HOME/.local/bin:$PATH`; reaches processes started by the systemd **user** manager (e.g. GNOME Terminal), not SSH sessions; next login (read, [environment.d(5)](https://manpages.ubuntu.com/manpages/noble/en/man5/environment.d.5.html)).

### macOS (zsh)
- `~/.local/bin` is not a default PATH entry (inferred; Claude Code's docs give the line to add to `~/.zshrc`).
- `path_helper` appends the lines of `/etc/paths.d/*` to PATH ([man page](https://keith.github.io/xcode-man-pages/path_helper.8.html)); community sources say it runs from `/etc/profile` and `/etc/zprofile`, i.e. **login shells** (Terminal.app opens login shells). Writing there needs sudo (root-owned, inferred), applies to all users, and `~` is not reliably expanded, so it needs the literal home path ([forum](https://developer.apple.com/forums/thread/694154)).
- Per-user without sudo: a line in `~/.zprofile` or `~/.zshrc`, which I2 rules out.

### Claude Code's native installer (read, [troubleshoot](https://code.claude.com/docs/en/troubleshoot-install))
- Puts `~/.local/bin/claude` (Windows `%USERPROFILE%\.local\bin\claude.exe`); "prints the fix with that note but doesn't change PATH itself". Homebrew and apt installs do not use that folder.

### Windows (observed)
- `~\.local\bin` is in the registry **user** Path here; `claude` resolved there from cmd, Windows PowerShell 5.1, pwsh 7 and Git Bash (`bash --login -i`). These probes inherited the parent's PATH, so they show a User Path entry reaches all four, not how a newly added one spreads: already-open terminals keep the old PATH.

## 4. PEP 668

- It only stops installers (pip) from installing into the base interpreter outside a venv; running a standard-library script is unaffected (read, [PEP 668](https://peps.python.org/pep-0668/)).
- Debian 12+ marks `python3` ([release notes](https://www.debian.org/releases/bookworm/amd64/release-notes/ch-information.en.html)); Homebrew marks its Python (read).
- ruff: macOS `brew install ruff`. Ubuntu/Debian: `pipx install ruff` (apt `pipx`, universe on Ubuntu; lands in `~/.local/bin`; do not run `pipx ensurepath`, which edits profiles, inferred), or Astral's standalone `curl -LsSf https://astral.sh/ruff/install.sh | sh` to `~/.local/bin` with `RUFF_NO_MODIFY_PATH=1` (seen in the script; without it it may edit profiles).

## 5. VS Code user settings.json (read, [settings](https://code.visualstudio.com/docs/configure/settings), [JSON](https://code.visualstudio.com/docs/languages/json))

- Windows `%APPDATA%\Code\User\settings.json`; macOS `$HOME/Library/Application Support/Code/User/settings.json`; Linux `$HOME/.config/Code/User/settings.json`. Profiles: `.../User/profiles/<id>/settings.json`.
- It is **JSON with Comments** (`//`, `/* */`; trailing commas accepted with a warning). Python's `json` cannot parse that, and parse-and-rewrite loses comments (inferred).

## Not established

- Whether python.org 3.14 ships `python3.exe`; Ubuntu's and bookworm's own `~/.profile`; how Store-installed or WSL setups behave; any macOS or Linux run.
- Homebrew git's version (the fetch gave an implausible number, so none is recorded).
- Debian 11 not queried.
