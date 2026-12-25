# Claude Code engine facts

Each fact names the engine version and date it was proven on. Re-probe after an update before relying on one.

## Subagents (2.1.332, proven 2026-11-29)

- **Frontmatter that works:** `.claude/agents/*.md` frontmatter honours `tools`, `model`, `effort`, `skills` and `mcpServers`.
  - A probe agent with `model: haiku`, `effort: low` showed `claude-haiku-5-5` and `"effort":"low"` on every transcript message.
  - `skills:` put the skill's full text into the agent's context ("Preloaded skill" in the debug log).
  - `mcpServers:` with inline config started a server for that agent only. The main agent never had its tools.
- **Other fields the parser reads:** `disallowedTools`, `permissionMode`, `isolation`, `memory`, `maxTurns`, `background`, `initialPrompt`, `omitClaudeMd`, `hooks`, `autoCompactWindow`.
- **Trusted folders only.** Frontmatter MCP servers are skipped when the agent file's folder isn't trusted. The debug log said: "Skipping frontmatter MCP servers for agent 'probe': the folder its definition file came from is not trusted".
- **Own MCP servers bypass `tools:`.** All tools of an agent's own MCP server appeared (25 Playwright tools) although `tools:` listed two. Trim them with `disallowedTools`.
- **The main thread can be an agent.** The `agent` setting names one for the main thread and applies its system prompt, tool restrictions and model. It wasn't probed whether that replaces the default system prompt.

## Skills (2.1.332, proven 2026-11-29)

- **`skillOverrides` names:** keys take a skill's bare name (`docx`). `deep-research` is the exception and needs `anthropic-skills:deep-research`.
- **Override values:** `"off"`, `"name-only"`, `"user-invocable-only"`, `"on"`.
- **Name collisions:** with a plugin skill named `code-review` installed beside Claude Code's own, a bare `Skill("code-review")` ran Claude Code's. `skillOverrides: {"code-review": "off"}` hid only Claude Code's; the plugin's stayed.
- **Print mode hides some skills:** `claude -p` doesn't list the interactive-only skills (the `artifact-*` ones).

## Project config (2.1.332, proven 2026-11-29)

- **`.mcp.json` approval:** a project's own `.claude/settings.json` can approve its `.mcp.json` servers with `enabledMcpjsonServers` once the folder is trusted.
- **Connectors off:** `disableClaudeAiConnectors: true` turns off the claude.ai connectors for that project.
- **Project-scope plugins:** `claude plugin install <plugin> --scope project` writes `enabledPlugins` into the project's `.claude/settings.json`.
- **Hooks on Windows:** a hook command such as `python -I -S ~/.claude/...; exit 0` ran through the hook shell with `~` expanded.

## Tools in this setup (proven 2026-11-29)

- **Playwright MCP:** `@playwright/mcp@0.0.86` via `cmd /c npx`, with `--browser msedge --headless --isolated`. Edge ships with every Windows 11 PC; the user agent read `HeadlessChrome ... Edg/158`.
- **YouTube transcripts:** a plain web fetch gets none, and the timedtext URL from the page returns 404 without a token. yt-dlp with `--write-auto-subs --sub-format json3` works.
- **Antigravity (`agy` 1.5.19):** it has a `-p` print mode. Headless runs need `--dangerously-skip-permissions` (or permission allow rules) to run any command. The user's Plus quota ran out on 2026-11-29 and resets about 2026-12-04.
- On 2026-12-04, agy updated itself to 1.5.24 when a research agent ran `agy --version`. Image generation on Plus failed with HTTP 500 the same day: see [agy image generation](agy-image-generation.md).

## Subagent levers, full probe set (2.1.332, proven 2026-11-29 by T3, source: [notes](notes/claude-code/2026-11-29-subagent-levers-2.1.332.md))

- **`tools` and `disallowedTools`:** `tools` is an exact allowlist. `disallowedTools` works beside it.
- **`mcpServers`:** by name, it gives every tool of that server.
- **Skills preload:** `skills` preloads repo, user, plugin (`mattpocock-skills:<name>`) and built-in skills.
- **Hooks:** frontmatter `hooks` run for that agent only, and, like its MCP servers, only in a trusted folder.
- **Language servers:** an LSP plugin is session-wide, and an agent needs `LSP` in `tools`. A language server's diagnostics after a subagent's edit go to the lead's session, not the builder's.
- **Settings with no effect on a subagent:**
  - `permissionMode` is inert when the session runs in bypass, because the session's mode wins;
  - `background` has no visible effect, because every spawn is already async;
  - `initialPrompt` isn't read for a subagent.
- **Memory:** `memory` works, and adds Read, Write and Edit on its folder.
- **`maxTurns`:** stops the agent with no report.
- **`omitClaudeMd`:** works.
- **Worktrees:** `isolation: worktree` bases the worktree on the default branch, unless the project sets `worktree.baseRef: "head"`.
- **An isolated agent's context:** it holds the lead checkout's CLAUDE.md and skills, not its own worktree's copies.

## Round 1 triage facts (2.1.332, found 2026-11-30 by engine-scout, sources: [notes](notes/claude-code/2026-11-30-setup-review-r1-engine-facts-2.1.332.md), [isolation notes](notes/claude-code/2026-11-30-isolated-worktree-shell-check-2.1.332.md))

- **CLAUDE.md in subagents:** subagents load the user, project and local CLAUDE.md. `omitClaudeMd: true` drops all three together; no lever drops one (observed 2026-11-29, read in the binary).
- **180 s foreground cap:** an async subagent's foreground Bash is capped at 180000 ms whatever `timeout` says; the command carries on in the background (observed). A 1h subagent prompt cache lifts it (read only). `run_in_background` is the cheaper route.
- **`modelSettings`:** `/autocompact` and `/effort` write it per model (`effortLevel`, `maxEffortLevel`, `autoCompactWindow`). Within one settings file, the per-model window beats the top-level one (read).
- **Mod surfaces:** 2.1.332's mod API has `AgentRow`, a surface for the agent list under the prompt (read from the d.ts). This supersedes the 2.1.308 "not a mod surface" claim below.
- **Trimming an agent's own MCP tools:** only `disallowedTools` with exact names works. Playwright's `--caps` only adds tools, `tools:` doesn't trim, and partial wildcards don't match (observed).
- **Hooks that can't run:** a PreToolUse command hook exiting 127 or 1 lets the call proceed. `"onFailure": "block"` makes it fail closed (observed in settings; not probed in agent frontmatter). *Superseded on 2026-11-30, see the next line.*
- **`onFailure: block` in agent frontmatter (2.1.332, 2026-11-30):** observed there too, during the round 1 nits batch: as of `Doofess/claude-setup@460929f`, CLAUDE.md's Guards section records it "observed in agent frontmatter on 2026-11-30", and the roster's guards rely on it. Flagged as missing here by setup-review round 2 (2026-11-30).
- **Hiding a skill:** `disable-model-invocation: true` also blocks `skills:` preload (observed). To keep the skill listing from one agent, leave `Skill` out of its `tools:`; preload still works (observed).
- **The worktree-isolation shell check:** for an agent with `isolation: worktree`, the engine refuses a shell command that names git more than once, a `cd`, `-C`, `--git-dir` or `--work-tree` to a computed path or the shared checkout, a wrapper word ahead of a git call, or a command too complex to parse. Its message starts "This agent is isolated in the worktree"; git_guard's starts "Refused by git_guard". No lever found (read from the binary, not probed: the scout's guard refuses `git init` in a scratch folder).

## Mod surfaces (2.1.308 to 2.1.310, proven 2026-10-23 to 2026-10-26)

