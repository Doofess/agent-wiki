# What refuses a builder's chained git command in an isolated agent worktree (Claude Code 2.1.332, 2026-11-30)

Follow-up 8 to [setup-review round 1 facts](2026-11-30-setup-review-r1-engine-facts-2.1.332.md). Method: **read** (binary text and code of `claude.exe`, `.claude/hooks/git_guard.py`). No live probe, see "Not tested".

## Answer
The engine's own worktree-isolation shell check, not `git_guard.py builder`. It parses every Bash or PowerShell command of an agent running with `isolation: worktree` (and of a session that entered a worktree) and refuses what it cannot show to stay inside the worktree.

## Exact message shape (binary, function `bn`)
`This agent is isolated in the worktree <worktree path>, but this command <reason>. Refusing to run it — a worktree-isolated agent's git operations must target its own worktree. <remedy>`

- A session says "This session" and "a worktree-isolated session's".
- Telemetry reason `command_redirect`; or `shared_git_state`, whose text ends "commands must not rewrite what its worktree shares with the user's own checkout, so this one is refused in every repository".
- The remedy for a command it cannot parse: `Split it into plain, separate commands and run them from <worktree path>.`

## Reasons that fit chains (strings in the binary)
- `names git more than once in a single command, which cannot be verified to stay inside the worktree`, remedy `Use one git invocation per command and run it from <worktree>.` The likeliest hit for two git calls joined by `&&`.
- `is too complex to verify that it stays inside the worktree` and `names git in a form too complex to verify ...`: the parse is not a plain command list (parse abort or error, loop, subshell, heredoc, concatenation) and the text names git.
- `changes directory to a location computed at runtime before running git` (`cd $var`, `cd $(...)`, a glob) and `changes directory to the shared checkout (<arg>) before running git`. A `cd` to a literal path that stays in the worktree is tracked, not refused, as far as the code reads.
- `points git at a directory computed at runtime (-C <x>)`, `redirects git to the shared checkout via -C / --git-dir / --work-tree / env -C`, `sets GIT_DIR or GIT_WORK_TREE ... to the shared checkout`, `runs git from above the shared checkout`.
- `runs <word> before a later git command, whose string payload can't be verified to leave the worktree alone`: a wrapper word ahead of a git command in the chain. Which words count I could not resolve; `echo` is not shown to be one, and in `git ... && echo` it comes after git anyway.
- Also: `assigns <X> and also sets it in front of a command, on a line that reads an assigned value and names git`, `re-assigns the exported <X>`, `has a word at or before git's subcommand that the shell fills in only when the command runs`, `has {} among the words right after git`, `spells its command as a glob`.

## Other engine refusals with similar wording (cwd, not chain)
- `Shell exec refused: working directory "<p>" could not be vouched for when the command was permission-checked ...`
- `The working-directory isolation context for this agent was lost ... Refusing to run it. Retry the command`
- `This command was blocked because its working directory is spelled in a form that cannot be safely resolved`
- `... is in a different worktree (...). Refusing to run it there` and `... resolved to the shared checkout (...)`

## Telling the engine's refusal from git_guard's
- git_guard's stderr always starts `Refused by git_guard (builder): <problem>.` then `Why: ...` (`.claude/hooks/git_guard.py`, lines 725-745). Its builder profile refuses pushes and gh writes, not chains.
- The engine's starts `This agent is isolated in the worktree ...` (or a `Shell exec refused` / `This command was blocked` line).
- The builders' paraphrase fits the engine. The first line of their quoted refusal settles it, and the `<reason>` after "but this command" says which shape tripped.

## Levers
None found. `worktree.bgIsolation` (`"worktree"` or `"none"`, env `CLAUDE_BG_ISOLATION`) governs only the Edit/Write block for background sessions in the main checkout. No agent frontmatter field and no setting I found touches this shell check (searched: `bgIsolation`, `CLAUDE_CODE_*WORKTREE*`, `command_redirect`, `shared_git_state`).
Practical fix: one plain git call per shell call, run from the worktree root, no `-C`, no `cd` to anything but a literal in-worktree path.

## Not tested
A live probe needs a scratch repository, and `git init` from a scout's shell is refused by `git_guard.py scout`; I did not route around it. The three shapes the builders named are therefore unconfirmed one by one. By the code: `git ... && echo ...` should pass; `cd <sub> && git ...` passes for a plain in-worktree path and is refused for a variable, glob, `..` out of the worktree, or a path that resolves to the shared checkout; two git calls in one command are refused.

Sure: high that it is the engine's check and on its reason strings; low on which exact shapes trip it.
