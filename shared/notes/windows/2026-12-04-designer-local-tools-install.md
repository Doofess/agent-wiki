# Designer local tools: install, detect, upgrade on a fresh Windows 11 PC (no cargo)

Date: 2026-12-04. For Doofess/claude-setup#197 and #198 (spec #182). Evidence is **this PC** (winget 1.30.310, Windows 11 Pro 10.0.26300, PowerShell 7, not elevated; `winget show`, `winget list`, registry and file reads only; nothing installed or changed) or **documented** (winget-pkgs manifests read through a GET of the repo contents, vendor docs, PyPI JSON). A claim marked "inferred" was not run.

Common flags for every winget call: `--source winget --accept-source-agreements --accept-package-agreements --silent --disable-interactivity`.

## Summary table

| Tool | Route | Needs elevation | Detect | Upgrade |
|---|---|---|---|---|
| resvg 0.50.0 | winget `linebender.resvg` (portable zip, alias `resvg`) | no | `winget list --id linebender.resvg -e` exit 0 | `winget upgrade -e --id linebender.resvg` |
| ImageMagick 7.1.2-36 | winget `ImageMagick.ImageMagick` (Inno, Q16-HDRI) | **yes (machine scope only)** | registry Uninstall / `C:\Program Files\ImageMagick-*\magick.exe` | `winget upgrade -e --id ImageMagick.ImageMagick` |
| Inkscape 1.4.4 | winget `Inkscape.Inkscape` (MSI) | **yes (machine scope only)** | `C:\Program Files\Inkscape\bin\inkscape.com` | `winget upgrade -e --id Inkscape.Inkscape` |
| svgo 4.1.0 | `npm install -g svgo` | no | `npm ls -g svgo --depth=0 --json` | `npm install -g svgo@latest` |
| pastel 0.12.0 | winget `sharkdp.pastel` (portable zip) | no | `winget list --id sharkdp.pastel -e` exit 0 | `winget upgrade -e --id sharkdp.pastel` |
| vtracer CLI 1.0.0 | GitHub release zip (no winget, no cargo) | no | file test | re-download newer tag |
| Python 3.13 | winget `Python.Python.3.13` | no with `--scope user` | `py -3.13 -c ...` exit 0 | `winget upgrade -e --id Python.Python.3.13` |
| rembg 2.0.88 | `py -3.13 -m pip install "rembg[cpu,cli]"` | no | `py -3.13 -m pip show rembg` | `py -3.13 -m pip install -U "rembg[cpu,cli]"` |
| Playwright 1.65.2 + Chromium | `npm install playwright` in the folder, then `npx playwright install chromium` | no | node `executablePath()` + file test | `npm install playwright@latest`, then `npx playwright install chromium` |

## Machine-wide without elevation

- **Cannot be installed without elevation (this PC, 2026-12-04):** ImageMagick.ImageMagick and Inkscape.Inkscape. `winget show --id <id> -e --scope user` printed "No applicable installer found" for both; `--scope machine` found the installer. The manifests carry `Scope: machine` (ImageMagick Inno exe; Inkscape MSI). So `install.ps1` must expect a UAC prompt (winget starts it; under a non-elevated parent the user clicks) or run elevated, and must not pass `--scope user` for these two.
- Python.Python.3.13 has both scopes; **user** needs no elevation. The machine scope manifest has `ElevationRequirement: elevatesSelf`, so it prompts. Use `--scope user`.
- resvg and pastel are portable zips; `--scope user` (the default) installs under `%LOCALAPPDATA%\Microsoft\WinGet\Packages`. Never pass `--scope machine` for them.
- Elevation here: `net session` exit 2 in the probe shell, so the shell was not elevated; the user's UAC prompt covered the 2026-12-04 installs of the two machine-scope tools (Inkscape and ImageMagick are in `C:\Program Files`).

## Per tool

