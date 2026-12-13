# Plugin PreToolUse hook on Windows: shell, placeholder, matchers, blocking

Engine 2.1.346 (`C:\Users\Home Office\.local\bin\claude.exe`), 2026-12-13. Git Bash installed here (bash 5.3.15), `CLAUDE_CODE_GIT_BASH_PATH` unset. Probe plugin: throwaway, in the scratchpad `hooks-probe\plug` (path with a space), loaded by `claude -p --model haiku --effort low --permission-mode dontAsk --plugin-dir <plug> --allowedTools Bash,PowerShell,Monitor --disallowedTools Agent`. Four hook entries on matcher `Bash|PowerShell|Monitor`, each running `probe.py`, which logs argv, stdin and env to a marker file:
- A: default shell, `python -I -S "${CLAUDE_PLUGIN_ROOT}/probe.py" A '${CLAUDE_PLUGIN_ROOT}' "bash=$BASH_VERSION" "ps=$PSVersionTable"; exit 0`
- B: same text with `"shell": "powershell"`
- C: exec form, `"command": "python", "args": ["-I","-S","${CLAUDE_PLUGIN_ROOT}/probe.py","C","x y"]`
- D: default shell, no `; exit 0`, exits 2 on the text `probe-exit2`

## 1. Which shell (observed + read)
- Default entry (no `shell` field) ran in **Git Bash**. Entry A's marker: `bash=5.3.15(1)-release`, `ps=` empty.
- `"shell": "powershell"` ran in **pwsh**. Entry B's marker: `bash=` empty, `ps=System.Management.Automation.PSVersionHashTable`.
- Read, the binary's hook-schema text: "Shell interpreter. 'bash' uses Git Bash on Windows and /bin/sh, which may not be bash, elsewhere; 'powershell' uses pwsh. Defaults to bash (powershell on Windows without Git Bash)". Also: "When absent, `command` runs through a shell (bash on POSIX, PowerShell on Windows without Git Bash)".
- So the default depends on whether Git Bash is found (`CLAUDE_CODE_GIT_BASH_PATH`, else auto-detect; the binary says "not found, or not a fixed absolute path; falling back to auto-detection"). The `shell` field on the entry overrides it. Not probed: a PC with no Git Bash at all (cannot be simulated here, auto-detect finds Program Files). cmd is not a hook shell: the schema offers only bash and powershell.

## 2. `${CLAUDE_PLUGIN_ROOT}` (observed)
- It is set as an env var (`env_root` in every marker) **and** the command text is rewritten per shell before the shell sees it. Evidence is the single-quoted `'${CLAUDE_PLUGIN_ROOT}'` argument, which no shell expands:
  - bash arrived as `${CLAUDE_PLUGIN_ROOT}`, unchanged. In bash the double-quoted form is expanded by bash from the env var, which holds a forward-slash path (`C:/Users/Home Office/...`).
  - pwsh arrived as `${env:CLAUDE_PLUGIN_ROOT}`. Claude Code rewrote the placeholder to PowerShell's env syntax, and the env var holds a backslash path.
- A double-quoted `"${CLAUDE_PLUGIN_ROOT}/probe.py"` worked in both shells, in the exec form (entry C, expanded as an element), and a path with a space (`C:\Users\Home Office`) survived in all three: every marker shows `script` as the full path with `Home Office` intact.
- So the builder's worry (placeholder not expanding under PowerShell) does not hold on 2.1.346: the double-quoted form works in bash and pwsh.
- Read, binary: "Path placeholders like ${CLAUDE_PLUGIN_ROOT} are substituted per-element as plain strings, so paths with quotes, $, or backticks never reach a shell parser" (exec form), and a validator warning: "If the expanded path contains a space the command can split into several words and fail. Wrap the placeholder in double quotes, or use exec form: {"command": "<executable>", "args": ["${CLAUDE_PLUGIN_ROOT}/..."]}". Shell-form text without quotes breaks on a space, so keep the double quotes.

## 3. Which tools fire, and blocking (observed)
- A plugin hook (`--plugin-dir`, `hooks/hooks.json`) fired for **Bash, PowerShell and Monitor** calls in `claude -p` dontAsk. Every entry logged all three tool names. The `--plugin-dir` plugin is loaded from an untrusted scratchpad cwd. Debug log: "Read hooks.json for plugin hprobe (enabled=true)", "Registered 4 hooks".
- **Exit code 2 blocks** all three tools. The model got `PreToolUse:Bash hook error: [python ... D]: probe exit2 refusal  This hook comes from the hprobe@inline plugin.` (verbatim for Bash and Monitor; exit 2 on a PowerShell call not run, only its JSON deny).
- **A deny decision on stdout blocks**: Bash and PowerShell calls with `probe-deny-json` were refused with the `permissionDecisionReason`. This held with `; exit 0` after the python call (entries A and B both emitted deny JSON and ended in `exit 0`), so the `; exit 0` trailer does not defeat a JSON deny. It would swallow an exit 2 (a hook that blocks by exit code only), so the gate must keep blocking by JSON.
- Control: harmless commands (`echo probe-ok-bash`, `Write-Output probe-ok-ps`, a Monitor `echo`) ran; the markers show each hook saw them.

## Not found / unknown
- A PC with no Git Bash (default shell becomes PowerShell): not run. Entry B shows the powershell route and its placeholder rewrite work, which is the same route.
- Interactive (non -p) sessions: not run.
- Multiple blocking entries: the engine reported one refusal reason (B's) when A, B, C all denied.
