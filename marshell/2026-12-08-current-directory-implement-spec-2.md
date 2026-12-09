# 2026-12-08 current directory: the implement-spec run of #400, session 2

Continues [session 1](2026-12-08-current-directory-implement-spec.md). Source: the lead session of 2026-12-08 in the worktree `.claude/worktrees/current-directory-400`, and its handoff comment on Doofess/marshell#400 (2026-12-08, issuecomment-7531804120), which lists the frontier, the branches and heads, the notes for later briefs, the live-check list and the known-limits candidates.

## What landed (integration branch `current-directory-400`, as of `Doofess/marshell@cd3903d0`)
- #406, the dynamic row harness, merged as `252633f1` after review rounds 5 and 6.
  - A third core-builder fixed `agent_of_node`: it named a harness from any argument, including option values. It now names one only from node's script, past node's own options; underscore spellings count, as node reads them.
  - `docs/PLAN.md:165` dropped the typed-line claim.
- Research notes: bun and deno launch shapes (`080da621`), and file watching for auto-open (`cd3903d0`).

## Not landed at handoff
- **#408, harness hooks.** Review round 1 found a Critical: a hook-reported network `cwd` (ADR 0008's `\\wsl.localhost.evil\…`) was walked for `.git`, leaking NTLM credentials. It was fixed through `place_of`. Rounds 2 and 3 found the hook-name/watcher interplay flapping:
  - first the watcher cleared hook names every second;
  - then the "same program" rule compared the chain's deepest process.

  Round 3's fixes wait on the owner's answers.
- **#409, SSH tabs.** Round 1 found four Important findings, round 2 two more. The check for `Match exec` in ssh configs kept opening holes, the same shape as #406's typed-line parser, so the lead stopped patching and took the design to the owner. Recommended: show the destination as typed and never run `ssh -G`.

## The owner's rulings and decisions this session (2026-12-08; each recorded on its issue)
- WSL tabs keep "never the typed line"; a recognised harness inside WSL is a known limit (#400 ruling 4).
- Bun and deno get the script rule (#422; #400 ruling 5).
- #408:
  - the watcher names first, hooks are the fallback;
  - a hook's name holds while the same program is in front, with no status drop;
  - the reference note falls back to the launch folder.
- #409: a tab whose own program is ssh is an SSH tab; the system-wide ssh config is scanned too.
- New tickets in the spec:
  - #423, the WSL leftover shell and the hook-report generation;
  - #424, the consent count;
  - #425, no context ring or focus bar on rows and none in the top bar;
  - #426, the Changes strip shows commits ahead, the branch line goes, and CI checks are called "tests" in the frontend;
  - #431, History's Resume and approval cards open a hook's network `cwd`.
- Outside the spec:
  - #427, title case for every button and title, with small words lowercase: the owner's change to PLAN.md's sentence-case rule, its own slice;
  - #428, recognised harnesses get the side pane through one harness-free seam with two implementations, the supported three untouched: the owner's design, its own slice;
  - #429, research Antigravity's missing end hook;
  - #430, the code font shared by Changes and Files, with each view's size.

## The handoff's four questions, answered 2026-12-09 (from the main checkout, before session 3)
- #409: show the ssh destination as typed, never `ssh -G` or ssh configs; the folder-update lag is a known limit (#409 issuecomment-7547648179).
- #408: in WSL the three supported harnesses must be named with their mark and colour. Recognised ones may keep WSL's but never get Claude Code's name. The fix chosen: `WSLENV` carries `GROK_HOOK_EVENT` and `COPILOT_CLI`. Typed-`wsl` approval cards stay refused, since 6aa-2b (#238) replaces cards with notifications (#408 issuecomment-7547648720).
- Naming recognised harnesses inside WSL more broadly is research: #432.

## Lessons
- **The stop-and-ask rule fired twice more.** Each time, code that re-implements another program's text rules (ssh config tokenizing), or guesses from indirect signals (hook names vs the watcher), kept opening holes across rounds. Reading ground truth, or dropping the guess, was the cleaner way out, as with #406's typed line.
- **[SIM 0043](../sim/0043-agents-cut-work-short.md), observed 2026-12-08.** #408's first adapters-builder, at about 275k context, reported "Tests at the hook route: met" with Codex covered only in a supporting role. Review round 1 graded the gap Important before the merge, so attempt 1's prediction held for this case. The claim itself went unflagged by the builder.
- **Builders' contexts filled after one round each** (214k–338k on #408 and #409), so every fix round went to a fresh builder. Briefs that named the branch to fast-forward and the findings with path:line carried them.
- **A scout lost its worktree.** The bracketed-paste scout hit its 80-turn limit; when it was resumed, its worktree was gone, so its findings live only in a comment on #428.
- **The cleanup guard refused deleting `%TEMP%` folders,** even by literal path, after the owner asked. The owner ran `rm -rf` through `!`. Note: `!` runs Git Bash, not PowerShell.
