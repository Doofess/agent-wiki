# $.ui.ask, $.command.register, $.fs / $.process.run for a font-consent flow (2.1.357, 2026-12-23)

All on Claude Code 2.1.357, Windows 11, 2026-12-23. **observed** = a probe ran; **read** = claude-code.d.ts 2.1.357 text only.

Probe: scratch mod `askprobe` (`scratchpad\ask-probe\mod`, session scratchpad, not durable) loaded by `--plugin-dir` (-p) or `capture.ps1 -PluginDir` (window). It registered `/probe-font`, called `$.ui.ask('PROBE install the font?', { options: ['Yes','No'], header: 'Font' })` and logged to a file. Keys went into the demo's own console with a scratch copy of `type-prompt.ps1` (no auto Enter). No font installed, no registry or Terminal setting written.

## Short answer
`$.ui.ask` works from `session.start` in an interactive session, with no turn. It does not work in `-p` or in `dontAsk` mode. A mod's own slash command can call it with no model turn. `$.fs` and `$.process.run` write outside the config folder with no prompt. Main risk: the dialog opens with **the first option highlighted**, so a stray Enter answers it.

## 1. $.ui.ask
### Timing and drawing
- **observed** From `session.start`, fire-and-forget (`void ask()`) and awaited: the dialog drew at startup, nothing typed, no turn. `session.start` had `surface=terminal interactive=true`. So session start is the earliest moment needed (nothing earlier tried).
- **observed** From `$.clock.after(45000)` registered in `session.start`: drew while idle.
- **observed** With an empty prompt: title `Ask · Font`, `> 1. Yes / 2. No / 3. Type something else`, footer `↑/↓ to navigate · enter to select · esc to cancel`. The dialog takes the place of the prompt box and status bar. No plugin name shown in it.
- **read** Raised as a `tool.call` of `AskUserQuestion` (drawn by `ui.render` on `AskUserQuestion`). `HookBudget`: waiting on `$.ui.ask` does not count against the hook's time. Signature: `ask(question, options?: string[] | { options (2-4), header (<=12 chars), multiSelect })`.
- **read** `session.start` does not fire for `/clear`, `/resume`, `/branch` or a hot reload.

### Typing
- **observed** Draft already in the prompt when the dialog opens: draft kept, keys keep going to the draft (`1 more` appended; the `1` did not answer), footer says `Send or clear your message to answer · ctrl+s to stash · esc to decline`. Escape declines and the draft is intact.
- **observed** Dialog open on an EMPTY prompt: keys go to the dialog. `down` then Enter gave `"No"`. `3`, then text, Enter gave the text. Text typed with no `3` first, then Enter, came back as the free-text answer (`"hello draft"`), and nothing was submitted as a prompt.
- **observed** One startup ask resolved `"Yes"` 2.5 s after it drew although the probe sent no key. The same window received keys the probe did not send (see "Side effects"), so a stray Enter from the person at the PC is the likely cause; not proven.
- Inferred (not tested): a `1` typed on an empty prompt selects option 1 at once. Design: put the safe option first (`Not now`), and act only on an exact match of the yes label.
- Not probed: ask raised while the person is mid-keystroke, or during a running turn.

### Answer and dismissal values
- **observed** Option chosen: the label (`"Yes"`, `"No"`). Free text: the text typed (`"maybe later"`).
- **observed** Escape: promise rejects, `askprobe: $.ui.ask: no answer (The user doesn't want to proceed with this tool use. ...)`.
- A dismissed ask is not remembered by the engine as far as the text says; the plugin must store "asked" itself (`$.store`) if it must not ask again (inferred).

### Conversation and model
- **observed** After answered asks `$.session.messages()` was `[]`, and no transcript under `~/.claude/projects/C--dev-better-tui/` holds the question text or an AskUserQuestion entry for it. So the ask itself is not stored and cannot reach the model.
- **observed** A command's returned `{ text }` IS stored: `system/local_command` rows `<command-name>/probe-font</command-name>` and `<local-command-stdout>askprobe: probe-font answered: No</local-command-stdout>`.
- **read** `CommandRunResult.isTextDisplayOnly: true` keeps that text out of requests (d.ts ~2580). Or return no `text`.

