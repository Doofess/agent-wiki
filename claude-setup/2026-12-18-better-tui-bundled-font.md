# better-tui with a bundled font (question, 2026-12-18)

On 2026-12-18 the owner asked whether better-tui can bundle its font, so that installing the plugin applies it for users who never run install.ps1. Facts are in `shared/claude-code-engine-facts.md`, "A plugin and the terminal font". In short: the plugin can carry the font, nothing runs at install, and applying it takes a session-start hook or a command the user runs. Windows Terminal is reached only by editing the user's settings.json or by adding a profile of its own. As of `Doofess/claude-setup@b152f1d`, install.ps1 installs JetBrains Mono Nerd Font through winget and sets it as Terminal's default, and better-tui falls back to words when no Nerd Font is found.

The lead's recommendation went to the owner: an opt-in `/better-tui:font` command, not a silent change at session start. The decisions are below.

## Decisions (2026-12-18, the owner: "this way is better UX", then "yes to the rest")
The owner chose automatic over the lead's opt-in recommendation: better-tui installs the font itself at the first session start.
- Q1: at the first session start, install JetBrains Mono Nerd Font for the current user and set it as Windows Terminal's default font, backing up settings.json first as install.ps1 does.
- Q2: do nothing where the terminal already uses a Nerd Font (the owner's PCs after install.ps1), and do it only once per PC (a marker file); a font the user later switches back stays.
- Q3: one line in that first session: what it installed, that Terminal may need a restart, and how to undo it.
- Q4: `/better-tui:font off` restores the backup and removes the font; `BETTER_TUI_NO_FONT=1` opts out; install.ps1's `-KeepFont` and `-SkipFont` set it.
- Q5: Windows Terminal only; VS Code, Marshell, macOS and Linux get the one-line hint.
- Q6: the builder first proves live that the mod can run PowerShell and write outside the config folder, and whether Terminal picks up the font without a restart.
- Q7: it goes through a spec (better-tui plus installer tickets): the owner types `/mattpocock-skills:grill-with-docs` next.
Beside it, the same day: black agent names on the agent-row chips (revising Q158), filed as #395 for better-tui 1.1.5 after #393.

## Beside it: the light-terminal greys (2026-12-18)
- #393's builder measured the cause of the owner's faint greys: the session was in the built-in `dark` theme (`~/.claude/settings.json` theme "dark") on a light terminal, where `inactive` #a8a8a8 reads at 2.18:1. better-tui-light already draws it at 8.13:1, and no faint attribute was involved. #393 was closed, and its change was dropped (its shimmer gap would fall below #385's 0.07).
- The owner: "make it as seamless as possible for the best UX we can achieve". So #396: each session takes `custom:better-tui-<kind>` from its own terminal background when the user's theme is `dark`, `light`, `auto` or a better-tui one, never writing the settings file. This revises "better-tui never changes the setting". mod-dev is building it on `light-greys` beside #395, both for 1.1.5. The probe of the settings route comes first.
- On the same day the owner asked about the official marketplace. From Anthropic's pre-submission checklist: better-tui lacks a plugin-level LICENSE or a `license` field (blocks), and a silent font install would meet the security scan's "undisclosed behaviour" rule. Put to the owner.
- 2026-12-18: the owner found the light orange "a tiny touch too vivid", then asked to match Anthropic's orange. Anthropic's brand-guidelines skill (anthropics/skills) names #d97757; Claude Code's dark `claude` is #d77757. On #f6f5f3, #d97757 reads at about 2.9:1. The owner chose (recommended on all): on light, #d97757's hue and chroma darkened to 4.5:1 for words, the shimmer step kept at 0.07 or more, dark unchanged, in 1.1.5 after #395. This revises #385's vivid rule. Filed as #397.
