# Hard barriers for agent guards on native Windows (Claude Code 2.1.336, 2026-12-04)

Scout: claude-code-guide (opus), briefed by omnichannel-platform's lead for [sim 0005](../../../sim/0005-text-guards-get-bypassed.md) attempt 12 part 2. Read-only, docs and changelog through 2.1.336 (2026-12-03). [doc] = quoted primary source, [inferred] = reasoned, [silent] = docs don't say.

## Sandbox
- [doc] code.claude.com/docs/en/sandboxing.md: "The sandbox runs on macOS, Linux, and WSL2. On native Windows, Claude Code runs commands unsandboxed." sandbox-environments.md for native Windows hosts: "A container or VM, or run the Bash sandbox inside WSL2".
- [doc] Feature request anthropics/claude-code#46740 (native Windows sandbox) closed by bot as not planned 2026-06-21, locked 2026-09-02, no staff comment.
- [doc] Where it runs it covers Bash, PowerShell and Monitor commands and their children; not Read/Edit/Write, MCP, hooks, LSP. "Sandboxed commands can still delete your working directory" (permission-modes.md).
- [doc] Subagents "run in the same process as the parent session and use the same sandbox configuration". No `sandbox`, `settings` or `env` agent frontmatter field. A separate session (`claude --agent`, `claude` in a worktree) reads its own working directory's settings [inferred from settings.md].
- [doc] Under a `bypassPermissions` lead, subagents run in bypass and their `permissionMode` is ignored (sub-agents.md). Deny rules block in every mode; allow rules do nothing in bypass.

## Per-agent GitHub token
- [doc] Tool-event hook payloads carry `agent_id` and `agent_type` inside a subagent (hooks.md).
- [doc/silent] No per-subagent env: settings `env` is session-wide; SubagentStart returns only `additionalContext`; `CLAUDE_ENV_FILE` only for SessionStart/Setup/CwdChanged/FileChanged and not for hooks run in PowerShell.
- [inferred] A role token works only for a separately launched session (`claude --agent <role>` with `GH_TOKEN` in its environment), never for in-process subagents of the lead.
- [doc] gh: `GH_TOKEN` "takes precedence over previously stored credentials" (cli.github.com/manual/gh_help_environment). [inferred] So it is a default, not a barrier: the stored write login stays reachable, and `git push` uses Git Credential Manager, not `GH_TOKEN`.
- [doc] Fine-grained PATs can be one-repo read-only (Contents, Pull requests, Issues, Actions, Metadata), but can't call the Checks API (docs.github.com, managing-your-personal-access-tokens). [anecdotal] `statusCheckRollup` fails with one (community discussion 111324), so `gh pr checks` may break for a read-only role.
- The merger pushes, so it can't hold a read-only credential.

## Other engine barriers
- [doc] `permissions.deny` holds in every mode and a PreToolUse allow can't override it. A Bash rule "isn't a security boundary around the program" (permissions.md): it matches text. PowerShell rules parse the AST, canonicalise aliases, and a command Claude Code can't fully check isn't auto-approved even in bypass.
- [doc] Agent frontmatter `tools`/`disallowedTools` removes a tool per agent; `Bash(git push *)` in `disallowedTools` removes the whole Bash tool.
- [doc] Built-in worktree-isolation checks refuse git aimed out of a worktree and can't be turned off; for PowerShell only the working-directory check applies (worktrees.md).
- [doc] `permissions.blockWritesOutsideWorkingDirectories` limits Write, Edit and NotebookEdit only, not shell commands.
- [doc, not re-checked] Managed settings (`allowManagedHooksOnly`, `allowManagedPermissionRulesOnly`, `disableBypassPermissionsMode`); the guide reports that without managed settings an installed mod "can approve a call that a `PreToolUse` hook blocked". Recheck before relying on it.

## Upshot for the guards (lead, 2026-12-04)
On native Windows, no engine-level hard barrier covers shell writes, deletes or gh writes per subagent. Hard barriers within reach: tool removal per agent, `permissions.deny` (session-wide, sturdier on PowerShell), GitHub branch protection, and outside the engine a separate Windows account, a VM/container, or Claude Code in WSL2 with the sandbox.
