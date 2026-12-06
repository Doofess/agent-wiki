---
id: 0041
name: a stray PowerShell module cache lands in a worktree root, where staging everything commits it
opened: 2026-12-07
---

Evidence: `Microsoft/Windows/PowerShell/ModuleAnalysisCache` (4252 bytes) appeared at the root of builder worktree `agent-ae18c1a091a3470cc` (2026-12-06 23:17) and `agent-a1b0a2848e6366808` (2026-12-07 00:48, during a `python tests/run.py` run). The second builder committed it with `git add -A` (Doofess/claude-setup 53f694f, removed in 905dd19), and `tests/test_roster.py` caught the unowned `Microsoft/` entry. Running each test module alone did not recreate it. See [the 2026-12-07 page](../claude-setup/2026-12-07-grilling-in-chat.md).

Investigation (accepted by the user 2026-12-07): `platform-scout` is finding what writes it (Windows PowerShell 5.1's module analysis cache path, and when it follows the working directory). No attempt has been made yet; the fix is offered once the cause is known.
