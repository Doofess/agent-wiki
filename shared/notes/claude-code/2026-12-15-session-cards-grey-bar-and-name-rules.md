# session-cards: the grey prompt bar without a custom theme, and plugin/marketplace name rules

Engine: Claude Code 2.1.347 (`claude --version`), 2026-12-15. d.ts read: the 2.1.346 copy under
`$LOCALAPPDATA/Temp/claude/bundled-skills/2.1.346/*/plugin-authoring/` (the newest the engine had unpacked; no 2.1.347 copy).
Docs (code.claude.com) read the same day; where docs and probes differ it is said.

## Answer 1: can the mod drop `themes/clear*.json`?

Short: YES for the prompt rows (the mod's own `UserMessage` hook already removes the grey there, with any theme).
NO for the typed slash-command echo row, which still draws the grey chip, and no API recolours it.
So the themes still have exactly one job: that echo chip (and any other engine-drawn user row, see "unproved").

### F1 (observed). A `ui.render` hook on `UserMessage` replaces the whole row, grey container included.
Probe: demo window, `theme: "dark"` forced in the demo's settings, `-Prompt "say hi"`, three runs (screenshots kept only
in the scratchpad, removed after):
- control, no mod: the prompt row `> say hi` has a full-width grey bar (userMessageBackground of dark).
- probe mod alone (a `UserMessage` hook returning a Box with `backgroundColor="#00aa00"`, a Box
  `backgroundColor="transparent"`, plain Text): NO grey anywhere around or behind any of the three; only the green
  Box is painted.
- the real session-cards mod (`-Worktree C:\dev\claude-setup`), dark theme: the prompt card draws on the plain
  terminal background; no grey bar behind or around it.
So the colour key does not reach a row a hook draws: the hook's tree is the row; the engine's background belongs to
the engine's own row and goes with it. This held for `origin.kind === 'composer'` rows, which is all the mod draws
(`hooks/register.tsx` ~1605: `if (e.surface !== 'terminal' || e.props.origin.kind !== 'composer') return next(e)`).
Not needed to work around: a mod-drawn row escapes the background.

### F2 (observed). The typed slash command's echo still shows the grey, mod loaded, dark theme.
`-Then "/context"` with `theme: "dark"`: control run and the session-cards run both show a grey chip behind
`> /context` (text-width, not full width), above the output card. The mod's `CommandOutput` card is drawn below it; the
echo is untouched. Matches the live-check skill's "typed slash commands: the engine draws its own grey echo row
whatever the hook returns". The d.ts has no render site for the echo: `CommandRow` (d.ts 16155-16179) is the slash
menu's list entry, not the transcript echo (read).

### F3 (observed). A mod cannot set a theme colour in the terminal.
- `$.theme.set(...)` exists (d.ts 3568-3611) but is for the desktop and mobile apps. Probe in a terminal session:
  `{"isDrawn":false,"requestId":"theme","reason":"no attached desktop or mobile client draws themes yet; the theme
  stands and draws when one attaches"}`. `look.md`: "The terminal and editors draw no look ... On the terminal, color
  goes in what a `ui.render` hook draws."
- Its `colors` use design-system token names (`surface-0`, ...), not Claude Code's theme keys (`userMessageBackground`
  is not among `ThemeKey`, d.ts 20175, and no `userMessage` colour key appears anywhere in the d.ts). Its `style.UserMessage`
  is desktop-only ("how the desktop app draws").