Moved here on 2026-11-30 from the lead's auto-memory. What the project did with these: [session-cards mod](../claude-setup/session-cards-mod.md).

- **Not a mod surface (2.1.308; superseded on 2.1.332, see Round 1 triage facts above):** the background-agent list under the prompt (`● main / ( ) Explore …`) is not a `ui.render` surface, and `RenderComponent` has no entry for it. The Agent `ToolUse` row above it is the mod's.
- **Slash-command echo (2.1.310):** a typed slash command raises `UserMessage` with `origin: composer`, but the engine draws its own grey echo row whatever the hook returns.
- **`PromptHint` (2.1.310):** its `hint` leaves out the mode label drawn before it on the same row (`⏵⏵ bypass permissions on · `, 27 cells). With a background shell running, the hint is just `1 shell`. The mode is on no event. Measured label widths: default 0, acceptEdits 21, auto 18, bypass 27, dontAsk 18, plan 17. The status row and the hint row both start at screen column 2.
- **`CommandOutput` (2.1.310, probed 2026-10-26 with a logging mod on a resumed transcript copy):** raised only for a `local_command` system row that carries `commandRun` and non-empty text.
  - Picker (`local-jsx`) commands that close with the default display (`/model`, `/effort`, `/mcp`, `/plugin`, `/theme`, `/login`, `/advisor`) store their output as a plain user message with no `commandRun`. The engine draws its own `⎿` row and raises neither `CommandOutput` nor `UserMessage`. In the binary: `case"local-jsx"` → `w?.display==="system"`.
  - `/clear` raises none (empty output), and skills none (no output row). `/context`, `/color`, `/usage`, `/memory`, `/skills` and `/reload-plugins` raise it.
- **dev-mods hot load (October 2026):** a mod copied into `~/.claude/dev-mods/<session id>/<mod>/` makes the engine ask the user once; it loads at turn end and reloads on each save. The transcript JSONL carries `<mod>: This mod reloaded…` or `…didn't load` lines. A copy left behind makes a restart load the mod twice.
- A mod cannot recolour Claude Code's own tree: `next(e)` resolves to an opaque engine node (read in the d.ts of 2.1.352, recorded in better-tui's manifest until `Doofess/better-tui@7cea9ed`), so a recoloured surface is drawn anew from its render props.

## Background-task labels (2.1.332, read from the binary on 2026-11-30 by mod-dev for Doofess/claude-setup#116)

The footer pill's label switch. The 2.1.310 hint above (`1 shell`) still holds for shells. Each label is `1 <thing>` or `N <things>`.
- Shells, joined with `, ` to monitors: `1 shell, 2 monitors`.
- Agents: `background agent`. 2.1.310's `local agents` is no longer produced.
- Workflows: `background dynamic workflow`.
- Teams: `team`.
- MCP: `MCP task`.
- Monitors: `Artifact comment monitor`, otherwise `monitor`.
- Scheduled: `N scheduled task(s)`.
- Cloud, behind `◇`: `cloud session`, `cloud dynamic workflow`.
- Ultraplan: `◆ ultraplan ready`, `◇ ultraplan needs your input`, `◇ ultraplan`.
- No count: `dreaming`, `auto-mode scan`, `saving memories`. Not proven: whether these three reach the footer pill (the filter function is opaque in the minified code).
- Anything else: `N background task(s)`.
- The changelog says the `/tasks` header and the footer's count became one number across shells, monitors, MCP calls, agents, workflows and scheduled tasks.

## The Claude in Chrome startup dialog (2.1.332, read from the binary on 2026-11-30 by engine-scout; source: [notes](notes/claude-code/2026-11-30-chrome-dialog-dontask.md))

- **When it shows:** at interactive startup, in every permission mode but bypass (it shows in default, acceptEdits, dontAsk, auto and plan), and only when all three hold:
  - the extension is detected;
  - `claudeInChromeDefaultEnabled` is unset in `~/.claude.json`;
  - the `tengu_chrome_auto_enable` flag is on.
- **Print mode** (`-p`) never shows it.
- **Answering it** writes `claudeInChromeDefaultEnabled`, which is global.
- **Levers for a single session:**
  - `--no-chrome` suppresses it and turns Chrome off in that session.
  - `CLAUDE_CODE_ENABLE_CFC=0` in the process environment also suppresses it (not tested).
  - `CLAUDE_CODE_DISABLE_CFC_PROMPT` does not suppress it.
- **Observed on 2026-11-30:** a live-check demo started with `-Prompt` stopped on it under `dontAsk`. Later demos in acceptEdits and plan did not show it. By then `~/.claude.json` held `claudeInChromeDefaultEnabled: true`, which most likely came from capture.ps1's keystrokes answering the dialog in an earlier demo. So those runs don't show that acceptEdits or plan avoid it.

## dontAsk and the Agent tool (2.1.332, one probe on 2026-11-30 by skill-writer for PR #118 review round 3)

- **An unlisted Agent call is not refused.** A `claude -p --model haiku --permission-mode dontAsk` session whose `--allowedTools` did not name Agent still spawned a subagent. The debug log showed `tool=Agent ... outcome=ok`, and the subagent answered "pong". Source: that builder's report on PR #118 (no notes file).
- **This narrows a claim in the roster.** As of Doofess/claude-setup@ae63151, `.claude/agents/engine-scout.md:40` says dontAsk refuses every tool `--allowedTools` does not list. That holds for the Read, Grep, Glob and Edit cases observed earlier the same day, but not for Agent. Not reworded in PR #118; listed for its follow-up ticket.

## Local and gitignored project files (2.1.332, read from the docs and `--help` on 2026-11-30 by a general-purpose agent in marshell's rollout session; not probed live)

- **`CLAUDE.local.md`:** still documented on the memory page, and not deprecated. It loads after `CLAUDE.md` in the same folder. Claude Code doesn't gitignore it itself. A `CLAUDE.local.md` stops the direct read of `AGENTS.md`; a `CLAUDE.md` that imports `AGENTS.md` is unaffected. An `@` import from outside the project shows an approval dialog once, and if declined it stays off.
- **Local-scope plugins:** `claude plugin install --help` lists `--scope user|project|local`. Per the plugin install page, local scope writes `enabledPlugins` into `.claude/settings.local.json`, and local wins over project, which wins over user.
- **`install.ps1 -Project` reads only `settings.json`.** As of Doofess/claude-setup@16a95f3, `Get-ProjectPlugins` (`install.ps1:1706-1707`) reads `enabledPlugins` and `extraKnownMarketplaces` from `.claude\settings.json` only. A plugin enabled only in `settings.local.json` is invisible to it.
- **Gitignored `.claude/` in worktrees:** `git worktree add` brings only tracked files. `.worktreeinclude` copies gitignored matches only into worktrees Claude Code creates (`--worktree`, subagent isolation, desktop parallel sessions), not into a manual `git worktree add`. Per the worktrees page, a worktree session whose checkout has no `.claude/skills` folder loads the main checkout's project skills, and the same read-through covers `.claude/agents` and `.claude/commands` (2.1.277+).
- **Matt's setup skill** (`mattpocock-skills` 1.3.1, `setup-matt-pocock-skills/SKILL.md:38-47`) offers four trackers: GitHub, GitLab, local markdown (`.scratch/<slug>/`) and other. It writes `docs/agents/issue-tracker.md`, writes `domain.md` and `triage-labels.md` (the latter only when `triage` is installed), and adds the `## Agent skills` block to `CLAUDE.md`, or to `AGENTS.md` when there's no `CLAUDE.md` (`:74-100`).

## Code review (2.1.332, read from the binary 2026-11-30 by engine-scout, source: [notes](notes/claude-code/2026-11-30-code-review-reads-only-diff.md))

