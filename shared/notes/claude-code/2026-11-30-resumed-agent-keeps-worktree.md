# A finished isolated subagent resumed by SendMessage: worktree kept, refused when gone

Engine 2.1.332, 2026-11-30. For Doofess/claude-setup#129. Binary: `C:\Users\Home Office\.local\bin\claude.exe`.

## Answer
1. **Observed:** a finished `isolation: worktree` agent resumed with SendMessage runs again in the same worktree
   (same `pwd`), as long as the folder exists.
2. **Observed:** if the worktree folder is gone, the resume is refused. The lead gets, verbatim: `Agent "<id>" is stopped
   (completed) and could not be resumed: This agent cannot be resumed: its worktree no longer exists, and the fallback
   directory is not covered by the session's isolation fences.` The agent does not run in the main checkout.
3. **Read, not probed:** the refusal is for a lead session that is not itself in a worktree. If the session's own cwd is in a
   worktree and the agent's recorded cwd lies inside the session's fences, the engine instead logs "Resumed worktree X ...;
   falling back to <dir> under the session worktree's fences" and resumes there.
4. **Read, not probed:** a worktree the engine cleaned up itself (an agent that made no changes; flagged
   `worktreeCleanlyRemoved` in the agent's metadata) is not refused: the binding check is skipped and the agent resumes
   with no worktree. So a builder that changed nothing may resume in the plain cwd. A builder with commits or changes
   keeps its worktree, so this does not hit builders that did work.

## Evidence
- Probe (scratch repo under the temp folder, `claude -p --model sonnet --permission-mode dontAsk`, agent `wt-probe`,
  `isolation: worktree`, Haiku): spawn "first" (made `note.txt`), pwd
  `.../repo/.claude/worktrees/agent-a943ef9f020d3dbb3`. A resume told to run `pwd` again: same path, and the
  subagent transcript shows a fresh Bash `pwd && ls` call per resume (an earlier resume with a vague message ran no tool,
  so tell the builder to run commands).
- Second probe: spawn, resume (same pwd `.../agent-a63e97dc367c4833d`, `ls` shows `a.txt note.txt`), then the lead ran
  the worktree-remove command on that folder, then resume: the refusal text above.
- Binary (`rg -a`): in `resumeAgentBackground` the stored `worktreePath` (agent metadata, `R.worktreePath`) is stat-ed
  (`no longer exists` -> `Ct(...)`), verified by `nOe(...)` (`[worktree] refusing to resume parked agent into ...`),
  touched with `utimes`, and used as the resume cwd (`hn=R.cwd...:nt`). Strings: `git_worktree_resume_worktree_gone`,
  `git_worktree_resume_binding_missing` ("is not recorded for this isolated agent"). Shell side: "This agent is isolated
  in the worktree X, but its working directory ... no longer exists ... Refusing to run there".

## Unknown
- Resume from a session that itself sits in a worktree (path 3) was read, not run.
- Whether the engine's own cleanup of an unchanged worktree matches path 4 exactly: read only.
- Cleanup was done: probe repo and its project folder removed.