- `$.config.set({ key: 'theme', value })` exists (d.ts 4433-4455). Probe `$.config.list()`: the `theme` row is
  `{"kind":"choice","value":"dark","options": 7 entries, "isLocked":false}`. So a mod could only SWITCH to a named theme (which
  still needs a theme file with the override) and doing so writes the user's own theme setting; not run on the live
  config here (it would change the user's settings). No per-key override call exists: searched the d.ts for
  `userMessage`, `override`, `theme` and `config.set`; only `$.theme`/`$.config` above turned up.
- The binary does not carry the theme code as searchable text: `rg -a -b userMessageBackground` finds only the
  fullscreen mod-renderer's `const HOVER_BACKGROUND = 'userMessageBackground'` (byte 108974203) and a property-name list
  (105136216, "userMessageBackgroundHover"). The docs say what it paints.

### F4 (read, docs). Which surfaces `userMessageBackground` paints.
terminal-config doc: "`userMessageBackground`: Background behind your messages in the transcript";
`userMessageBackgroundHover`: while hovered or expanded (fullscreen only); `bashMessageBackgroundColor` (`!` shell
entries) and `memoryBackgroundColor` (`#` memory entries) are separate keys. Painted "in both the default and
fullscreen renderers". The prompt INPUT box is NOT this colour: observed with dark theme and mod, the input is two
rules (`promptBorder`) and no fill.

### Surfaces with the grey, dark theme + mod loaded
- observed: the typed slash command echo chip (F2).
- not seen: prompt rows (card), the input box, the command-output card, the hint/status lines.
- UNPROVED (static read only, not probed): (a) non-composer `UserMessage` rows the mod passes through with `next(e)`
  (background task notifications, messages from another agent/teammate; needs a background shell to draw one);
  (b) `!` bash and `#` memory rows (own keys, unaffected by `userMessageBackground`); (c) fullscreen mode (`/tui
  fullscreen`) hover colour. Capture was in the default (non-fullscreen) renderer, 2.1.347.

### Options for the owner (none needs more than a hook)
1. Keep the two themes only to kill the echo chip. Cheapest, as now.
2. Drop the themes and accept the grey echo chip on typed slash commands (everything else already clean).
3. Not available: a hook/API to restyle the echo; a run-time colour override; `$.theme` in the terminal.
(Side note read from the repo: `themes/clear.json` also sets `background: "#F2F2F2"`, a key not in the docs' token list;
not examined.)

## Answer 2: name rules

### F5 (observed, `claude plugin validate --strict`, 2.1.347). Underscore in a plugin name: accepted, but a warning, so `--strict` fails.
Scratch plugin `name: "better_tui"`:
```
⚠ Found 1 warning:
  ❯ name: Plugin name "better_tui" is not kebab-case. Claude Code accepts it, but the Claude.ai marketplace sync requires kebab-case (lowercase letters, digits, and hyphens only, e.g., "my-plugin").
Provides:
  ❯ themes: better_tui:clear
✘ Validation failed (--strict treats warnings as errors)   (exit 1)
```
(The plugin-directory README/LICENSE problems print too but, per the tool, do not change the result without
`--profile directory`.) Docs (manifest reference, `name`): "must be non-empty, with no spaces, `@`, `:`, path
separators ... use kebab-case". Reserved (error): starts with `claude-`, `anthropic-`, `anthropics-`, `cc-plugin-`;
or is `claude`, `anthropic`, `anthropics`, `claude-code`, `claude-mods`; `official` beside claude/anthropic.
`rotemgrinhut` and `better-tui` hit none of these.

### F6 (observed). Marketplace name with an underscore: accepted by validate.
`marketplace.json` `name: "better_tui_market"` with a plugin entry `name: "better_tui"` (relative source): the only
warning was the entry's `plugin.json → name ... not kebab-case`; no warning on the marketplace's own name or on the
entry's `name`. Docs: marketplace `name` = letters, digits, `.`, `_`, `-`, starting alphanumeric, no `..`; Claude Desktop
warns only for other characters or >128 chars. So the underscore is legal in a marketplace/entry name and only
`plugin.json`'s `name` draws the kebab-case warning. (Docs say a validator error for a space: "Use kebab-case".)

### F7 (observed). `rotemgrinhut` as a marketplace name: passes.
`marketplace.json` `name: "rotemgrinhut"`: `✔ Validation passed`, exit 0 with `--strict`. Docs list no rule about
personal names; reserved marketplace names are the official/community/directory list (`claude-plugins-official`,
`anthropic-*`, `agent-skills`, `healthcare`, `inline`, `builtin`, `skills-dir`, `synced`, `claude-plugin-test`, `claudeai-*`
prefix ...), names that impersonate an official one, any non-ASCII name, and `<owner>-<repo>` of a github-added marketplace
under another name (v2.1.290+). A person's name fits none. (Not tried: `marketplace add` of it.)

### F8 (observed). Theme id with an underscore plugin name resolves.
Probe: plugin dir with `plugin.json` `name: "better_tui"` and `themes/clear.json` (dark base,
`userMessageBackground: "#aa0000"`), loaded through `CLAUDE_CODE_PLUGIN_DIRS`, settings `theme: "custom:better_tui:clear"`:
the prompt row drew a red full-width bar. So the id reads `custom:<plugin name>:<slug>` and an underscore in the plugin
name works (the repo's `custom:session-cards:clear` has the same shape). Not tried: a marketplace-installed plugin
(whether the marketplace name enters the id; the installer maps to `custom:session-cards:*`, a `--plugin-dir`/env load),
or a slug with an underscore.

### Recommendation implied
`better-tui` (kebab) for the PLUGIN name keeps `--strict` green and matches the docs and the Claude.ai sync; the
marketplace name may be `better_tui` or `rotemgrinhut` with no validator complaint; a theme id then reads
`custom:better-tui:clear`. An underscore plugin name works at run time but fails `--strict`, which this repo's test recipe uses.

## Not found / stays unknown
- Any `ui.render` site or `$.ui` call for the typed-command echo row; any run-time per-colour override (searched the d.ts, look.md, reference.md, binary).
- Whether non-composer user rows the mod passes through show the grey (needs a background task row; not probed).
- Fullscreen renderer behaviour (not probed).
- Marketplace-installed theme id shape.

## Probe notes
Demos via a scratch copy of `capture.ps1` (adds `theme` and `CLAUDE_CODE_PLUGIN_DIRS` to the demo's settings), all in
`dontAsk`, no credentials touched, user config not written. The user's settings.json sets `CLAUDE_CODE_PLUGIN_DIRS` to the
session-cards checkout, so a demo without `-Worktree` still loads the mod unless that env is overridden (it hid my
probe hook in the first run). Scratch files removed after.
