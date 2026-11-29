# Subagent toolset levers on Claude Code 2.1.332

Probed 2026-11-29 on the desktop PC. Everything here was observed, except lines marked "engine text" (read from the
binary, not run).

## How the probes ran

- Runner: `run_probe.sh <cwd> <name> <prompt> [claude args]` in this folder. It strips `CLAUDECODE`, `CLAUDE_PID`,
  `NO_COLOR` and every `CLAUDE_CODE_*` except `CLAUDE_CODE_PLUGIN_DIRS`, then runs
  `claude -p --model sonnet --debug-file logs/<name>.debug.log "<prompt>" < /dev/null`.
- **Scratch runs (b1 to b5):** cwd `probe/`, agent files in `probe/.claude/agents/` (written by `make_agents.py`),
  with `--plugin-dir` for Matt's plugin cache folder and for `lsp-plugin/` (a one-file plugin that declares pyright).
  The scratch folder is **untrusted** and inside a session scratchpad.
- **Trusted runs (c1 to c5):** cwd is the T3 worktree (under `C:/dev`, which is trusted). Agents are passed with
  `--agents "$(cat trusted-agents*.json)"`, so no file enters the repo. Same fields as frontmatter, as JSON.
- Helpers: `probe_mcp.py` (a stdio MCP server with tools alpha, beta, gamma; logs each start) and `probe_hook.py`
  (logs each call with its stdin keys; can refuse).
- Evidence: `logs/*.out.txt` (the session's relay), `logs/*.debug.log`, `logs/hooks.log`, `logs/mcp-starts.log`.
- Subagents answered on Haiku at low effort. Tool lists are the agent's own report; behaviour (a refusal, a connect
  line, a hook log line) is from logs.

Two things the probes taught about probing:
- A `CLAUDE.md` inside a session scratchpad is never loaded (`[CLAUDE.md] not loading ...: it ... is in a session's
  scratchpad`). Test CLAUDE.md behaviour from a real project folder.
- In a subagent transcript, read `message.model` and the line's `effort`. A raw grep for `claude-` also matches
  `advisorModel` (Opus), which every assistant line carries.

## Summary table

| Lever | Works for a subagent? | Use in the roster |
|---|---|---|
| `tools` | yes, exact allowlist | every agent |
| `disallowedTools` | yes, also beside `tools` | trimming MCP tools |
| `skills` | yes: repo, user, plugin and built-in skills | most agents |
| `mcpServers` inline | yes, trusted folder only | live-checker, platform-scout |
| `mcpServers` by name | yes, gives every tool of that server | not used |
| LSP plugin | session-wide; agent needs `LSP` in `tools` | not used |
| `hooks` | yes, that agent only, trusted folder only | builders, merger, live-checker, scouts |
| `permissionMode` | inert under a bypass session | not used |
| `memory` | yes; adds Read, Write, Edit | not used |
| `isolation: worktree` | yes; base is the default branch | builders |
| `background` | no visible effect: every spawn is async | not used |
| `maxTurns` | yes; stops with no report | bounded agents only |
| `initialPrompt` | not read for a subagent | not used |
| `omitClaudeMd` | yes | test-runner |
| `model`, `effort` | yes | every agent |

## tools (allowlist)

- **Does:** the agent gets exactly the listed tools. Nothing is inherited.
- **Syntax:** `tools: Read, Grep, Bash` (comma list) or a YAML list.
- **Proof (b1):** `p-allow` with `tools: Read, Bash, Skill, LSP, WebFetch, WebSearch, Agent, mcp__sess__alpha` reported
  exactly those eight and called `mcp__sess__alpha` (`TOKEN-sess-alpha-7391`). `p-none` (no `tools`) reported the
  session's full set: Agent, Bash, Edit, Glob, Grep, PowerShell, Read, Skill, ToolSearch, Write, plus deferred names
  (LSP, WebFetch, WebSearch, NotebookEdit, Monitor, SendMessage, TaskStop, worktree tools, every session MCP tool).
