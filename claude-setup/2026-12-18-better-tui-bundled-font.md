# better-tui with a bundled font (question, 2026-12-18)

On 2026-12-18 the owner asked whether better-tui can bundle its font, so that installing the plugin applies it for users who never run install.ps1. Facts are in `shared/claude-code-engine-facts.md`, "A plugin and the terminal font". In short: the plugin can carry the font, nothing runs at install, and applying it takes a session-start hook or a command the user runs. Windows Terminal is reached only by editing the user's settings.json or by adding a profile of its own. As of `Doofess/claude-setup@b152f1d`, install.ps1 installs JetBrains Mono Nerd Font through winget and sets it as Terminal's default, and better-tui falls back to words when no Nerd Font is found.

The lead's recommendation went to the owner: an opt-in `/better-tui:font` command, not a silent change at session start. The decisions are pending.
