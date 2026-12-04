# 2026-12-04 designer agent: decisions and probes

The user asked for a personal graphic-designer agent (`claude --agent designer`) on 2026-12-04. The brief is a research handoff the user commissioned: `C:\Users\Home Office\OneDrive\Projects\Agents\Designer agent handoff.md` (claims tagged [V], [R], [U]; its section 2 holds the user's fixed decisions). This page records what the lead's session added on 2026-12-04: the user's further decisions and what four probes proved, on Claude Code 2.1.336, at `Doofess/claude-setup@7fa4898`. The probes' scripts and logs were copied to `C:\Users\Home Office\OneDrive\Projects\Agents\designer-probe\` (`photoshop\`, `tools\`, `engine\`).

## The user's decisions (2026-12-04)

- The agent, the `design-critic` subagent and the five companion skills live in claude-setup, and `install.ps1` copies them into `~/.claude`. Reason given in the question: the clean slate deletes `~/.claude/agents/*` once per PC, and only claude-setup reaches the laptop.
- Plugins load only in designer sessions: a `designer` launcher runs `claude --agent designer --settings <designer settings>` that enables them; they stay installed and disabled at user scope.
- The old `app-icon` skill in `~/.claude/skills` (from the retired icon-creator agent, not in claude-setup, turned off in `skillOverrides`) is mined for what works, then retired.
- No Figma (Starter or no plan). Recraft on the free allowance only; the designer still asks before any paid step.
- Apple icons ship as a flat 1024 px image for now, with numbered SVG layers ready for Icon Composer: the user expects a Mac in the coming months.
- Install the core and the optional local tools.
- Photoshop: "always the latest version". After the probe found Photoshop 2027 crashing on start, the user chose to check the installed version themselves before the fallback rule is set (open).

## What the probes proved (2026-12-04, Claude Code 2.1.336)

### `--agent` main-session frontmatter
- Works: `model: fable` (requests went to `claude-fable-5-2`), `initialPrompt` (sent as the first turn), `memory: user` (adds Persistent Agent Memory at `~/.claude/agent-memory/<name>/`), `tools` with an `Agent(<type>)` allowlist, inline `mcpServers`.
- Ignored for the main session: `skills` (no preload; workaround `initialPrompt: "/designer-loop"`, which loads the body) and `effort` (sent medium whatever the field said; workarounds `--effort high` or `"effortLevel": "high"` in the `--settings` file, both proven). `color` had no visible effect.
- A `tools:` line hides the agent's own inline MCP tools unless it names them (`mcp__recraft` or `mcp__recraft__*`); without `ToolSearch` in the list, MCP tools stop loading on demand.
- `--debug "<prompt>"` swallows the prompt as a debug filter; use `--debug-file <path>`.
- Inline `mcpServers` syntax (a YAML list of single-key maps, `- recraft:` with `type: http` and `url`) matches https://code.claude.com/docs/en/sub-agents. Recraft connected with 24 tools, because this PC already held a Recraft OAuth token (refresh token about 15 days from 2026-12-04). From an untrusted project folder, inline servers are skipped; agent files in `~/.claude/agents` are trusted everywhere (read from the binary, not probed).

### Plugins
- `logo-design@logo-design-skill` 1.4.5 (`logo-design:logo-design`, about 356 tokens always-on, 6.1k on invoke), `frontend-design@claude-plugins-official` 1.1.1 (about 80, 2.7k), `mattpocock-skills@claude-plugins-official` 1.3.1 (about 1,651 always-on for 27 skills; `grilling` alone about 60 and 630).
- The probe read every logo-design script at commit `e9eaddc` before installing: no hooks, agents, MCP servers or commands; standard-library Python; `render_png.py` alone starts other programs (cairosvg, rsvg-convert, Inkscape or a headless browser with a throwaway profile).
- The `--settings` route with `enabledPlugins` and `effortLevel: high` works: plugin skills appear only in that session. mattpocock-skills needs a user-scope install record first ("not cached" otherwise).
- State left on 2026-12-04: logo-design and frontend-design installed and disabled at user scope, mattpocock-skills gained a disabled user-scope record (its project installs unchanged), and `~/.claude/settings.json` gained `enabledPlugins` (both false) and an `extraKnownMarketplaces` entry. This departs from claude-setup's no-user-plugins stance, so `install.ps1` should own it.

### Photoshop COM (PowerShell 7)
- Photoshop 2026 (27.11.1, `Photoshop.Application` = `.200`) passed everything: `DoJavaScript` (one- and three-argument forms, returns a string), `DoJavaScriptFile` with arguments, a throwaway PSD, `preview.jsx` (duplicate, JPEG copy), `export-sizes.jsx` (Save for Web PNG-24 with real alpha), no dialogs, source PSD hash unchanged.
- Photoshop 2027 (28.0.0.20, `.210`) crashed on every start, by COM (`0x80080005`, DCOM registration timeout) and by a normal launch; 2026 was running at the time, and starting 2027 with 2026 closed was not tested.
- Pitfalls found: pass arguments as a fresh object array (`@($a | % { [string]$_ })`), not `[string[]]`; capture `arguments` at the script's top; ExtendScript has no `JSON` and chokes on regex literals with quotes or backslashes; `arguments[n]` past the end throws (Error 41); Save for Web replaces spaces in names, so export to a temp name and rename; a call hangs with no timeout while a modal dialog is open (a `Start-Job` guard with a timeout worked); the busy error was never reproduced, so the retry path is untested.
- Later on 2026-12-04 the user removed Photoshop 2026, leaving only 28.0, which they confirmed runs. A rerun then passed every item on 28.0 (`.210`): launch (27 s cold), `DoJavaScript`, `DoJavaScriptFile` arguments, preview, export with alpha, the modal-hang guard, source PSD unchanged. Two changes came with it. The version-independent `Photoshop.Application` key is gone (REGDB_E_CLASSNOTREG), so code must use the versioned ProgID. The 2026 uninstall also unregistered the shared type library `{E891EE9A-D0AE-4cb4-8871-F92C0109F18E}` (the `.tlb` file remains), so early-bound calls (`$ps.Version`) fail with TYPE_E_LIBNOTREGISTERED; late-bound calls through `[System.__ComObject].InvokeMember` work, and `PsCom.ps1` now uses them (`Invoke-PsMember`, `Get-PsProperty`). The fixed scripts replaced the copies in `designer-probe\photoshop\`. This supersedes the 2027 crash claim above for the designer's purposes; the user's "always the latest" rule stands with no fallback needed as of this date.
- The newest ProgID is found by reading `HKLM`/`HKCU` `Software\Classes` (PowerShell 7 has no `HKCR:` drive) for `^Photoshop\.Application\.(\d+)$`; it confirms the exe exists, not that it starts.

### Local tools
- Installed on 2026-12-04: Inkscape 1.4.4 (not on PATH; call `C:\Program Files\Inkscape\bin\inkscape.com`, which PowerShell waits for, unlike `inkscape.exe`), pastel 0.12.0, ImageMagick upgraded in place to 7.1.2-36 (`winget upgrade -e --id ImageMagick.ImageMagick`; the handoff's `ImageMagick.Q16-HDRI` id would add a second copy), rembg 2.0.88 under `py -3.13` (`py` defaults to 3.15), Playwright 1.65.2 in `%LOCALAPPDATA%\designer-tools` with Chromium. Already present: resvg 0.50.0 (cargo), svgo 4.1.0, a cargo `vtracer` 0.6.5 CLI, node 26.8.1.
- Proven: resvg `-w -h -z --background`; a six-layer `.ico` from PNGs with `magick` (layers stored as BMP, about 300 KB); Inkscape actions `object-to-path`, `object-stroke-to-path`, `path-union`, `export-text-to-path`; Playwright 2x transparent screenshots; svgo keeps `viewBox` and renames ids with their references (render diff 0); the vtracer CLI is enough (its SVG has no `viewBox`); a Hebrew wordmark outlines with correct order and shaping, niqqud included; rembg `-m birefnet-general` caches its 928 MB model in `~\.rembg` and once failed out of memory while Photoshop held 3.8 GB; ImageMagick's `%A` prints `Blend` for alpha; pastel has no contrast command.

## Next

The lead's plan of 2026-12-04: a spec in claude-setup from the handoff and this page (`/mattpocock-skills:to-spec`, typed by the user in a claude-setup session), tickets for `skill-writer` (agent, critic, skills) and `installer-dev` (copy step, launcher, plugin state, `app-icon` retirement), then a live check and the Recraft sign-in. Open on 2026-12-04: where the taste notes live (per PC or synced through `OneDrive\Claude`), and the first real job.