### -p, modes, hooks
| Case | Result |
|---|---|
| `-p`, default / dontAsk / bypass | **observed** rejects at once: `$.tool.call: no tool named "AskUserQuestion" in this session` (session.start and command). A second mod answering `tool.call` AskUserQuestion was not reached either. |
| interactive, manual (default) | **observed** dialog draws |
| interactive, bypassPermissions | **observed** dialog draws, waits for the answer |
| interactive, dontAsk | **observed** rejects, no dialog: `$.ui.ask: no answer (Permission to use AskUserQuestion has been denied because Claude Code is running in don't ask mode. ...)` |
| auto, plan, acceptEdits | not probed |
| a `tool.call` hook returns `{ result: { questions, answers: { [question]: 'No' } } }` | **observed** (the probe's own hook): resolves `"No"`, no dialog |
| a `tool.call` hook returns `{ deny: 'x' }` | **observed**: rejects `$.ui.ask: no answer (x)` |

- Another plugin's hook uses the same `tool.call` event, so it can answer for the user (**read**, only own-plugin hook probed). A permission deny rule on `AskUserQuestion` would presumably reject too (inferred from the dontAsk case). Settings PreToolUse / PermissionRequest hooks: not probed.

## 2. $.command.register
- **observed** `await $.command.register({ name: 'probe-font', description })` in `session.start`: listed in the typeahead with its description; Enter runs the `command.run` hook (`origin={"kind":"composer"}`), no `prompt.submit`, no `turn.start`, and `$.ui.ask` from inside it draws the dialog. In `-p` it runs too (`origin={"kind":"sdk"}`), and the ask rejects there.
- **observed** The name is shown exactly as registered (`/probe-font`), no plugin prefix added.
- **read** `name` takes letters, digits, `_`, `-` only (up to 64), so `better-tui:font` is NOT a legal registered name (**not probed**). Use e.g. `/better-tui-font`; a `/better-tui:font` spelling comes from a plugin's `commands/` or `skills/` file, which runs through the model (**read**, 2026-12-18 note).
- **read** `isTerminalOnly: true` hides it under `-p`, SDK, Desktop, VS Code, Remote Control. `immediate: true` lets it run mid-turn.

## 3. $.process.run, $.fs.write, $.fs.copy
- **observed** `-p` in dontAsk (only `Read` allowed), default and bypass: `$.fs.write` text and `{ base64 }` bytes (parent folders created), `$.fs.copy` from `$.plugin.root` to an absolute path with `/` or `\`, overwriting, and `$.process.run(['powershell.exe', ...])` writing a file, all succeeded, `permission_denials: []`. Targets were in the session scratchpad, outside the config folder and the working directory.
- **read** An `fs.*` or `process.*` hook of another plugin, or the OS, can refuse. A network location is rejected. In a background session in an untrusted folder "Windows writes none". `$.fs.copy` takes any size and keeps mtime.
- Not probed: writing under the Windows Fonts folder or Terminal's folders (out of bounds for this probe).

## Side effects of this probe
- The demo window took keyboard focus: a `-Keep` bypass demo had `bot` in its prompt that the probe never typed. The probe's `/probe-font` + Enter then submitted `bot/probe-font` as a real turn (session `cf6d3d06-a149-417c-91ae-e8a63d17c9cc`). It ran, in the main checkout: `g[i]t fetch origin` plus branch/worktree/log reads, `g[h] pr list` and `g[h] search issues` (reads), one Grep; then the demo was stopped. `git status` clean afterwards. Later windows carried a probe hook dropping every prompt and denying every other tool.
- Lesson for live checks: never type into a bypass demo; a new `wt -w new` window can take focus from someone typing.
- One demo window (token `livecheck-46ed4e52b2384dcc8a06790c527c59e0`) lost its `LIVECHK` title (probably another capture's Terminal settings write); `stop-demo.ps1` stopped its claude.exe but did not close the window.
- `enabledPlugins` and `known_marketplaces.json` names unchanged.