### resvg (documented, plus this PC's detection)
- No cargo needed. winget id `linebender.resvg` 0.50.0, released 2026-11-11, `InstallerType: zip` with nested portable `resvg.exe`, alias `Commands: resvg`, x64 and arm64 (manifest read via the winget-pkgs repo contents API). `winget show --scope user` and `--scope machine` both resolve it. Direct fallback: https://github.com/linebender/resvg/releases/download/v0.50.0/resvg-win-x86_64.zip.
- Install: `winget install -e --id linebender.resvg --source winget --silent --accept-package-agreements --accept-source-agreements --disable-interactivity`.
- A portable install creates `%LOCALAPPDATA%\Microsoft\WinGet\Links\resvg.exe` (inferred from the alias; this PC's `Links` holds bun, bunx and jq; resvg here is the cargo copy at `~\.cargo\bin\resvg.exe`). That folder is on the user PATH in the registry, but a process started before the install does not see it.
- Detect without PATH: `winget list --id linebender.resvg -e` (exit 0 found, exit -1978335212 = 0x8A150014 not found; both seen on this PC), or `Test-Path "$env:LOCALAPPDATA\Microsoft\WinGet\Links\resvg.exe"`. If a cargo copy is also on PATH, the first on PATH wins; both are 0.50.0 here.

### ImageMagick 7
- Use `ImageMagick.ImageMagick` 7.1.2.36 (Inno, Q16-HDRI x64 `-dll` build, `Scope: machine`, `UpgradeBehavior: install`). `ImageMagick.Q16-HDRI` is not a winget id here: the search showed `ImageMagick.ImageMagick` (Q16-HDRI), `.Q16` and `.Q8`. Never mix ids; a second id installs a second copy.
- Install: `winget install -e --id ImageMagick.ImageMagick --scope machine --silent ...` (UAC).
- Upgrade: `winget upgrade -e --id ImageMagick.ImageMagick --silent ...`. On this PC, with 7.1.2.36 present, it printed "No available upgrade found", exit -1978335189 (0x8A15002B, no upgrade; treat as success).
- Detect without PATH: HKLM `Software\Microsoft\Windows\CurrentVersion\Uninstall\*` entry with `DisplayName` like `ImageMagick*` (this PC: `DisplayVersion 7.1.2.36`, `InstallLocation C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\`); the folder name carries the version, so glob `$env:ProgramFiles\ImageMagick-*\magick.exe`.

### Inkscape
- `Inkscape.Inkscape` 1.4.4: two installers in the manifest (x64 wix MSI with `INSTALL_ROOT`, and a nullsoft exe), `Scope: machine`, `UpgradeBehavior: uninstallPrevious`. winget picked the MSI on `--scope machine`.
- Install: `winget install -e --id Inkscape.Inkscape --scope machine --silent ...` (UAC).
- Detect: `Test-Path "$env:ProgramFiles\Inkscape\bin\inkscape.com"` (true here; `& that --version` printed `Inkscape 1.4.4 (dcaf3e7, 2026-05-05)`), or the Uninstall key `DisplayName = Inkscape` (`InstallLocation C:\Program Files\Inkscape\`). Not on PATH, as the brief says. Call `inkscape.com` (the console wrapper PowerShell waits for), never `inkscape.exe`.
- Upgrade: `winget upgrade -e --id Inkscape.Inkscape --silent ...` (uninstalls the previous, so it needs UAC again).

### svgo
- `npm install -g svgo` (this PC: svgo 4.1.0 at `%APPDATA%\npm\svgo.ps1`; the global list also holds other packages). Detect without PATH: `npm ls -g svgo --depth=0 --json` (parse `dependencies.svgo.version`; exit 1 with an empty tree when absent), or `Test-Path "$(npm prefix -g)\svgo.cmd"`. Upgrade: `npm install -g svgo@latest`. `npm prefix -g` is `%APPDATA%\npm`, normally on the user PATH after node's install; a process started before node's install lacks it.

### pastel
- `sharkdp.pastel` 0.12.0 (portable zip, x64, released 2026-02-14). The manifest depends on `Microsoft.VCRedist.2015+.x64`, which winget installs itself as a dependency (this one needs elevation if the redist is missing; it was already present here, inferred: the pastel install on this PC did not need extra steps).
- Install: `winget install -e --id sharkdp.pastel --silent ...`.
- Pitfall found on this PC: this package has no `Commands` alias, so winget put no link in `Links`. The exe sits in a nested folder, `%LOCALAPPDATA%\Microsoft\WinGet\Packages\sharkdp.pastel_Microsoft.Winget.Source_8wekyb3d8bbwe\pastel-v0.12.0-x86_64-pc-windows-msvc\pastel.exe`, and winget appended that folder to the user PATH in the registry (HKCU `Environment` Path). A session started earlier cannot find `pastel` (`Get-Command pastel` returned nothing in this process, though `winget list` shows the package). Detect with `winget list --id sharkdp.pastel -e` (exit 0) or glob `"$env:LOCALAPPDATA\Microsoft\WinGet\Packages\sharkdp.pastel_*\*\pastel.exe"`. The folder name holds the version, so the path moves on upgrade: resolve it by glob, never hard-code it.
- Alternative route with no winget: the release zip https://github.com/sharkdp/pastel/releases/download/v0.12.0/pastel-v0.12.0-x86_64-pc-windows-msvc.zip.
- `winget search pastel` also lists `Japplis.Pastel` (a different tool): always pass `-e --id`.

### vtracer CLI
- No winget package (`winget search vtracer`: "No package found matching input criteria", 2026-12-04). Non-cargo routes:
  1. **GitHub release zip (recommended).** `visioncortex/vtracer` release 1.0.0 has `vtracer-x86_64-pc-windows-msvc.zip` (993,306 bytes) holding one `vtracer.exe` (2,451,456 bytes) at the zip root. I downloaded it into the scratchpad and ran it: `vtracer 1.0.0`, usage `vtracer.exe [OPTIONS] [INPUT] [OUTPUT]` (positional or `-i`/`-o`). It is a newer major than the cargo 0.6.5 CLI the probe proved (`visioncortex VTracer 0.6.5`); I did not rerun the probe's trace on 1.0.0, so its output (the probe's 0.6.5 SVG has no `viewBox`) and flag names are unchecked.
  2. The same release has a Tauri GUI installer `VTracer_1.0.0_x64-setup.exe`: not wanted.
  3. PyPI `vtracer` 1.0.0 (`vtracer-1.0.0-cp38-abi3-win_amd64.whl`, "Python bindings"): a library, with no CLI entry seen in its summary; not a replacement for the CLI (entry points not inspected).
- Install plan (inferred): download the zip to a new folder, `Expand-Archive`, copy `vtracer.exe` to a tools folder such as `%LOCALAPPDATA%\designer-tools\bin`, and call it by full path; or add that folder to the user PATH. Pin the tag and check the `.zip` against the release (the release page lists only `VTracer_1.0.0_x64.SHA256SUMS` for the app, none for the CLI zip).
- Detect: `Test-Path "$env:LOCALAPPDATA\designer-tools\bin\vtracer.exe"` and `& it --version` printing `vtracer 1.0.0`. Upgrade: fetch the newer tag, replace the exe (`gh api repos/visioncortex/vtracer/releases/latest` shows the current tag).

### Python 3.13
- winget id `Python.Python.3.13`, 3.13.17 (burn exe, python.org, released 2026-10-21). `Python.Python.3.15` also exists (3.15.2). Per-scope switches are `InstallAllUsers=0 PrependPath=1` (user) and `InstallAllUsers=1 PrependPath=1` (machine, `elevatesSelf`).
- Install: `winget install -e --id Python.Python.3.13 --scope user --silent --accept-package-agreements --accept-source-agreements --disable-interactivity`.
- **Coexists with 3.15** (this PC: `py -0p` lists 3.15 (default `*`, in `%LOCALAPPDATA%\Python\pythoncore-3.15-64`), 3.14 and 3.13 (`%LOCALAPPDATA%\Programs\Python\Python313`)). `py -3.13` picks it; bare `py` stays on 3.15.
- Pitfall: `PrependPath=1` puts `Python313` and its `Scripts` on the user PATH in front. On this PC `python` resolves to `...\Python313\python.exe` while `py` defaults to 3.15. A fresh PC that installs 3.13 gets `python` = 3.13 too, which changes `python` for every other tool (claude-setup's hook scripts and tests call `python`). Work out whether that matters; do not assume `python` means the same thing before and after. (winget has no flag to drop `PrependPath`; `--custom "PrependPath=0"` would add to, not replace, the manifest's switches, and was not tested.)
- Detect: `py -3.13 -c "import sys;print(sys.version)"`, exit 0 here (`3.13.15 ... MSC v.1944 64 bit`); an absent minor prints `No runtime installed that matches 3.12` and exits -1610612730 (seen for 3.12). Do not detect with `winget list --id Python.Python.3.13`: on this PC it prints three rows (3.13.15, 3.14.7 and 3.15.0, the last two from the Python install manager, all matched to that id with "available 3.13.17"), so exit 0 does not prove 3.13.
- Upgrade: `winget upgrade -e --id Python.Python.3.13 --silent ...` (`UpgradeBehavior: install`). This PC has 3.13.15 with 3.13.17 available. A minor upgrade changes `Python313`'s contents but keeps the folder; the pip packages stay (same minor).

### rembg under 3.13
- PyPI `rembg` 2.0.88, `requires_python >=3.11,<4`. Its extras (from PyPI JSON): `cpu` (onnxruntime), `gpu` (onnxruntime-gpu), `cli` (click, fastapi, gradio, aiohttp, asyncer, filetype, python-multipart, sniffio, starlette, uvicorn, watchdog), `fp16`, `rocm`, `dev`. Without `cli` the `rembg` command lacks its dependencies; without `cpu` or `gpu` there is no onnxruntime.
- Install: `py -3.13 -m pip install "rembg[cpu,cli]"`. This PC's pip list matches: rembg 2.0.88, onnxruntime 1.32.0, click, fastapi, gradio 6.33.0, uvicorn, watchdog and the rest. `rembg.exe` lands in `...\Python313\Scripts` (on PATH only after a restart of the shell on a fresh PC), so call `py -3.13 -m rembg` or the full path. `rembg --version`: `rembg, version 2.0.88`.
- Detect: `py -3.13 -m pip show rembg` (exit 0 and a `Version:` line). Upgrade: `py -3.13 -m pip install -U "rembg[cpu,cli]"`.
- **Model pre-fetch: not worth it at install.** `birefnet-general.onnx` is 928 MB (this PC: `~\.rembg\models\birefnet-general\birefnet-general.onnx`; 2.0.88 uses a per-model folder). `rembg d <model>...` ("download models") exists, but a 928 MB download inside `install.ps1` makes every install slow and stalls on a bad link, and the tool fetches the model on first use anyway. Offer it as an opt-in step or leave it to the designer's first run. The same probe saw `birefnet-general` run out of memory while Photoshop held 3.8 GB, so first use on a RAM-poor laptop needs a note. The model file's checksum and download URL were not checked.

### Playwright with Chromium in `%LOCALAPPDATA%\designer-tools`
- This PC's folder holds `package.json` (dependency `"playwright": "^1.65.2"`), `package-lock.json` and `node_modules`.
- Install (inferred from that layout and Playwright's docs): `New-Item -ItemType Directory $dir`; in that folder `npm init -y` (or write `package.json`), then `npm install playwright`, then `npx playwright install chromium`. Playwright's browsers page (https://playwright.dev/docs/browsers, fetched 2026-12-04) says the cache is `%USERPROFILE%\AppData\Local\ms-playwright` and `PLAYWRIGHT_BROWSERS_PATH` overrides it. This PC's `ms-playwright` holds `chromium-1255`, `chromium_headless_shell-1255` (for 1.65.2) and older `-1248` folders; the cache is shared by every Playwright on the PC, not inside `designer-tools`. `install chromium` fetches the full Chromium and the headless shell; `--only-shell` skips the full one (documented, not run). `--with-deps` is documented for OS dependencies; do not use it on Windows (not tested).
- Detect without PATH: `node -e "const p=require('playwright');console.log(p.chromium.executablePath(), require('fs').existsSync(p.chromium.executablePath()))"` run in that folder printed `...\ms-playwright\chromium-1255\chrome-win64\chrome.exe true` and `npx playwright --version` printed `Version 1.65.2`. `npx playwright install --list` lists browsers (documented).
- Upgrade: `npm install playwright@latest` in that folder, then `npx playwright install chromium` (a new Playwright version expects a new browser build number; the old folder stays).

## Detection that survives a stale PATH (summary)

The installer's own process keeps its start-time PATH. Winget changes the registry PATH, not the running process. For a tool just installed, test the file, or call `winget list --id <id> -e` (exit 0 found, -1978335212 not found, both seen on this PC), or rebuild the process PATH from the registry:
`$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')`.
Exit codes `winget upgrade` returns when nothing is newer: -1978335189 (0x8A15002B, seen) is success for the installer.

## Not found, not verified

- I did not run any install, so every install command is from manifests and `winget show` output, not an end-to-end run on a fresh PC. The laptop's winget version, elevation and VC redist are unknown.
- `winget install` silent behaviour of the Inkscape MSI and the ImageMagick Inno exe is from their installer types (wix and inno default to silent switches), proven only by their 2026-12-04 install here.
- vtracer 1.0.0 CLI output versus 0.6.5, and the zip's integrity, are unchecked.
- `PrependPath=0` for Python 3.13 and `--only-shell` for Playwright are untested.
- Sources searched: `winget search` / `winget show` / `winget list` (this PC); winget-pkgs manifests for the five ids at the versions above; PyPI JSON for rembg and vtracer; the vtracer GitHub release assets; playwright.dev/docs/browsers. Microsoft Learn was not needed.