- **`/code-review <PR url>` reads only the diff** (`gh pr diff`, or the pulls API with the diff Accept header). Its recipe never reads the PR body, conversation comments or earlier reviews.
- **Its args** are an effort level, `--fix`, `--comment`, `--post`, `--no-post` and `--max-findings`. Every other word joins the target string, so args cannot carry context, and extra words after a PR URL break its match.
- **Consequence:** a re-review cannot see earlier rounds' verdicts. Repeated findings can only be filtered on the lead's side.

## Resuming an isolated agent (2.1.332, probed 2026-11-30 by engine-scout, source: [notes](notes/claude-code/2026-11-30-resumed-agent-keeps-worktree.md))

- **Worktree kept:** a finished `isolation: worktree` agent resumed through SendMessage runs again in the same worktree (same `pwd`, probed twice), while that folder exists. A vague resume message may run no tool, so tell it what to run.
- **Worktree removed:** the resume is refused ("its worktree no longer exists, and the fallback directory is not covered by the session's isolation fences"). The agent never runs in the main checkout.
- **Read from the binary, not probed:** a worktree the engine cleaned up itself (an agent that changed nothing) resumes with no worktree. A lead that itself sits in a worktree falls back to its fences with a log line.

### Superseded in part (2.1.341, probed 2026-12-10 by engine-scout, source: [notes](notes/claude-code/2026-12-10-agent-worktree-removal-and-resume.md))

- **Resume after removal:** the 2.1.332 "refused" claim above no longer holds for a worktree the engine removed itself. SendMessage succeeds, and the resumed agent runs in the lead's own checkout (its `pwd` and toplevel the main repo root, branch `main` there). Seen live the same day: #259's first skill-writer, resumed, reported the lead's checkout and stopped at its resume check.
- **What counts as unchanged:** removed after doing nothing, or after `reset --hard` back to an ancestor of the start commit. Kept after a reset to a commit outside the start's history, a new merge commit, an untracked file, or an uncommitted edit. Exact git commands not readable (stripped binary).
- **Consequence:** before resuming a stopped builder, check `git worktree list`; a missing worktree takes a fresh builder (Doofess/claude-setup#276).

## dontAsk and Agent (2.1.332, 2026-11-30; observed by engine-scout probe, flag read from the binary by skill-writer)

- **dontAsk does not refuse Agent:** in a `claude -p --permission-mode dontAsk --allowedTools ...` session, an unlisted Agent call ran. Read, Grep, Glob and Edit were refused.
- **`--disallowedTools` is a deny rule honoured in any permission mode** (read from the binary, not probed). It takes every word up to the next option, so place it before another option or it swallows the prompt.
- **Prompted live-check demos** (capture.ps1 `-Prompt`) run in dontAsk with a system prompt that allows no tool calls, so they cannot show a state that needs a tool, such as a background task.


## PreToolUse rewrites and preloaded skills (2.1.333, proven 2026-12-01 by marshell's lead session)
- A PreToolUse hook's `updatedInput` for a Bash call is applied when the hook returns **no** `permissionDecision`: with marshell's cargo lock held by a background command, `cargo --version && echo mixed-done` (routed by `route-cargo.mjs`, which answers `allow` only for an all-cargo command and no decision otherwise) printed "Waiting for the cargo lock, held by PID …", ran after 24 s and echoed. So a router can rewrite without auto-approving the rest of a compound command. Source: [marshell rollout](../marshell/2026-11-30-agent-workflow-rollout.md).
- A hook in project `settings.json` and agent files in `.claude/agents/` merged into the session's own worktree take effect in the running session without a restart (marshell, 2026-12-01: new agent types and the cargo router applied as soon as their merges landed in the lead's checkout).
- A subagent's preloaded `skills:` arrive as invocation blocks before its task; asked to "list the preloaded skills", two Sonnet agents answered "none" and corrected it when asked to quote the skill's first sentence. Prove a preload by quoting, not listing.

## Local settings in a worktree (2.1.333, probed 2026-12-01 by engine-scout, source: [notes](notes/claude-code/2026-12-01-worktree-local-settings-automemory.md))

- **A worktree session reads only its own local settings.** A session whose cwd is a git worktree reads that worktree's `.claude/settings.local.json`. The main checkout's file, and so its `autoMemoryDirectory`, does not apply; the session falls back to the default memory folder under the main checkout's project key.
- **`settings.local.json` is found from the project cwd** (read from the binary). There is no lookup through the git common dir. `.worktreeinclude` copies gitignored matches into worktrees Claude Code creates.
- **Not probed:** whether `isolation: worktree` subagents use auto-memory.


## Language servers, MCP config and agents in a worktree session (2.1.333, observed 2026-12-01 by omnichannel-platform's lead)

