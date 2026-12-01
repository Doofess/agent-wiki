# Worktree session: which settings.local.json, autoMemoryDirectory (engine 2.1.333, 2026-12-01)

- **observed**: a session with cwd in a worktree reads `<worktree>/.claude/settings.local.json` only, not the main checkout's. Debug log (worktree without the file): "Broken symlink or missing file ... wt\.claude\settings.local.json"; the watcher lists wt\.claude\settings.json and wt\.claude\settings.local.json.
- **observed** (scratch repo + worktree, `claude -p`, haiku asked to quote the memory dir from its system prompt):
  - main has autoMemoryDirectory=memmain, worktree has no local file: the worktree session got the DEFAULT `~/.claude/projects/<slug of the MAIN checkout path>/memory/`. memmain NOT applied. The default dir is therefore shared by main and its worktrees.
  - worktree has its own file (memwt): memwt applied.
  - main session: memmain applied.
- Consequence for #143/PR #146: without `.worktreeinclude` (or a per-worktree write), worktree sessions fall back to the default dir.
- **read**: binary strings only join `.claude/settings.local.json` to the project cwd; no common-dir lookup found (searched `settings\.local\.json`).
- Pitfall: a Windows path in JSON needs `\\` or `/`; a bad escape gives "Invalid or malformed JSON" and the file is skipped.
- NOT probed: whether `isolation: worktree` subagents use auto-memory (Agent disallowed in probes). Unknown.
