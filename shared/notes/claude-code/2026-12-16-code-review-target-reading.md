# Built-in /code-review: how it reads its target (2.1.348, 2026-12-16)

Engine: 2.1.348 (`engine.ps1`). Related: SIM 0026, notes 2026-11-30-code-review-reads-only-diff and 2026-12-04-code-review-reads-session-cwd.

Method: **observed**. Scratch repo (one commit, no remote) under the scratchpad, `claude -p --model haiku --permission-mode dontAsk --allowedTools Read,Grep,Glob --disallowedTools Agent "/code-review high <target>"`, env stripped. The skill ran as a forked general-purpose subagent ("Skill code-review completed (forked execution)"); its first user message, in `<session>/subagents/agent-*.jsonl`, is the expanded skill text, quoted below. The binary holds the text as scattered string fragments (e.g. `Review target:` at byte offsets 112442730 and 112443824), so the probes, not the binary, give the full text.

## 1. PR URL or number: diff through gh, checkout is context only (observed)
Target `https://github.com/example/repo/pull/12` expands to `Review target: ...` plus: the PR's "own diff is this review's scope. Get the diff with ... `gh pr diff 12 -R example/repo`", which "replaces every `git diff` command" of Phase 0. Fallback only on a gh that lacks `pr diff`: `gh api repos/<o>/<r>/pulls/12 -H 'Accept: application/vnd.github.diff'`.
Checkout: "This checkout may be on another branch, or of another repository, and must stay as it is: before you lean on a file here for context, check that it already has the diff's added lines, and where it does not, judge from the diff alone and report nothing from that file."
So: diff from GitHub only; files from the cwd are read only where they already hold the diff's added lines (the model checks). Both, in that sense, with the diff as scope. A stale checkout means findings from the diff alone, which is SIM 0026's symptom; detaching the checkout at the head keeps the file reads available.
Failure differs by form (observed): a URL target that cannot be read ends with only "Could not read GitHub pull request <url>: `gh pr diff 12 -R example/repo` was refused or failed, so nothing was reviewed." A bare number (`1234`) instead falls back to reviewing the checked-out branch, with an opening sentence saying so ("This review is of the checked-out branch instead, which may not be that pull request"). Use the URL.
The URL form's gh call needs gh allowed in the session (dontAsk refused it in the probe; the lead's session is its own).

## 2. Path (or any non-PR) target: no path handling, it is read as a git ref (observed)
Targets `a.txt`, `C:/dev/agent-wiki` (an existing dir outside the repo), `C:\dev\agent-wiki`, `C:/dev/some-worktree` all got the same preamble: "If that target is a branch, tag, commit or range that is not checked out here, read it in place through git, from this directory, and leave this checkout as it is", then: fetch `<remote> <target> <default branch>` and `git rev-parse FETCH_HEAD` (or `git rev-parse <target>`); "Diff a branch against the remote's default branch ... `git diff <remote>/HEAD...<sha>`, or `<remote>/<default branch>` ... if that fails"; "Do not pick a base yourself or diff the two tips"; "A range keeps its own ends: fetch and resolve each one, and read from the later one"; for one commit `git show --first-parent <sha>`; read files with `git show <sha>:<path>` / `git grep -n <pattern> <sha> -- <path>` ("The file tools see the checked-out files, not the target"); "Do not copy the target to read or run it: no `git archive`, checkout, clone, worktree...".
Consequences: a path to another worktree is NOT read as a working tree; the preamble has no other-directory branch and tells the model to work through git of the session's cwd. A temp detached worktree path is therefore not a supported target. Docs (below) say a path such as `src/auth` limits the review to that path of the current branch; the code-path for that case was not seen in a probe (`a.txt` got the ref preamble, same as the others).
"This worktree's HEAD against origin/<base>": use a range or SHA target, not a path. `origin/main...<headRefOid>` (a range) is read in place through git at the later end: files via `git show <sha>:<path>`, so the checkout's branch does not matter, provided the commits exist locally (it fetches `<remote> <target>` if missing). A bare SHA diffs `<remote>/HEAD...<sha>`: the default branch, not the PR's base (wrong for a stacked PR). The range form with `origin/main...HEAD` was probed only as far as the preamble (the probe repo had no remote, so nothing resolved); a real range run with a diff was not observed (probes had no Bash).
No-target default (docs): "your branch's commits ahead of your `origin` remote's default branch, plus your uncommitted changes to tracked files"; from v2.1.347 on a Graphite or git-town stack it compares against the parent branch. Phase 0 text: `git diff origin/HEAD...HEAD`, then `git diff HEAD` for uncommitted changes.

## 3. Background and same turn (read, not observed interactively)
Docs, code-review-local: "In a terminal session, the review runs as a background subagent with its own context window ... The findings arrive in your conversation when the review completes." Foreground when: `-p` or the Agent SDK ("Claude Code waits for the review"), `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`, or "Run `/code-review` again while an earlier review is still in progress". Observed: in `-p` the Skill call returns the finished result in the same call (forked execution, foreground). Not probed: an interactive lead's Skill call (whether it returns at once with a later notification) and a Skill call beside Matt's code-review in one turn. Nothing in the text forbids two Skill calls in a turn; the docs mention stacking skills in one message for typed commands.

## 4. Args that set the base (read + observed)
- Effort word first (`low` .. `max`, `ultra`); typed level is remembered for later runs (notice "Reusing high effort, the level you typed last time"; binary).
- Flags: `--fix`, `--comment`, `--post` (ultra), `--max-findings <n|all|default>`, `--include-nits`, `--include-pre-existing` (docs).
- No `--base` flag exists in the docs. The base is the target's own: a PR's own diff, a range's two ends, or origin default branch for a bare ref/no target. `ultra <branch>` sets the base, but ultra is the cloud review: not for the lead.
- Without `ultra`, "everything left is the review target", even a second command name (docs).
- Binary also holds: root REVIEW.md is read from `refs/code-review/origin-head` (default branch as of last fetch), CLAUDE.md governs (Phase 0/Conventions text observed above).

## Probe note
Git Bash rewrote `/code-review` into `C:\Program Files\Git\code-review` on the first probe; the skill still ran on the model's reading. Later probes used `MSYS_NO_PATHCONV=1`.

## Not found / unknown
- A real diff run with Bash allowed (so a range target actually resolved and read via `git show`).
- Interactive background behaviour for a model-issued Skill call.
- Whether an in-repo directory path restricts scope as the docs claim (probe of `a.txt` gave the ref preamble).

Docs: https://code.claude.com/docs/en/code-review-local (docs and binary agree here as far as probed).