- **Language servers are per session, shared by subagents.** In omnichannel-platform's lead session (in the `agent-rollout` worktree), the TypeScript bridge (node, 57 MB) and the Kotlin `intellij-server` (330 MB) both ran as children of the session's `claude.exe` (Get-CimInstance parent PIDs), not of any subagent. So splitting builders by language keeps each builder's own work in one language but doesn't stop both servers running together once any agent touched each language. Omnichannel-platform's owner kept its language split anyway ([rollout page](../omnichannel-platform/2026-12-01-agent-workflow-rollout.md)).
- **A worktree session also reads the `.mcp.json` of the folders above it.** The worktree's own `.mcp.json` listed only `whatsapp_biz`, yet the session loaded `context7`, which `claude mcp get context7` reported as "Project config (shared via .mcp.json)": it came from the main checkout one folder up, still on main. Under bypass mode it was approved without a prompt (compare [sim 0018](../sim/0018-a-contract-test-pins-text-not-effect.md)).
- **MCP server instructions reach every subagent**, including agents with no MCP tools: the session's servers' instruction blocks arrived in each roster agent's context in #264's live proof, without their tools.
- **Subagents read the lead's `CLAUDE.md`**, from the session's folder, not from their own isolated worktree's copy (#264's live proof).
- **New agent definitions load without a restart:** after `.claude/agents/` changed on the checked-out branch, the session announced the new agent types and dropped the removed ones, twice on 2026-12-01.
- **A stopped background agent can't be resumed:** SendMessage to it returns "was stopped and was not resumed"; its committed work stays in its worktree, and a fresh agent can continue from its branch.
- **Refined, 2026-12-01 (omnichannel-platform #269 live proof):** subagents get the lead's instructions as loaded when the session started, not the file on disk: after `CLAUDE.md` changed on the checked-out branch mid-session, a new `database` agent still saw the old roster text, while the hooks (read from disk) enforced the new areas. A session restart refreshes the instructions agents see.

## LSP entries: fields, winner, didSave, one root (2.1.345, probed 2026-12-11 by engine-scout, source: [notes](notes/claude-code/2026-12-11-lsp-config-fields-and-behaviour.md))
- **One server per entry per session, with one root** (the session cwd or `workspaceFolder`). Files in other worktrees are opened by absolute URI, and `didChangeWorkspaceFolders` is never sent. This refines the 2026-12-01 section above.
- **Passing through:** `initializationOptions` reaches `initialize` unchanged, `env` reaches the server process, and `settings` goes out through `didChangeConfiguration`.
- **Same extension:** the first plugin loaded wins, and the loser never starts (WARN). An invalid `.lsp.json` logs an ERROR, and one bad entry drops the whole file.
- **After an Edit:** the client sends `didChange` and then `didSave`.
- **Restarts:** there is no idle shutdown. A crashed server respawns on the next request, and `maxRestarts: 2` did not cap five respawns.
- What this means for memory caps: [language server memory knobs](language-server-memory-knobs.md).

## Artifacts become an MCP server (2.1.335, observed 2026-12-03 by marshell's lead session)
- **Claude Code 2.1.335 serves artifacts through an MCP server, `claude-artifacts`, in place of the built-in `Artifact` tool.** The binary was installed at 15:45 (+02:00) on 2026-12-03, and both running `claude` processes restarted on it at 15:46. The marshell lead session started on 2.1.333 on 2026-12-01 and had the built-in `Artifact` tool and no `mcp__` tools. After the restart it listed 7 `mcp__claude-artifacts__*` tools plus 34 deferred ones, and the harness said `Artifact` had been "replaced in this session by the tools of the MCP server 'claude-artifacts'".
- **The server comes from Claude Code itself:** `claude mcp get claude-artifacts`, run under 2.1.335 on 2026-12-03, answered "No MCP server named claude-artifacts", so no user, project or local config adds it.
- **`disabledMcpjsonServers` doesn't cover it,** because it isn't a `.mcp.json` server. The project's three servers (`webview`, `context7`, `microsoft-learn`) stayed absent from the lead. From 2.1.335 on, marshell's `CLAUDE.md` line "The lead loads none" no longer matches what the lead has; [sim 0018](../sim/0018-a-contract-test-pins-text-not-effect.md) attempt 1's prediction names only the three project servers. Not probed: whether roster agents with explicit tool lists also get it.

## The auto-compact window's value forms (2.1.336, probed 2026-12-04 by engine-scout, source: [notes](notes/claude-code/2026-12-04-auto-compact-window-parsing.md))
- **Settings files keep only an integer of at least 100000**, or `"auto"` in a `modelSettings` entry (not at the top level). Every other value is dropped silently, with no clamp and no warning, and the model falls back to the top-level `autoCompactWindow`: `"400k"`, `"0.4M"`, `"400000"` as a string, and the integer 400.
- **The env var `CLAUDE_CODE_AUTO_COMPACT_WINDOW` reads `k`/`m` suffixes** (`400k` and `0.4M` gave an effective window of 380000). A bare number is read as tokens, not thousands: `400` printed "reads as 400 tokens, so Claude Code treats it as the 100k minimum".
- As of Doofess/claude-setup@1406e48, `install.ps1`'s `ConvertTo-WindowTokens` and `statusbar.py`'s `_parse_window` read bare numbers under 1000 as thousands and accept string sizes in settings. Filed as Doofess/claude-setup#155 and #156 from PR #154's review.

## The auto-compact env var's spellings (2.1.336, probed 2026-12-04 by engine-scout, source: [notes](notes/claude-code/2026-12-04-auto-compact-window-parsing.md), follow-up table)
- **`CLAUDE_CODE_AUTO_COMPACT_WINDOW` takes digit groups, exponents and a leading `+`.** `400_000`, `400,000`, `400 000`, `+400000`, `4e5` and `400 k` all gave 400000, and `1e6` gave 1000000. Uppercase suffixes and surrounding spaces also work.
- **Junk after a number counts as a bare number.** `400abc` reads as 400 tokens, raised to 100000, with the warning.
- **Fractions round rather than truncate:** `100.0006k` gave 100001.
- **Some values are ignored, and the lookup falls back:** `0.5` and `auto` (with an "isn't a usable size" warning), and an empty string (with no warning).
- **Settings integers above 2^53-1 are dropped:** 9007199254740993 and 1e20 were dropped, and 9007199254740991 was kept.

## modelSettings key matching, null env values and Opus 5.5's window (2.1.336, probed 2026-12-04 by engine-scout, source: [notes](notes/claude-code/2026-12-04-auto-compact-window-parsing-2.md))
- **Both an entry's key and the running model are canonicalised before the lookup** (read: `mP`, observed): lowercased, `[1m]`/`[2m]` stripped anywhere in any case, then the model family is resolved inside the string. So `claude-opus-5-5[1m]`, `CLAUDE-OPUS-5-5`, `[1M]`, dated keys with any digits (fullwidth and 7 or 9 digits too), `-foo`, `my-claude-opus-5-5` and the alias `opus` all applied to `claude-opus-5-5`. `claude-opus-5-50`, `claude-opus-5` and `claude-opus-4-5` did not. An exact-key spelling wins over a canonicalised one (read).
- **A settings `env` value that is not a string is coerced to one.** `null` becomes `"null"` and `true` becomes `"true"`: both are ignored with the "isn't a usable size" warning. The number 150000 works like `"150000"`.
- **Opus 5.5's window is 400000 both unset and with `"auto"`** (probed with `--setting-sources project`, since the user's own settings carry an Opus 5.5 entry).
- **A longer model id in a key is another model, and ties go to the canonical key, then file order** (2.1.336, 2026-12-04, source: [notes](notes/claude-code/2026-12-04-auto-compact-window-parsing-3.md)). Observed: `claude-opus-5-5` did not apply to running `claude-opus-5`, nor `claude-opus-4-1` to `claude-opus-4` (the retired ids printed no window line, read as not applied), while the junk keys `claude-opus-5-5-1` and `-0` applied to `claude-opus-5-5`. For running `claude-opus-5-5[1m]`, a plain `claude-opus-5-5` entry beat `claude-opus-5-5[1m]` in both file orders. Otherwise the first matching entry in file order wins; a key spelling the running dated id exactly gets no preference. Read: the loader writes a key that is already its own canonical form over any variant. On 2026-12-04 claude-setup's row and bar were changed to reject a `-` plus one or two digits after the id (#171, #172 review), leaving the junk keys as a known limit.
- **Across settings sources, the higher-priority source's entry for a model wins whatever its spelling** (2.1.336, 2026-12-04, source: [notes](notes/claude-code/2026-12-04-auto-compact-window-parsing-4.md)). Observed with a project `.claude/settings.json` below a `--settings` flag file: lower `claude-opus-5-5` 300000 with higher `claude-opus-5-5[1m]` 200000 gave 200000, and a `my-claude-opus-5-5` / `claude-opus-5-5-20251101` pair gave the higher source's value both ways round. Read: `mPn` resolves each source's own winners by canonical model, then merges `{...e.byModel, ...r}`; a source with a top-level `autoCompactWindow` replaces the lower sources' per-model entries entirely (not probed).
- **A dot right after the major is a hyphen; any other tail and any left prefix still match** (2.1.336, 2026-12-04, source: [notes](notes/claude-code/2026-12-04-auto-compact-window-parsing-5.md), 27 probes plus the resolver read from the binary). Observed: `claude-sonnet-5.5` and `claude-sonnet-5.1` did not apply to running `claude-sonnet-5`, while `claude-opus-5.5` applied to `claude-opus-5-5`. `claude-opus-5-5.1`, `_5`, `-x`, `-latest`, `x`, `-v2`, `@date` and `[1m]` with a tail all applied. `xclaude-opus-5-5` and a 38-character prefix applied. Read: the model and every key go through `replace(/(claude-(?:[a-z]+-)?\d{1,2})\.(?=\d)/g, "$1-")`. Then an id anchored at the start with a clean trailer is read exactly; anything else matches by substring in a fixed family order (opus-5-5 before opus-5), with no right boundary. The minified names (`Zgr`, `lU`) may change between builds. On 2026-12-04 this was filed as claude-setup #173 (the bar) and an installer ticket for the row.
- As of Doofess/claude-setup@4007acb, `statusbar.py`'s `compact_window` canonicalised only the running model, and `install.ps1`'s row only each key, both case-sensitively in part. On 2026-12-04 the owner chose a contains-match with no aliases for both (key contains the model's id with no digit after it, an exact key wins, bare aliases a known limit): Doofess/claude-setup#166 and #168.

## Opus 5.6: nothing kept for Opus 5.5 carries over (2.1.357, probed 2026-12-23 by engine-scout, source: [notes](notes/claude-code/2026-12-23-opus-5-6-keys-and-claudeai-sync-floor-2.1.357.md))
- **The alias `opus` ran `claude-opus-5-6`** (observed; changelog 2.1.354). This supersedes, for the alias only, the 2.1.336 claim above that `opus` applied to `claude-opus-5-5`.
- **A `modelSettings` entry for `claude-opus-5-5` did not apply to Opus 5.6, with no warning**; the top-level `autoCompactWindow` applied instead. Entries keyed `claude-opus-5-6` and `opus` did apply (observed). Each new Opus needs its entry checked.
- **A top-level `effortLevel` in user settings was ignored for Opus 5.5 and 5.6, which ran at medium** (observed; the settings reference says the same). The same key passed with `--settings`, or inside a `modelSettings` entry, applied.
- **`syncClaudeAiSkills` and `syncClaudeAiPlugins` are documented from 2.1.275** (changelog; the settings reference says 2.1.273 for plugins). Binaries here prove only that 2.1.355 has them.
- **Two `modelSettings` entries that both apply to the running model merged key by key** (2.1.357, observed 2026-12-23 by engine-scout in a scratch `CLAUDE_CONFIG_DIR` with `--setting-sources user`, source: [notes](notes/claude-code/2026-12-23-model-settings-opus-and-exact-id-merge-2.1.357.md)): with an `opus` entry holding a 400,000 window and an effort level and an exact-id entry holding only an effort level, the session ran with the 400,000 window and the exact entry's effort, in either file order. With only the `opus` entry, both its values applied to Opus 5.6. Not shown: logged-in or interactive runs, and entries split across settings sources.

## Code review reads the session's cwd (2.1.336, 2026-12-04 by engine-scout, source: [notes](notes/claude-code/2026-12-04-code-review-reads-session-cwd.md))
- **The built-in `/code-review` (a forked skill) reads files only from the session's working directory.** A path argument changes what is reviewed, not where files are read from (observed). To read another worktree, the session itself must be in it: `EnterWorktree`, which also reloads that worktree's CLAUDE.md and settings, or a persisting Bash `cd`.
- **Given a PR URL, it never fetches or checks out the head** (read from the binary, not run end to end). It runs `gh pr diff` and uses the local files as context only when they already hold the diff's added lines. Doofess/claude-setup#152's design (2026-12-04) is based on this.

## Agent files and settings env, mid-session (2.1.336, probed 2026-12-04 by engine-scout, sources: [agent notes](notes/claude-code/2026-12-04-agent-file-edit-mid-session.md), [window notes](notes/claude-code/2026-12-04-auto-compact-window-parsing.md))
- **A running session reloads an edited `.claude/agents/<name>.md`.** The debug log showed "Detected skill change" about 1.5 s after the save. A spawn 15 s later used the new body. A spawn within about 1 s still used the old one. No restart is needed.
- **A settings `env` entry hides the shell's variable even when it is empty.** With the shell at `CLAUDE_CODE_AUTO_COMPACT_WINDOW=400000`, a settings env of `""` or `"abc"` made the engine use the top-level 300000. Empty is ignored silently; `"abc"` gets a warning.

## A mod's `ui.render` 30-second budget (read in 2.1.335 to 2.1.337, 2026-12-04 by engine-scout, source: [notes](notes/claude-code/2026-12-04-session-cards-ui-render-30s-skip.md))
- **What 30 s limits:** the `$` calls of one hook during one draw of one component, added together. The binary has `ui.render` at `opHoldMs:30000`. The hook's own code time has a separate 10 s limit.
- **What "skipped" covers:** that one draw. The mod stays loaded, and the message shows once per plugin and event.
- **Not new in 2.1.337:** 2.1.335 has the same limit. The session-cards message, "ui.render hook skipped: ran past its 30s budget", was seen 5 times by 2026-12-04, from 2.1.332 on. In 3 of them it was followed by "session-cards was unloaded: it crashed the hooks worker".
- **Cause unknown as of 2026-12-04.** One occurrence, at 22:45, overlapped 4 full suite runs with the CPU at 100%; the other four had no known load. A possible slow path is the mod's `promptTimes` (`register.tsx:795`, `:838` at Doofess/claude-setup@e29bed1). It grows with every prompt and is copied whole on each `UserMessage` draw. To settle it, check an interactive `--debug-file` log ("heartbeat verdict") and the size of `promptTimes` in a long session.

## Folder trust and subfolders (2.1.337, read from the binary and the docs on 2026-12-05 by engine-scout, no probe; source: [notes](notes/claude-code/2026-12-05-trust-dialog-subfolders.md))
- Trust is stored in `~/.claude.json` as `projects["<key>"].hasTrustDialogAccepted`. The start-up check walks up the ancestors, so outside a git repo, a trusted folder covers its subfolders (high confidence).
- Inside a git repo, the key is the repo root and the walk stops there, so a nested repo inside a trusted folder prompts again (high).
- The home folder's trust is per session and never saved (high).
- In an interactive session, neither `--agent` nor the permission mode skips the dialog; `-p` does (medium-high). `CLAUDE_CODE_IGNORE_PERSISTED_TRUST` or `--ignore-persisted-trust` ignores saved trust (high).
- Unverified (docs only): a subfolder's own `.claude/settings.json` allow rules may not apply on the parent's trust alone.

## Two sessions on one PC (2.1.348, 2026-12-16)
- Session-to-session messaging (ListAgents, SendMessage to another local session) needs no setting; names come from `--name` or `/rename`, else automatic; a message arrives labelled as another session (not the user), read between tool calls or starting a turn on an idle session. With `crossSessionInbound` unset, a bypass-mode receiver holds a message unless the sender also bypasses; `"accept"` delivers. Proven: ListAgents in a probe; the rest read from the binary. Two live bypass leads messaging each other is not yet proven. Note: `notes/claude-code/2026-12-16-two-lead-sessions-coordination.md`.
- A session started in a linked worktree with `worktree.baseRef: "head"` cuts its subagents' worktrees from that worktree's HEAD, created under the main checkout's `.claude/worktrees/`, locked (proven by probe). No session removes another's worktree at agent finish; a sweep removes clean ones older than `cleanupPeriodDays` (read).
- No per-project lock; auto-memory and `settings.local.json` are shared by every session of the project (read).
- Proven by live probe on 2.1.348 (2026-12-16, two `-p` sessions in dontAsk named `--name probe-a`/`probe-b`): a message and its reply arrive both ways, with or without `crossSessionInbound: "accept"`; an explicit `hold` on the receiver stops it and the sender is told "NOT delivered". The receiver sees a `cross-session-message` block with `from-name`, the sender's mode and a reply address (the sender's pipe), worded as another session, not the user. ListAgents shows the `--name` exactly, but no working directory or agent name. A message sent during a long tool call is read right after that call returns. Still read, not proven: a bypass receiver's default hold (binary offsets 111325164, 114512698, 114513085, 114513208), an idle session waking, and bypass-to-bypass delivery. Note: `notes/claude-code/2026-12-16-two-lead-sessions-coordination.md`.
- Proven 2026-12-16 (2.1.348, a `-p` probe): two `--settings` flags do not merge; the last replaces the earlier one whole. No env var sets `crossSessionInbound` (read); it comes only from user settings, `--settings` or managed settings, and a repo setting can only tighten it to `hold`.
- 2.1.349 (2026-12-16): the dark theme's 68 keys draw the same rgb as on 2.1.348 (observed, foreground and background); the theme-file format, keys and `/theme` labels unchanged (read). better-tui's pinned reference colours need no patch. Note: `notes/claude-code/2026-12-16-dark-table-2.1.349.md`.

