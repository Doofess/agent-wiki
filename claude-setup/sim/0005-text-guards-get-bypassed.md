---
id: 0005
name: text guards that parse arbitrary shell commands get bypassed round after round
opened: 2026-11-29
---

## Attempt 1 (2026-11-29)
- what: the guards' promise is written in CLAUDE.md's Guards section. They catch honest mistakes and plausible wrong commands, including the obvious workaround after a refusal; they are not a security boundary. GitHub branch protection on main is the hard barrier (PRs only, no force-push, no deletion, admins included).
- why: pre-merge review rounds 1 and 2 on claude-setup#80 each found new ways past `demo_guard.py` and `git_guard.py` (4 important each). A guard that reads command text can always be phrased around.
- predicted: reviews stop reporting crafted bypasses, and main can't be changed outside a PR whatever an agent types.
- accepted: yes, by the user, 2026-11-29 ("Mistakes + GitHub protection").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@8511a48. Branch protection set through the API.
- observed (2026-11-29, round 3): partly. 5 of round 3's 6 important findings were still inside the promise, plausible mistakes such as a `$token` that is empty in a new shell, or stopping the demo's parent Windows Terminal. One (regex alternation) fell outside it. demo_guard still tries to understand arbitrary PowerShell pipelines.
- status: revised

## Attempt 2 (2026-11-29)
- what: structural allowlists instead of parsing.
  - demo_guard: demos are stopped only through `.claude/skills/live-check/stop-demo.ps1 -Token <literal>`, which selects the one demo by its exact token and never touches Windows Terminal. Every other process-stop verb is refused, for every agent that preloads live-check.
  - the repo guard: builders and the merger may run only read verbs on gh. The merger's main-moving cases (rebase onto main, checkout of the previous branch, filter-branch) are refused.
- why: attempt 1's observed result. Parsing arbitrary pipelines leaves an open-ended surface; an allowlist of one safe command doesn't.
- predicted: round 4 finds no in-scope bypass of demo_guard. Any remaining repo-guard findings are narrow spellings, not new classes.
- accepted: yes, by the user, 2026-11-29 ("Structural fix, then round 4").
- provenance: claude-setup, lead, claude-opus-5-5; the fixers on PR #80, round-3 fixes.
- observed (2026-11-29, round 4 on head 827058b): held. No demo_guard bypass was found. Its one finding was usability: the stop script was refused by absolute path. The repo guard got two narrow findings, as predicted: an argument ending in `/gh` hid a gh write, and `symbolic-ref HEAD refs/heads/main` reached local main. Round 4's important findings were otherwise ordinary bugs: stderr warnings misread as wiki changes, and stop-demo throwing when the demo had already exited.
- status: current
