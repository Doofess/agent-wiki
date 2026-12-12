---
id: 0059
name: a setup fix merged to main never reaches a running spec, because nothing merges main into its integration branch
opened: 2026-12-12
---

## Attempt 1 (2026-12-12, marshell)
- what:
  - `.claude/hooks/session-start.mjs`: on any branch but `main`, the SessionStart note compares `HEAD` with `origin/main` on the setup paths (`.claude/`, `AGENTS.md`, `CLAUDE.md`, `SCOPE.md`, `docs/agents/`). It lists the setup commits `main` has that the branch lacks and tells the lead to have its merger merge `origin/main`. When those commits touch hooks or `settings.json`, the note also says to start a new session afterwards.
  - The hook never fetches. `marshell-ship` runs `git fetch origin main` after every merge.
  - `merger.md` accepts `origin/main` as a fourth kind of branch: the message is `merge: main into <branch> for <PR numbers>`, there is no cargo clean, and on a conflict that isn't trivial it aborts and reports to the lead.
  - `CLAUDE.md` (Flow): the lead merges main as soon as the note shows it, before its next brief. After the live check or the end review, it asks the owner first.
  - Built by `setup-writer` on a `fix-` branch from `main`.
- why: PR Doofess/marshell#493 (SIM 0030 attempt 2, the merger's cargo clean) merged to `main` as `a964308f` on 2026-12-11. It shipped from another session. Spec #400's integration branch `current-directory-400` didn't merge `main` until `f2c82a88` on 2026-12-12. Agents load their files from the lead's worktree, so every merger in between ran the old `merger.md`. Drive C fell to 32 GB free, and low memory stopped two builders' test runs. A case pass (2026-12-12) found that a step inside `marshell-ship` alone would never reach a spec's lead in another session, which is how #493 was missed. Owner's rulings 24–29 of 2026-12-12 chose the SessionStart note.
- predicted: the next setup PR merged to `main` while a spec runs shows in that spec session's next SessionStart note, and the spec's integration branch merges `main` before its lead's next brief. The event that checks it is the next setup PR that merges while a spec is open.
- accepted: yes, by the owner, 2026-12-12 ("recommended on all", rulings 24–29, #400 session 9).
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@f2c82a88.
- observed: due at the next setup PR that merges to `main` while a spec runs.
- status: current

- 2026-12-12: the setup-writer's attempt 1 is built on `fix-setup-reaches-specs` at `9c3a7e92` (`pnpm test:claude` 3140 pass, 0 fail). Ruling 28 rested on a wrong fact: Claude Code's docs (checked by the writer with context7) say hooks in settings reload without a restart, and agent files are read at the next delegation, while `CLAUDE.md` stays in memory until `/clear`, `/compact` or a restart. Owner's ruling 49 (2026-12-12, as recommended) replaces 28: the note's new-session line fires when `CLAUDE.md`, `AGENTS.md` or `SCOPE.md` changed, saying to `/compact` or start a new session; not for hooks or `settings.json`.
