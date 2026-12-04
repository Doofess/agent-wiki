# agy image generation on Google AI Plus (2026-12-04)

The user asked on 2026-12-04 whether the designer (Doofess/claude-setup#182) could also make raster images through the Antigravity CLI (`agy`) on their Google AI Plus plan. Their decisions about it are in [the designer run page](../claude-setup/2026-12-04-designer-implement-spec.md), under "agy text-to-image".

## What research found (2026-12-04, agy 1.5.20 to 1.5.24)
Sources: a read-only research agent's report on 2026-12-04 in the claude-setup lead session, citing `agy changelog` (1.2.16), https://antigravity.google/docs/permissions.md, https://antigravity.google/docs/cli/headless.md, https://antigravity.google/docs/install.md, and google-antigravity/antigravity-cli issues #1202, #1813, #680 and #1248.
- `agy` has no image subcommand. In `-p` mode its agent hands image requests to a built-in `image-generator` subagent, which calls `generate_image` (arguments `Prompt`, `ImageName`, `AspectRatio`, `ImagePaths`). The call takes no output path, size or format. The image lands in the conversation's artifacts under `~/.gemini/antigravity-cli/brain/<conversation-id>/`. That is documented, not proven here.
- The model is server-chosen. This account's model was `gemini-3.1-flash-image` (Nano Banana 2), as a 2026-11-12 transcript on this PC shows. Users report about 1K JPEG with no alpha, which is not verified here.
- Images have their own quota, separate from agent turns. On 2026-11-12 a run on this PC got `429 QUOTA_EXHAUSTED` for images with a weekly reset, while its text turns worked. `agy usage --json` (1.5.22+) shows no image quota.
- `agy --version` started agy's background auto-updater: agy went from 1.5.20 to 1.5.24 on 2026-12-04 during read-only research. The env var `AGY_CLI_DISABLE_AUTO_UPDATE` exists in the binary. Whether `=1` stops the updater is unproven: agy stayed at 1.5.24 on the probe run below, but no newer version may have existed.
- Install on Windows: winget `Google.AntigravityCLI`, or the official `install.ps1` into `%LOCALAPPDATA%\agy\bin`. Sign-in is browser OAuth once, kept in Windows Credential Manager.

## Probe (2026-12-04, agy 1.5.24, proven)
- `--settings` rejects `dangerouslySkipPermissions` ("unknown setting"), so it can't be turned off for one session. The user's global `~/.gemini/antigravity-cli/settings.json` has it set to true. A per-run settings file of `{"allowNonWorkspaceAccess":false,"permissions":{"deny":["command(*)","read_url(*)","execute_url(*)","mcp(*)"]}}` was accepted.
- One headless run (`agy -p ... --model gemini-4-hydrogen-low --mode accept-edits --output-format json --settings <file>`, conversation `5aef7474-d485-4633-8e53-4b3a0ab3d3fc`) dispatched `image-generator`, which failed with `transport error (Internal, HTTP 500)`. The run still reported `status: SUCCESS` and exit 0, so a caller must read `response` to detect the failure. This matches issue #1202: every `generate_image` call fails with 500 on Plus.
- So on 2026-12-04, agy could not make images on the user's Plus plan.
