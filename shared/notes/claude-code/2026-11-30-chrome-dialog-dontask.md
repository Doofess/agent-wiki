# "Claude in Chrome extension detected" dialog in dontAsk (2.1.332, 2026-11-30)

All **read** from the binary (`C:\Users\Home Office\.local\bin\claude.exe`) unless marked observed.

## 1. What shows it, and in which modes
Interactive startup only (it is a step in the setup-screen chain, `fsd(...)` in the minified source; print mode never runs that chain, and the offer needs `Ml()` = interactive).
- Skip-list for the whole chain `NFi`: `isSSHPending || isRemoteMode || hasTeleport || isSafeMode || permissionMode==="bypassPermissions" || (permissionMode==="plan" && isBypassPermissionsModeAvailable) || teammateAgentId!==void 0`. So the offer is made in default, acceptEdits, dontAsk, auto, and plan (unless bypass is available); bypass never. The dialog text only varies by mode (`isDontAskMode:p==="dontAsk"` -> "This session is in Don't Ask mode, so browser actions that need approval are skipped rather than prompted"; auto -> "Auto mode..."; else "Browser actions still go through Claude's regular permission prompts").
- Offer condition `uu=!Lo&&!xo&&!Ki&&MFi(y)`, with
  `dvs()=FWe()!==false && CLAUDE_CODE_ENABLE_CFC!==false && ye().claudeInChromeDefaultEnabled===void 0 && !(CLAUDE_CODE_REMOTE||CLAUDE_CODE_IS_COWORK) && interactive && It() && OAuth scope (user:profile|user:office|user:ccr_inference)`,
  and `MFi = allow_claude_browser_extension policy ok && dvs() && (model check || cachedChromeExtensionInstalled===true || pairedDeviceId) && GrowthBook tengu_chrome_auto_enable`.
- Dialog step also re-checks: extension really present (1500 ms scan), not policy-denied, and `claudeInChromeDefaultEnabled` still undefined ("decision already recorded (another instance answered)").
- Answering writes `claudeInChromeDefaultEnabled` (true for "Yes, use my browser", false for "No, keep browser tools off"; Esc = No) to the global `~/.claude.json`, so it is a one-time dialog per config.

## 2. Levers
| Lever | Suppresses the dialog? | Scope |
|---|---|---|
| `--no-chrome` CLI flag (`.option("--no-chrome","Turn off Claude in Chrome")`) | yes: `FWe()` (chromeFlagOverride) false -> `dvs()` false | this session only; held in memory (`replaceChromeFlagOverride`), nothing persisted. Also no browser tools in that session. |
| env `CLAUDE_CODE_ENABLE_CFC=0`/false (`s.CLAUDE_CODE_ENABLE_CFC!==false`) | yes | the process env of that session only. Not verified how a `--settings` `env` block parses it; see Not found. |
| `claudeInChromeDefaultEnabled` in `~/.claude.json` (true or false) | yes, any non-undefined value | GLOBAL: true turns Chrome on by default for every session, false turns it off by default. Written by the dialog, by `/chrome` "toggle-default". Not a settings.json key (it is a global-config key; `--settings` JSON does not carry it). |
| `--chrome` flag (`.option("--chrome","Turn on Claude in Chrome")`) | likely yes (`Lo=SEr(true)` true -> `uu` false, onboarding dialog `ClaudeInChromeOnboarding` instead if `hasCompletedClaudeInChromeOnboarding` is unset) | session only, but turns the browser on |
| `CLAUDE_CODE_REMOTE` / `CLAUDE_CODE_IS_COWORK` | yes (`QSo()`) | session; changes much else, not a fit |
| org policy `allow_claude_browser_extension` false | yes | managed settings, not ours |
| `CLAUDE_CODE_DISABLE_CFC_PROMPT` | NO: only drops the system-prompt guidance ("browser tools are unaffected") | - |
| project `settings.json` `env.CLAUDE_CODE_ENABLE_CFC` | cannot turn it on ("a project can't turn on Claude in Chrome", warning `project-chrome-env`); an off value was not tested | - |

Best fit for a demo window: `--no-chrome` (or `CLAUDE_CODE_ENABLE_CFC=0` in the env capture.ps1 builds). Neither touches the user's own sessions.

## Current state on this PC (observed 18:13 JST)
`~/.claude.json` already holds `"claudeInChromeDefaultEnabled": true`, `"hasCompletedClaudeInChromeOnboarding": true`, `"cachedChromeExtensionInstalled": true` (file mtime 18:12). So the dialog is already answered "Yes" on this PC: someone (the demo window?) pressed Yes, which turned Claude in Chrome ON by default for the user's own sessions. With the value set, `dvs()` is false and a fresh dontAsk demo should no longer show the dialog (not re-run: no interactive windows by this agent). The user should decide whether true is wanted; a demo window answering it also changes the user's global config. I changed nothing.

## 3. Non-bypass mode that runs the Agent tool
**Observed**: print mode, `claude -p --model haiku --effort low --permission-mode dontAsk --allowedTools "Agent"` with CLAUDE_CODE_* stripped, from the scratchpad: the Agent (general-purpose) ran in the background and returned PONG, no permission stop. Print mode shows no Chrome dialog (setup chain is interactive only). For an interactive demo the same `--allowedTools Agent` (or an `allow` rule `Agent`) with dontAsk covers the permission side; the dialog remains the only blocker, removed by `--no-chrome` or the recorded answer. Not run interactively.

## Not found / unknown
- Whether `--settings` JSON `env: {"CLAUDE_CODE_ENABLE_CFC":"0"}` is honoured for the dialog gate (the env proxy `s` parse and settings-env ordering were not read); the process env is the safer route.
- `--no-chrome` + interactive dontAsk not run live (interactive windows belong to live-checker).