## The user-message fill and orange text (2.1.351, 2026-12-17)
- Read: `userMessageBackground` appears in the binary only in a key list and as the fullscreen renderer's hover background; no paint code text says which colours draw inside it. Observed (light theme on #f6f5f3, `hi` then `/context`): with better-tui loaded, no grey user-message fill on screen; the mod's `UserMessage` tree replaces the engine's row, fill included. On 2.1.347 the typed slash-command echo chip still showed the engine's fill on dark. Not established either way: any `claude`-coloured text on the fill. Note: `notes/claude-code/2026-12-17-user-message-fill-text-colours-2.1.351.md`. Used for PR #387's review (#385).

## A plugin and the terminal font (2.1.352, 2026-12-18)
- Read: nothing runs at `claude plugin install` or a marketplace update (it copies the plugin, and npm runs with `--ignore-scripts`); the `Setup` hook fires only for `--init`, `--init-only` and `--maintenance`. A mod's `$.fs` takes absolute paths, and `$.process.run` starts a program (read, not probed). A plugin slash command can run a script from `${CLAUDE_PLUGIN_ROOT}`. Claude Code never sets the terminal font. Observed: a plugin holding an 8 MB .ttf passes `claude plugin validate --strict`. Note: `notes/claude-code/2026-12-18-plugin-bundle-nerd-font.md`.
- Windows side (platform-scout, 2026-12-18): a per-user font install (`%LOCALAPPDATA%\Microsoft\Windows\Fonts` plus an HKCU Fonts value) needs no admin (proven on the dev PC). A Windows Terminal fragment's `updates` reaches existing profile GUIDs only, never `profiles.defaults`, and loses to a user's own defaults font. VS Code takes `terminal.integrated.fontFamily`. JetBrains Mono Nerd Font Regular and Bold are 5.1 MB, shipped with `OFL.txt`. Live pickup without a restart is unknown. Note: `notes/windows/2026-12-18-plugin-nerd-font-windows.md`.
- Theme per session (read, 2.1.352, 2026-12-18): `theme: "auto"` follows the terminal (OSC 11, DEC mode 2031) between the built-in light and dark themes only; a custom theme's `base` has no auto value. `--settings '{"theme":...}'` sets one session's theme without writing the file (observed by the live-check skill on 2.1.348). A mod's `settings.read` hook may rewrite the merged settings (untested). `$.theme.set` is the desktop app's theme. Note: `notes/claude-code/2026-12-18-theme-auto-and-session-theme.md`.
- 2.1.352 (2026-12-18), dark table: drawn and measured, 63 of the 68 keys are unchanged. diffAdded rgb(24,76,25), diffAddedWord rgb(20,125,25), diffRemovedWord rgb(165,60,75), bashMessageBackgroundColor rgb(50,50,50) (now the same as userMessageBackground) and selectionBg rgb(25,76,127) are new. 2.1.350 and 2.1.351 still hold the old literals (read). Some 40 other colour literals changed, probably other themes, unmeasured. Note: `notes/claude-code/2026-12-18-dark-table-2.1.352.md`. better-tui follow-up: Doofess/claude-setup#398.
- The drawn theme (2.1.352, 2026-12-18), superseding the "theme per session" line above where it implied a mod could set it. Proven interactively by #396's builder and engine-scout: an interactive session fixes its drawn theme at startup, from the settings files and `--settings`, before plugins load. A mod's `settings.read` answer changes the merged settings, which `/config` shows, but not the drawing, and a settings file changed mid-session doesn't redraw either. A `-p` probe can't show the drawn theme. `$.config.set` refuses custom themes; its theme options are auto, dark, light and the daltonized and ANSI variants, and a built-in value writes the user's settings file. `$.theme.set` is for desktop and mobile clients ("isDrawn:false"). No session-only theme flag or env var exists. Built-in `auto` follows each Windows Terminal window: on light #f6f5f3 dim #5f5f5f at 5.86:1, on dark #0C0C0C dim #a8a8a8. Re-merge triggers: user, project, local and managed settings changes, and `reload-plugins` when a plugin's file content changed. Notes: `notes/claude-code/2026-12-18-settings-remerge-triggers.md`, `notes/claude-code/2026-12-18-theme-per-session-396.md`.
- The seasonal snow (2.1.357, 2026-12-23). A server feature flag, `tengu_mellow_spindle`, cached in `~/.claude.json` under `cachedGrowthBookFeatures`, draws falling snow in an interactive session, with `/snow to turn off` at the lower right. The value cached on the owner's PC that day: from 2026-12-22T18:00Z to 2026-12-30T17:00Z, 60 seconds, cleared by typing (read from the flag; the burst's length was not timed). Three live-check pictures in the fullscreen renderer showed it and one in the classic renderer did not. No setting, `claude` flag or environment variable for the snow itself was found, and where `/snow` keeps its state is unknown. `CLAUDE_CODE_DISABLE_FEATURE_FLAGS=1` in a session's settings `env` stops the cached flags being read (observed in print mode: 25 tools became 23, PowerShell among the lost), so it would change more of a demo than the snow; that it stops the snow is inferred, not pictured. The "You've got mail" line is another flag, `tengu_tingly_lemon`, until 2027-01-03. `contrast.mjs` reads the flakes as failing rows (1.62:1 on a light background). Note: `notes/claude-code/2026-12-23-seasonal-snow.md`.

