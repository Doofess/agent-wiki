---
id: 0041
name: a stray PowerShell module cache lands in a worktree root, where staging everything commits it
opened: 2026-12-07
---

Evidence: `Microsoft/Windows/PowerShell/ModuleAnalysisCache` (4252 bytes) appeared at the root of builder worktree `agent-ae18c1a091a3470cc` (2026-12-06 23:17) and `agent-a1b0a2848e6366808` (2026-12-07 00:48, during a `python tests/run.py` run). The second builder committed it with `git add -A` (Doofess/claude-setup 53f694f, removed in 905dd19), and `tests/test_roster.py` caught the unowned `Microsoft/` entry. Running each test module alone did not recreate it. See [the 2026-12-07 page](../claude-setup/2026-12-07-grilling-in-chat.md).

Investigation (accepted by the user 2026-12-07): `platform-scout` is finding what writes it (Windows PowerShell 5.1's module analysis cache path, and when it follows the working directory). No attempt has been made yet; the fix is offered once the cause is known.

Finding (2026-12-07, platform-scout, [note](../shared/notes/windows/2026-12-07-ps51-module-analysis-cache-in-cwd.md)): Windows PowerShell 5.1 ignores LOCALAPPDATA for this cache; with USERPROFILE overridden in a child's environment it writes `<cwd>\Microsoft\Windows\PowerShell\ModuleAnalysisCache` (reproduced on this PC; an absolute `PSModuleAnalysisCachePath` moves it). The suspect, as of `Doofess/claude-setup@fdd0056`, is `tests/test_agent_hooks.py:2200` (`env = {"USERPROFILE": home}`), passed by `run_capture` (line 2111) to `powershell.exe` with the worktree root as cwd; not run, since `capture.ps1` opens a window. A lone module run probably missed it because the cache is written in the background and lost when the process exits first (a guess).
