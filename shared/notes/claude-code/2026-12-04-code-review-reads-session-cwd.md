# Built-in /code-review: which directory it reads (for claude-setup#152)

Engine: Claude Code 2.1.336 (`claude --version`), binary `C:\Users\Home Office\.local\bin\claude.exe`. Date: 2026-12-04.
Bundled skill text read at byte offsets 323226500..323290000 of the binary (function `Ni` builds the prompt, `Si` the PR-target paragraph, `Ei` the target parser). Search by `LC_ALL=C grep -a -b -o -F '<text>'` (fixed string: fast; `-E` with `.{N}` on the 378 MB binary takes minutes).

## Short answers

1. **The session's cwd.** The review is a forked skill (debug log: `SkillTool executing forked skill code-review with agent general-purpose`). Its git calls run with `useCwd:!0` and its subagent's cwd is the session's cwd. Nothing in the skill takes a "root to read from". [read + observed]
2. **A path target is only a scope hint; it does not change the root.** Recipe text: "If a PR number, branch name, or file path was passed as an argument, review that target instead." The reviewer still reads with its own tools from its cwd (plus any directory the permission layer lets it reach). Running the review from a worktree's cwd does read that worktree's files. [observed]
3. **A PR URL or number is not fetched or checked out.** The skill gets the diff with `gh pr diff <n> -R <owner>/<repo>` (fallback `gh api repos/<o>/<r>/pulls/<n> -H 'Accept: application/vnd.github.diff'`) and reads the local tree only where it already matches. [read]

## Evidence

### Q3, PR target (read)
`Si()` text, injected as "Review target" when the target is a PR number or URL (`Ci` regex `https?://<host>/<owner>/<repo>/pull/<n>`):

> That target is GitHub pull request <url>, and its own diff is this review's scope. Get the diff with this command, run alone ... `gh pr diff <n> -R <o>/<r>` ... It replaces every `git diff` command that the instructions below give for gathering the diff. This checkout may be on another branch, or of another repository, and must stay as it is: before you lean on a file here for context, check that it already has the diff's added lines, and where it does not, judge from the diff alone and report nothing from that file. ... Apply a fix only to a file that already has the diff's added lines, and list every other finding as skipped.

So: no fetch, no checkout, no worktree. A tree not at the head means reviewers get the diff only (no context reads), and `--fix` skips files lacking the added lines. This is why #149 detached the checkout: it is what makes the local tree usable context. If the diff command is refused or fails, with a URL target (`byUrl`) the review stops with "Could not read ...; so nothing was reviewed."; with a bare number and no `--fix` it falls back to the checked-out branch.

### Q1/Q2 probe (observed)
Scratch repo `R` (on `main`), branch `feature` (adds `calc.py` changes with marker `MARKER_FEATURE_TREE`), and `W = git worktree add --detach` at `feature`. Probe: `claude -p --model haiku --effort low --permission-mode dontAsk --allowedTools "Read,Grep,Glob,Bash(*it diff*),..." --disallowedTools Agent`, env stripped of `CLAUDECODE`, `CLAUDE_PID`, `CLAUDE_CODE_*`; prompt `/code-review high main...feature`.
- Started with cwd `R`: every Grep/Glob of the review agent had `path` = `...\R`; its transcript `cwd` = `...\R`. `git diff main...HEAD` was empty because R is on main (the reviewer said so).
- Started with cwd `W`: Read `W/calc.py`, Grep `path` = `W`, transcript `cwd` = `W`.
- Started with cwd `R`, `--add-dir W`, prompt `/code-review high <path of W>`: no skill-led git diff; the model read `W\calc.py` and `R\calc.py` and even `.git` files by absolute path. So a path target reads where the model chooses to look; only directories in the permission scope are reachable. (Low effort `/code-review low main...feature` was a diff-only pass: two `git diff` calls, no file reads.)
- A range target (`bt()` regex `^\S+\.\.\.?\S+$`) is diffed with `git diff --numstat` in the session cwd.
- Not probed: a real PR URL (needs a real PR, `gh` read only). Q3 rests on the text above.

### Cwd mechanics (read)
- Bash tool: after each command `CWo()` compares the shell's cwd to the original; if it is outside the allowed working directories (`kf(r,o)` fails) the cwd is reset and the output ends `Shell cwd was reset to <dir>` (`gJs`). A `cd` into a worktree inside the project (e.g. `.claude/worktrees/..`) persists, which matches the "Primary working directory" shift the lead saw. A worktree in the temp folder (outside project and `--add-dir`) is reset after each call. [read; the persistence inside the project is the issue author's own observation, not re-probed]
- `EnterWorktree` has a `path` input to enter an existing worktree. Description: "Creates an isolated worktree and switches the session into it". A path under `.claude/worktrees/` that version control lists is `allow`ed when "managed"; any other path returns `ask` ("Enter the worktree at ...? This moves the session's working directory and write access there, and loads project configuration (CLAUDE.md, settings) from that location."), which a headless/dontAsk session refuses. It "Must be one that the project's version control lists for the current repository". Cost: CLAUDE.md and settings now load from the worktree (at the PR head, not the integration branch). Already in a worktree session, a new one cannot be created ("Pass `path` to switch ... or use ExitWorktree"). `ExitWorktree` returns. [read]
- Subagent `cwd` override: the Agent tool's schema has `cwd` ("Absolute path to run the agent in ... Mutually exclusive with isolation: worktree") but the user-facing schema `rn` is built with `_r().omit({cwd:!0})`; I did not find which gate exposes it. Treat as unavailable to the lead until shown in the lead's own tool list. [read, unresolved]

## Consequences for the design in #152
- A separate worktree at `<headRefOid>` works only if the session's cwd is in it when `/code-review` runs (EnterWorktree with `path`, or a `cd` that persists), then back out. Passing the worktree as a path argument does not move the root.
- That moves the session's cwd, not just the review; it also changes where the lead's CLAUDE.md/settings load from (EnterWorktree) and where the Bash tool's later commands land. Place the worktree under `.claude/worktrees/` so EnterWorktree allows it without a prompt and Bash `cd` persists, and exit before step 5.
- No finding on "fetch the PR head": the review never does it; the lead must have the head commit locally (a fetch of `pull/<n>/head` on origin, finding 4's fork problem still applies).

## Unknown / not tried
- Real PR URL end to end; whether `Agent cwd` is reachable from the lead; Haiku at low effort was used, so a sonnet/opus review's tool choices may differ; `EnterWorktree path` itself was not run (read only).
- Probe leftovers: scratch repo and worktree under `...\scratchpad\cr-probe\` and transcripts under `~/.claude/projects/C--Users-Home-Office-AppData-Local-Temp-claude-s-479737295091-scratchpad-cr-probe-{R,W}`.