## What a mod can animate, and where (2.1.357, probed 2026-12-23 by engine-scout, source: [notes](notes/claude-code/2026-12-23-animating-fable-xhigh-max.md))
- `StatusLine` draws only Box, Text and Link. A `Client` or a `Raster` there is refused ("Client in a StatusLine, which draws only Box, Text and Link") and the whole hook is skipped (observed). It moves only through a `$.clock.every` timer writing `$.state` that the draw reads: a full hook redraw per frame, at most 10 a second (read, the d.ts on `$.ui.invalidate`).
- `ToolUse` (an Agent row in the transcript) and `AgentRow` (the task list): a timer redraw works, a `Client` is drawn and its timer runs, and `$.ui.blit` on a `Raster` answers `{}` while the row is mounted (observed).
- `surface.isWindowFocused` and `surface.isMotionReduced` belong to a `Client` alone (read). In both row sites focus went false on `ESC[O` and true on `ESC[I` (observed). A hooks module, so the status bar, has no focus or reduced-motion reading; timers run on unfocused. (Superseded on 2026-12-24 for the hooks module's reading: see "What a mod's status line can know of a turn, a wait, reduced motion and focus" below. Timers do run on unfocused.)
- `$.clock.every` accepted 0 and 1 ms and threw on -1 (observed).
- The engine's own `/effort` picker: xhigh walks one lighter letter (`autoAccept` to `autoAcceptShimmer`) about every 112 ms, then rests 345 ms, about 0.89 s a cycle; max shifts 7 rainbow colours one letter per step at about 112 ms, about 0.79 s a cycle (observed from the output bytes). No animation of a model's name was seen.
- The cost of a status bar moved by a timer, on the owner's PC in normal use, an idle session, 60 s, three rounds, CPU of the session's whole process tree: still 0.33 s (0.6% of one core), every 250 ms 1.59 s (2.6%), every 125 ms 2.80 s (4.7%, from 1.8 to 3.3). No refused write, no ended interval. Windows Terminal's own paint cost and the agent rows' cost were not measured.

**The engine's own `/effort` picker, measured (2.1.357, Windows 11, 2026-12-23, later the same day).** Idle session with the unmodified plugin of `Doofess/better-tui@ee69c42`, the picker left open for 60 s, three runs each: still 0.20 s of CPU (0.3% of one core; 0.14, 0.30, 0.17), open on xhigh 0.75 s (1.3%; 0.69, 0.63, 0.94), open on max 1.10 s (1.8%; 0.77, 1.50, 1.03). Output in 60 s: 75 bytes still, about 15,100 on xhigh (about 360 writes), about 39,200 on max (about 535 writes). Above its own still baseline the picker costs about +0.55 s (xhigh) and +0.9 s (max) per 60 s, against +1.26 s at 250 ms and +2.47 s at 125 ms for a mod's timer-moved status bar measured in another session: inferred, the engine's own animation costs less per frame than a mod's whole `StatusLine` redraw. Note: [2026-12-23-animating-fable-xhigh-max.md](notes/claude-code/2026-12-23-animating-fable-xhigh-max.md), its dated picker section.

**What a timer-moved status bar costs at its cheapest, and why no part of it redraws alone (2.1.357, Windows 11, 2026-12-23, night).** Idle session, 60 s, three runs each, CPU of the whole process tree, as percent of one core:

| | still | 250 ms | 500 ms |
|---|---|---|---|
| A one-Text status line (the engine's floor) | 0.27% | 1.26% | 0.77% |
| better-tui's bar as at `Doofess/better-tui@4ea8336` | 0.38% | 2.05% | 1.00% |
| The same bar with its laid-out line kept between frames | | 1.61% | 1.09% |

- The floor is about 2.5 ms of CPU per redraw of a mod's status line, whatever it draws (observed). Keeping the laid-out line gave no clear saving: the plugin's layout was already cached (3 to 4 layouts against 180 to 360 redraws), so the engine's own redraw dominates (inferred). Differences under about 0.3 s per 60 s are inside the noise.
- A mod cannot redraw part of a `StatusLine`: the unit is the whole hook (observed). A function child in its tree ran on every hook run; a `derive` over an unchanged atom computed once; an async child reading its own atom made the drawing invalid ("returned a drawing that holds an object that is not plain data") on every tick. Another site (`PromptHint`) reading another atom was not re-run by the status line's atom.
- The engine writes only the changed cells to the terminal, about 70 bytes a frame (observed).
- No engine-run animation is reachable from a mod's Text (observed and read): `autoAccept-shimmer`, `rainbow-animated` and `rainbow` draw uncoloured; `autoAcceptShimmer`, `rainbow_red_shimmer` and `claudeShimmer` resolve as static colours; `TextProps` has no animation prop.
- Not settled: a turn running (all runs idle), 125 ms in this round, Windows Terminal's own paint.

Note: [2026-12-23-status-bar-redraw-cost.md](notes/claude-code/2026-12-23-status-bar-redraw-cost.md).

**What a mod's status line can know of a turn, a wait, reduced motion and focus (2.1.357, Windows 11, probed 2026-12-24 by engine-scout under a ConPTY harness, focus events synthesised as `ESC[O` and `ESC[I`).** It supersedes the 2026-12-23 line above that a hooks module has no focus or reduced-motion reading.

- **A turn.** `turn.start` and `turn.complete` with no `agentId` are the main conversation's; a subagent's carry one (observed). A normal end gives `turn.complete {reason:'answer'}`, Esc while streaming or in a tool `{reason:'aborted', isAborted:true}`, an API error `{reason:'error'}` (observed on a 404 at the first request alone). Esc at a permission prompt, a question or a plan ends as `reason:'answer'` after `classic.Interrupt {reason:'permission_denied'}` (observed).
- **`session.state`** is `busy`, `waiting` (with `waitingFor`) or `idle`. `busy` is not "a turn runs": it held 21 s after the main `turn.complete` while a background agent ran, and `/model`, `/context`, `/compact` and `/exit` go busy with no `turn.start`; a background shell alone reads `idle` (observed).
- **Waiting.** A permission prompt and a plan approval read `waiting`, `permission prompt`; `AskUserQuestion` and an MCP elicitation `waiting`, `input needed`; the `/model` dialog `waiting`, `dialog open`; each cleared when answered or cancelled (observed; a plan's approval and an elicitation's accept not tried). Under these dialogs the status line is not on screen and its hook is not called, even when an atom it reads is written (observed).
- **A blocking `PermissionRequest` hook** delayed a background agent's prompt: with the owner's Marshell user hook the agent's Bash sat 113 s with no dialog and the state `busy`, never `waiting`; a foreground prompt read `waiting` at once with the same hook (observed, one run; the cause inferred).
- **Reduced motion.** `$.settings.read({ key: 'prefersReducedMotion' })`, the `$.config.list()` row `reduceMotion` and a `Client`'s `surface.isMotionReduced` each followed the setting (observed). A change to the user settings file in mid-session raised `classic.ConfigChange {source:'user_settings'}` and both readings followed (observed, headless); a change in the `--settings` flag file is not picked up (observed). The `Client` value also counts the computer's own setting on macOS and GNOME (read: the d.ts and the binary's strings); no Windows lookup was found. Not tried: a `/config` toggle in the session.
- **Screen reader mode is not reduced motion**: with `CLAUDE_AX_SCREEN_READER=1`, `session.info().isScreenReader` is true while every reduced-motion reading stays false, and the mod's status line is still drawn (observed).
- **Focus.** `(await $.state.get({ plugin: 'engine', key: 'focus' })).value` is `'focused'`, `'blurred'` or `'unknown'`; a `get` inside the status line's draw subscribes it, so a focus change redrew the bar by itself; `on('state.set', { plugin: 'engine', key: 'focus' })` hears each change (observed). It starts `unknown` until the first focus event, and any key typed while blurred flips it to `focused` (observed).
- **The engine's own animations when blurred:** the running tool's dot stops blinking (1.7 changes a second to 0); the spinner keeps moving at about 5 changes a second (observed, one run).
- Not settled: focus events from a real window, API errors other than the 404, a Windows system reduce-motion fallback.

Note: [2026-12-24-motion-signals-for-a-mod.md](notes/claude-code/2026-12-24-motion-signals-for-a-mod.md).

- 2026-12-23, Claude Code 2.1.357 (probes by an `engine-scout` for the roster capability research): a language server starts on the first edit of a matching file or the first `LSP` call, also in an agent that lacks the `LSP` tool, and stops only at session end; diagnostics arrive after Edit and Write without an `LSP` call, but only when Bash is among the session's tools, which the 2026-11-29 and 2026-12-21 notes did not record; files under `.claude/worktrees/` are served from the session's root; an agent file has no language-server or plugin field; the built-in Claude Platform plugin (since 2.1.349) starts a docs MCP server in interactive sessions. Not re-proved on 2.1.357: one server per session shared by subagents (2.1.333, 2.1.345), and whether a subagent gets its own edit's diagnostics.

Note: [2026-12-23-roster-levers-and-lsp-memory-2.1.357.md](notes/claude-code/2026-12-23-roster-levers-and-lsp-memory-2.1.357.md).

## The prompt cache, as a mod sees it

Proven on Claude Code 2.1.357, Windows 11, 2026-12-24, on a subscription login within plan usage (inferred from the 1-hour default). Note: [2026-12-24-prompt-cache-lifetime-for-a-mod.md](notes/claude-code/2026-12-24-prompt-cache-lifetime-for-a-mod.md).

- **The engine hands it over.** `(await $.session.usage()).promptCache` is `{ ttl: '5m' | '1h', expiresAt?, isWarm, recacheTokens?, lastMissCauses? }` (d.ts 18048 to 18095, read; the values observed). It is absent before the main conversation's first response, and after `/clear` or a resume until the first response. `session.measure` carries the same object and can name `promptCache` in `changed`. The d.ts of 2.1.353 declares the type too (names matched, shapes not compared).
- **`expiresAt`** is the request's start plus the lifetime (observed). A main step, `$.model.fork` and `/compact`'s summary request move it; a subagent's step and `$.model.complete` do not (observed). Not probed: `/btw`, session titles, progress summaries, idle compaction. A mod sees only the new value, not which request moved it.
- **The lifetime.** `ttl` read `1h` by default and `5m` with `CLAUDE_CODE_PROMPT_CACHE_TTL=5m` (observed). The docs: 1 hour for the main conversation on a subscription within included usage, 5 minutes on usage credits, an API key or a cloud provider, with settings and environment variables overriding. Usage-credit and API-key behaviour was not seen.
- **No event at expiry** (observed): `isWarm` turns false, `expiresAt` keeps its past value, and no `session.measure` came at that moment. A mod that counts down needs its own timer.
- **After `/model`** the object still reads warm until the next response; **`/compact`** keeps it warm.
- A subagent's own cache is separate: `$.agent.list()[].lastRequest` gives `{ at, model, effort, cacheTtl }` (d.ts 539 to 570; observed `5m` for a Haiku subagent).

## Symbols the engine counts as two cells

Proven on Claude Code 2.1.357 (embedded Bun 1.5.0, read from the binary), Windows 11, 2026-12-24. Note: [2026-12-24-symbol-icon-cell-widths.md](notes/claude-code/2026-12-24-symbol-icon-cell-widths.md).

- **The count.** Of every symbol in the three sets of Doofess/better-tui#28, the engine counts two as two cells when it lays out a mod's Text: `☰` U+2630 and `☷` U+2637 (Unicode 16 made U+2630 to U+2637 East Asian Wide). Every other one counts as one. Bun 1.4.2's `stringWidth` agrees for these symbols.
- **Where the terminal draws one cell** (the inbox conhost and a headless xterm both count these two as one; observed under ConPTY, `fullscreen` and `default` renderers alike): one extra blank cell follows the symbol, and what follows sits at the column the engine counted, so `☰` plus one space plus a word shows two blanks. A background fill covers the blank. A row that alternates left no stale character. A `truncate-end` Text keeps its ellipsis at the same column and shows one letter fewer; a row wraps one cell earlier; a right-aligned piece stays where it was.
- **Not shown:** the bytes the engine writes (ConPTY re-renders them), so a terminal without ConPTY (macOS, Linux) is unobserved; the engine's own status line; a terminal that draws these two wide, which by inference shows no extra gap.

## Blank cells on the hint line (2.1.357, probed 2026-12-24 by engine-scout, source: [notes](notes/claude-code/2026-12-24-hint-line-blank-cells-2.1.357.md))

For a mod's rewrite of `PromptHint`'s `hint` and `tail` props, passed on through `next`, in an idle session under ConPTY, bytes read:

- **Every run of blanks is drawn as one space** in both props, and the engine lays out the squeezed text (observed). So are U+00A0, U+2007, U+2002, U+202F, U+2009, U+3000 and U+FEFF, alone, doubled or beside a space; leading blanks are lost. Where the squeeze happens was not found; the d.ts says `hint` is read "one space between parts" (read).
- **Unusable:** U+200B, U+2060, U+034F, U+3164, U+FFA0, U+180E, U+200D, U+200E and U+00AD are drawn as visible inverse text such as `<U+200B>`; an escape sequence in `hint` makes the engine skip the hook (observed).
- **U+2800, the blank braille pattern, is kept**, counted as one cell and cut like a letter (observed). How it looks in a font and what a screen reader says of it were not checked.
- **A hook's own `<Text>`**, returned in place of the engine's row, keeps two ordinary spaces and no-break spaces as written, and gives up the engine's live pills (observed).
- Not tried: a running turn.

**`/clear` empties a mod's `$.state` and raises no `session.start` (2.1.357 and 2.1.358, Windows 11, probed 2026-12-24 by engine-scout under a ConPTY harness; for Doofess/better-tui#45).**

- `/clear` empties every `$.state` value a plugin wrote; the hooks module, its module-level variables, its `on(...)` registrations and its `$.clock.every` timers survive (observed, both versions). The engine's own `engine`/`mode` value survives. No `state.set` announces the wipe.
- The events at `/clear`, in order (observed, three runs): `command.run {name:"clear"}`, `session.state busy`, `session.load`, `classic.SessionEnd {reason:"clear"}`, `session.end {reason:"clear"}`, `classic.SessionStart {source:"clear"}`, `session.append` three times, `session.state idle`. No `session.start`, `plugin.register` or `session.measure`. The values read empty by `classic.SessionStart`.
- `/reload-plugins` did not reload a plugin loaded with `--plugin-dir`: one "hooks module loaded" line per process, and its timer kept its phase (observed).
- Inferred, not tried: `/resume` and `/branch` empty the state the same way (the same `session.load` swap). Where in the binary the wipe happens was not found.
- What it does to better-tui as at `Doofess/better-tui@e8fde2b` (1.2.4): the status bar and the hint line's pieces are gone until the next turn's first model step or the plugin's minute tick; the bar an idle refill brings back lacks the effort; the `background` value is never set again, so the colours are those for `#0C0C0C` for the rest of the process (inferred for a background other than that one). The cards of later turns draw as before.

Note: [2026-12-24-clear-wipes-mod-state.md](notes/claude-code/2026-12-24-clear-wipes-mod-state.md).

**`/resume` and `/branch` empty a mod's `$.state` as `/clear` does; `/compact` keeps it (2.1.358, Windows 11, probed 2026-12-24 by engine-scout under a ConPTY harness, for Doofess/better-tui#45).**

- Both empty every value a plugin wrote and raise no `session.start`. Order for both: `session.load`, `classic.SessionEnd` and `session.end` (reason `resume`), then `classic.SessionStart`, with `source: "resume"` for `/resume` and `source: "fork"` for `/branch`. `/compact` (one run) keeps the state and raises `classic.SessionStart {source:"compact"}`.
- In a `classic.SessionStart` hook, a state read made before `await next(e)` can still show the old values; writes made after `await next(e)` stuck, on both commands.
- At that point `$.session.id()` and `usage()`'s start time and cost still belong to the session just left, even after `next(e)`. After `await next(e)` in a `session.load` hook they are the new session's.
- An interactive session started in a folder that is not trusted stops at "Trust this folder?", and hooks modules do not load until trust is accepted (seen in a scratchpad folder under the temp directory); a folder under a trusted parent (`C:\dev`) inherits the trust.

Note: [2026-12-24-resume-branch-mod-state.md](notes/claude-code/2026-12-24-resume-branch-mod-state.md).

**A `statusLine` setting’s `padding` and a mod’s status line (2.1.358, Windows 11, probed 2026-12-24 and 25 by engine-scout under a ConPTY of its own; note `shared/notes/claude-code/2026-12-25-statusline-padding-and-a-mods-row-2.1.358.md`).**

- A hook’s own `StatusLine` tree is not narrowed by the padding: its row is `columns` cells, the terminal’s width less 4 (two blank cells each side), at padding 0, 2 and 5 and at 80, 120 and 200 columns, and a line of exactly `columns` cells shows whole (observed).
- The padding insets only the engine’s own drawing of the command’s printed text, the tree from `next(e)`: padding 5 took 5 cells from each side of that row (observed). With a command that prints nothing, `text` is null.
- `(await $.settings.read({ key: 'statusLine' }))?.padding` gives the value inside the draw (observed).
- Not tried: a managed command, a running turn, macOS and Linux, a terminal under 80 columns.