- **MCP tools:** `mcp__<server>__<tool>` picks one tool of a session server; `mcp__<server>__*` picks them all
  (`p-wild`: `tools: Read, mcp__sess__*` gave Read plus alpha, beta, gamma). An agent with a `tools` list that names no
  MCP tool has none of the session's servers. That is how every roster agent stays off Playwright.
- **LSP:** the tool is named `LSP`. It is deferred in a full toolset and loaded directly when listed.
- **Agent:** listable. No roster agent gets it (a subagent that delegates hides work from the lead).
- **Skill:** listable. With it the agent also gets the skill listing, filtered by the project's `skillOverrides` (c1,
  `t-skilllist`: 26 names, none of the 14 turned off, 11 of Matt's).
- **WebFetch, WebSearch:** listable and working (c2, `t-web`: fetched example.com, searched). The repo CLAUDE.md line
  "WebFetch through the `web-fetch` agent" is about the lead's own deferred toolset, not a limit on subagents.
- **ToolSearch:** absent when a `tools` list is set and nothing is deferred. MCP tools an agent gets through its list
  or its own server arrive loaded, not deferred.
- **Traps:**
  - `Bash(pattern)` is not a way to narrow a tool. `tools: Bash` with `disallowedTools: Bash(echo FORBIDDEN*)` refused
    to spawn: "would be spawned with zero tools ... not available to subagents [Bash]" (c2, `t-denyrule`). A pattern
    removes the whole tool. Narrow a shell with a hook.
  - A list that resolves to nothing refuses the spawn, so a typo in the only tool name breaks the agent loudly.

## disallowedTools (denylist)

- **Does:** removes tools. Works alone (from the full set) and beside `tools`.
- **Syntax:** `disallowedTools: Write, Edit, mcp__playwright__browser_run_code_unsafe`; `mcp__<server>__*` works.
- **Proof:**
  - Alone (b1, `p-deny`): `Write, Edit, NotebookEdit, mcp__sess__*, WebSearch` all gone, the rest kept.
  - Beside `tools` (b5, `p-comment`): `tools: Read, Grep` with `disallowedTools: [Grep]` gave Read only.
  - On the agent's own MCP server (c1, `t-mcp`): `tools: Read, mcp__own__alpha`, `disallowedTools: mcp__own__gamma`
    gave Read, alpha and beta.
  - Beats memory's automatic tools (b4, `p-memdeny`).
- **Trap:** the engine's own schema text says "Ignored if `tools` is set". That is wrong on 2.1.332; the probes above
  are the truth. Re-check after an engine update.

## skills (preload)

- **Does:** puts each skill's `SKILL.md` text in the agent's context at spawn, with its base folder. The agent needs
  no `Skill` tool for it.
- **Syntax:** a YAML list. Repo and user skills by bare name, plugin skills as `<plugin>:<name>`, built-ins by bare name.
- **Proof (b2, `p-skills`; c1, `t-preload`):** the debug log printed `[Agent: p-skills] Preloaded skill '<name>'` for
  each of `probe-skill` (project), `setup-check` (user level), `mattpocock-skills:tdd`, `plugin-authoring` and
  `simplify`, and the agent quoted a sentence from each. From the repo worktree: `mattpocock-skills:tdd`, `live-check`
  and `pre-merge-review` preloaded.
