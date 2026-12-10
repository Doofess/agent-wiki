# Agent worktree auto-removal and resume after removal (2.1.341, 2026-12-10)

Engine: 2.1.341 (`engine.ps1`), Windows. For Doofess/claude-setup#276 case 18.

## 1. When an `isolation: worktree` agent's worktree is removed

Rule, from five probes: the worktree is removed when the agent made no commit
past its start point and left no uncommitted or untracked file. Moving HEAD
back to an ancestor counts as unchanged. (observed, 2.1.341, 2026-12-10)

Scratch repo under the temp folder, `claude -p --model sonnet --permission-mode dontAsk`,
haiku/low probe agents, each doing one action; afterwards `git worktree list`
and the debug log (`Removed agent worktree at:` / `Agent worktree kept at:`).

| Variant | Action | Outcome |
|---|---|---|
| (a) | nothing (only Read) | removed |
| (b) | `git reset --hard HEAD~1` (an ancestor of the start commit) | removed |
| (b2) | `git reset --hard other` (a commit not in start's history) | KEPT (worktree HEAD b8dedba) |
| (c) | `git merge other --no-ff` (new merge commit) | KEPT (HEAD 5f95fa9) |
| (d) | Write one new untracked file | KEPT |
| (e) | `echo >> t.txt` (tracked, uncommitted) | KEPT |

So "HEAD differs from the start commit" is NOT the test (b removed with HEAD != start).
The test fits "commits reachable from HEAD but not from the start commit, plus
`git status` (tracked and untracked)". Which exact git commands the engine runs is
not read: the binary text is stripped to name lists. The names present are
`getAgentWorktreeChanges`, `removeAgentWorktree`, `hasWorktreeChanges`-style
helpers and the strings "unpushed commits", "uncommitted changes to tracked files"
(read, 2.1.341; no source, so this is inference from probes).
Removal also happens only after the agent's turn ends (log lines `Removed agent worktree`
came seconds after completion, sometimes after the next call started).

## 2. Resume through SendMessage after the worktree is gone

NOT refused. It runs in the lead's own checkout. (observed, 2.1.341, 2026-12-10)

Probe: `claude -p` main session called `probe-f` (Bash, isolation worktree; ran `pwd`
-> `/tmp/claude/.../worktree-probe/.claude/worktrees/agent-a46c2559839c30e2b`). Its
worktree was then `Removed` (debug log 18:22:42). `SendMessage` to its agent id returned
`{"success":true,"message":"Resuming agent a46c255","resumedAgentId":"a46c2559839c30e2b",...}`,
no error. The resumed agent then reported:
- `pwd` -> `C:/Users/Home Office/AppData/Local/Temp/claude/s/962014578898/scratchpad/worktree-probe` (the main repo root)
- `git rev-parse --show-toplevel` -> same
- `git branch --show-current` -> `main`

and noted the worktree dir was no longer a working directory. `git worktree list`
afterwards showed no new worktree for it. This matches the 2026-12-10 skill-writer
report. The wiki page `shared/claude-code-engine-facts.md` "Resuming an isolated agent"
(2.1.332, 2026-11-30: refused, never main checkout) is outdated on 2.1.341 for the
removed-worktree case.

Refusal strings exist in the binary for other cases (read, not probed):
"Cannot resume this agent: its worktree could not be examined (", "...could not be
verified (", "...could not be touched (", "Cannot resume this agent in the directory its
record names:", "git_worktree_resume_worktree_gone", `[worktree] resuming a session whose
worktree record was cleared (exited or scrubbed): running without isolation`,
"Your worktree ... no longer exists, so this session is working in the current directory
without worktree isolation." The last two are the --resume (session) path and read as
the same fallback: run without isolation in the current directory. Whether
`git_worktree_resume_worktree_gone` ever fires for a plain removed-as-unchanged agent
worktree was not seen: the probe resumed without refusal.

## Not found / unknown
- Exact git commands of the unchanged check (binary stripped).
- Resume after a removal that was NOT "unchanged" (forced remove, dir deleted by hand): not probed.
- Whether a resumed agent's later edits in the main checkout are fenced: not probed
  (it only ran read-only commands).

## Probe residue
Scratch repo `C:\Users\Home Office\AppData\Local\Temp\claude\s\962014578898\scratchpad\worktree-probe`
(plus two debug logs beside it); nothing in any repo, `~/.claude.json` or settings.