- **Traps:**
  - A missing name only warns in the debug log (`Skill 'x' specified in frontmatter was not found`); the agent runs
    without it. The contract test must check every name.
  - A skill turned `off` in `skillOverrides` counts as missing (`docx` in c1).
  - Sibling files are not loaded. `tdd`'s `tests.md` and `mocking.md` stayed out; the agent gets the base folder and
    needs `Read` to open them.
  - A preloaded skill that says "call the Skill tool with X" needs `Skill` in `tools`. `tdd` points at
    `codebase-design` that way.
  - Skills with `disable-model-invocation: true` (Matt's `implement`, `to-spec` and others) were not tried as preloads.
  - Built-ins adapt to the toolset: preloaded `simplify` said "The Agent tool isn't available in this context".
  - `plugin-authoring` embeds the session's dev-mods path, so its text differs per session.
  - Engine text: there is a cap on how many names are preloaded (a warning names "only the first N"). The roster
    preloads at most three.
  - Matt's plugin is installed for the project path `...\worktrees\matt-bootstrap`. It still loaded from the T3
    worktree through the project's `enabledPlugins`. Stage 2 re-proves this from main after the merge.

## mcpServers (the agent's own servers)

- **Does:**
  - An inline entry starts a server when the agent starts and stops it when the agent ends. Only that agent sees it.
  - A string entry names a server the session already has and hands the agent all of its tools.
- **Syntax:**
  ```yaml
  mcpServers:
    - microsoft-learn:
        type: http
        url: https://learn.microsoft.com/api/mcp
    - browser:
        command: cmd
        args: ["/c", "npx", "-y", "@playwright/mcp@0.0.86", "--browser", "msedge", "--headless", "--isolated"]
    - playwright          # string: a server from .mcp.json
  ```
- **Proof:**
  - Inline stdio (c1): `[Agent: t-mcp] Connected to MCP server 'own' with 3 tools`; `mcp-starts.log` shows the
    server started with the agent's cwd.
  - Inline HTTP (c2, `t-learn`): tools `mcp__microsoft-learn__microsoft_docs_search`, `..._code_sample_search`,
    `..._docs_fetch`; a search returned the ConvertFrom-Json page.
  - Inline Playwright under the name `browser` (c5, `t-browser`): 25 tools, navigated to example.com.
  - String reference (c1, `t-pw`): `tools: Read` plus `mcpServers: [playwright]` gave Read and all 25 Playwright
    tools, loaded. `disallowedTools` trimmed two of them (`t-pw2`).
- **Traps:**
  - Every tool of the agent's own server appears whatever `tools` says (`t-mcp2`: `tools: Read` gave Read plus all
    three). Trim with `disallowedTools`.
  - Untrusted folder: skipped, with a debug-log error naming the fix ("Skipping frontmatter MCP servers for agent
    'p-mcp': the folder its definition file came from is not trusted"). `C:/dev` is trusted on the desktop. On the
    laptop the repo folder must have had its trust dialog accepted once.
  - Inline servers need no `.mcp.json` approval.
  - Engine text: reserved names are skipped, and an inline entry whose name the session already holds can be skipped
    ("the session holds this server name for its own entry"). In c5 an inline `playwright` beside the session's
    `playwright` still showed 25 tools, so it is unclear which one served. Give an inline server a name the session
    does not use.
  - A first `npx` start downloads the package; a cold start can time out.

## Language-server plugins

- **What the marketplace lists** (`claude-plugins-official`, each plugin is only an `lspServers` entry):

  | Plugin | Binary it needs | Files |
  |---|---|---|
  | pyright-lsp | `pyright-langserver` (npm `pyright`, or pip) | .py .pyi |
  | typescript-lsp | `typescript-language-server` (npm, with `typescript`) | .ts .tsx .js .jsx .mts .cts .mjs .cjs |
  | rust-analyzer-lsp | `rust-analyzer` | .rs |
  | gopls-lsp | `gopls` | .go |
  | clangd-lsp | `clangd` | C and C++ |
  | csharp-lsp | `csharp-ls` | .cs |
  | jdtls-lsp | `jdtls` | .java |
  | kotlin-lsp | `kotlin-lsp` | .kt .kts |
  | lua-lsp | `lua-language-server` | .lua |
  | php-lsp | `intelephense` | .php |
  | ruby-lsp | `ruby-lsp` | .rb and others |
  | swift-lsp | `sourcekit-lsp` | .swift |
  | liquid-lsp | (Shopify's repo) | Liquid |

  There is none for PowerShell.
- **On this PC:** `pyright-langserver` 1.1.414 and `typescript-language-server` 6.0.3 are still on PATH, left from
  before the clean slate. The installer no longer installs either.
- **Does:** a plugin loads for the whole session. A subagent uses the server only through the `LSP` tool.
- **Proof (b3, `p-lsp`):** with the pyright probe plugin loaded, `tools: Read, LSP` got hover
  (`(function) def greet(name: str) -> str`) and document symbols for `sample.py`.
- **Traps:**
  - No per-agent switch: the plugin is on for the session or off. An agent stays off it by not listing `LSP`.
  - Diagnostics go to the wrong reader. After a subagent's Edit introduced a type error, the subagent got nothing and
    the **main session** got pyright's diagnostics (b4, `p-diag`). A language server therefore adds noise to the lead
    for every builder edit, and gives the builder nothing unless it asks through `LSP`.
  - A fresh builder worktree has no `node_modules` and no `mods/session-cards/tsconfig.json` (both gitignored), so a
    TypeScript server there resolves no types.

## hooks (per agent)

- **Does:** registers hooks for that agent's run only.
- **Syntax:** the settings shape under a `hooks:` key.
  ```yaml
  hooks:
    PreToolUse:
      - matcher: Bash|PowerShell
        hooks:
          - type: command
            command: python -I -S "$CLAUDE_PROJECT_DIR/.claude/hooks/git_guard.py" merger
  ```
- **Proof (c1, c4):**
  - `Registered 1 frontmatter hook(s) from agent 't-postfail' for session <agent id>` in the debug log.
  - `PreToolUse` with matcher `Bash|PowerShell`: exit 2 refused `echo FORBIDDEN` in both tools; the agent saw
    `PreToolUse:Bash hook error: [...]: probe hook agent-pre refused: ...`.
  - `PostToolUse` with matcher `Write|Edit`: fired after the write. Exit 2 reached the agent as
    `PostToolUse:Write hook blocking error from command: ...: LINT-FAIL-TOKEN-88 ...`. The file stays written.
  - `Stop` fired as `SubagentStop`, with `last_assistant_message` and `agent_transcript_path` on stdin.
  - Scope: in the same session, another agent and the main session both ran `echo FORBIDDEN...` untouched.
  - Stdin carries `agent_type` and `agent_id`, so a project-level hook could also tell agents apart.
  - Environment (c4, `t-isohook`): for a worktree-isolated agent the hook's cwd is the agent's worktree, and
    `CLAUDE_PROJECT_DIR` is the session's project folder (the lead's checkout). A hook script addressed through
    `$CLAUDE_PROJECT_DIR` is the lead's copy, so a builder cannot weaken its own guard by editing its worktree.
  - YAML comments in frontmatter are fine (b5), so each hook can carry its "why" line.
- **Traps:**
  - Untrusted folder: skipped, as for MCP (b2: `p-hooks` ran `echo FORBIDDEN` freely).
  - A hook that crashes fails open. Exit 1 is not a refusal: a `TypeError` in the probe hook let the tool call through
    with no message to the agent (c2). A guard must catch its own errors and exit 2.
  - `SubagentStart` in an agent's own frontmatter did not fire.
  - `python <missing file>` exits 2, so a hook whose script is missing refuses every matching call. That is the safe
    direction for a guard and a loud one for an edit check.

## permissionMode

- **Does:** nothing under this setup. The installed settings run every session in `bypassPermissions`, and the
  session's mode wins.
- **Syntax:** `permissionMode: plan` (also `default`, `acceptEdits`, `dontAsk`, `bypassPermissions`).
- **Proof:** under the bypass session, `t-plan` and `t-default` both wrote a file and ran Bash (c1). Under a
  `--permission-mode default` session, the plan agent reported plan mode active and the `bypassPermissions` agent was
  still refused a write (c3).
- **Trap:** it reads like a safety lever and is not one here. Restrict with `tools` and hooks.

## memory

- **Does:** gives the agent a folder, tells it to keep a `MEMORY.md` there, loads that file into its prompt at spawn,
  and adds Read, Write and Edit to its tools.
- **Syntax:** `memory: user`, `project` or `local`.
- **Where (b3):**
  - `user`: `~/.claude/agent-memory/<agent>/` (per PC, shared by every project).
  - `project`: `<cwd>/.claude/agent-memory/<agent>/` (in the repo, meant to be committed).
  - `local`: `<cwd>/.claude/agent-memory-local/<agent>/`.
- **Proof:** `tools: Read` with `memory:` reported Read, Write, Edit and quoted the folder. The folder is created at
  spawn.
- **Traps:**
  - It hands Write and Edit to a read-only agent. `disallowedTools: Write, Edit` removes them again (b4), and then
    the agent cannot write its memory.
  - `project` lands in whichever checkout the session runs from, so in a worktree it is lost unless committed.
  - Nothing carries `user` memory to the other PC.

## isolation

- **Does:** `worktree` runs the agent in a new git worktree `.claude/worktrees/agent-<id>` on branch
  `worktree-agent-<id>`. It is removed when the agent ends with no change.
- **Syntax:** `isolation: worktree` (`remote` also parses; not probed).
- **Proof (c1, c5):** `Created agent worktree at: ...` and `Removed agent worktree at: ...` in the debug log;
  `settings.local.json` is copied in.
- **Traps:**
  - **Base.** The worktree started at `3e89d39` (main) while the session stood on `401341d` (c1). With
    `"worktree": {"baseRef": "head"}` in settings it started at `401341d` (c5). Without that setting a builder must
    reset onto the integration branch tip first.
  - Gitignored files are absent: `node_modules`, the mod's `tsconfig.json`.
  - A branch can sit in one worktree only, so the merger cannot be isolated: it works where the integration branch
    is checked out.
  - Never run `install.ps1` from a worktree (repo rule).

## background

- **Does:** nothing visible on 2.1.332. Every spawn returned "Async agent launched successfully" and reported later
  as a notification, with or without `background: true` (b3). The Agent tool's own text says subagents run in the
  background.
- **Syntax:** `background: true`.

## maxTurns

- **Does:** stops the agent after that many API round trips.
- **Syntax:** `maxTurns: 30`.
- **Proof (b3, `p-turns`):** `[Agent: p-turns] Reached max turns limit (2)`. The lead got no report, only a note: "this
  agent stopped at its 2-turn limit before finishing ... Send the agent a message (SendMessage) to let it continue".
- **Trap:** a tight limit loses the report. Use it as a runaway brake on bounded jobs, set well above normal.

## initialPrompt

- **Does:** nothing for a subagent. Engine text: "Not read when spawned as a subagent".
- **Proof (b3, `p-init`):** the agent's first user message was the lead's prompt alone and the marker word was absent.

## omitClaudeMd

- **Does:** the agent runs without the user, project and local CLAUDE.md.
- **Syntax:** `omitClaudeMd: true`.
- **Proof (c1):** `t-claudemd` listed the six headings of the repo CLAUDE.md; `t-omit` said "no CLAUDE.md in context".
- **Trap:** it also drops the global rules file (the GitHub rule, the guard rule, the subagent scope line), so the
  agent's body must carry what it needs.

## model and effort

- **Proof (b3):** `p-effort` (`model: sonnet`, `effort: medium`) answered on `claude-sonnet-5-5` with
  `"effort":"medium"`; the Haiku probes show `claude-haiku-5-5` and `"effort":"low"`.
- **Syntax:** `model: opus|sonnet|haiku|inherit`; `effort: low|medium|high|xhigh|max`.

## Other fields the parser reads (engine text, not used)

- `autoCompactWindow`: lowers the agent's compaction point.
- `observer`, `observerMessage`, `observeSubagents`, `observeToolResults`: an agent type spawned beside this one that
  receives read-only activity digests. Not probed.
- `color`: display only.
