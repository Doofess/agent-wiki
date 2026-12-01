---
id: 0011
name: parallel agents write into places they share, and clobber each other
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: #94 items 14 and 15. (a) Every roster agent keeps its scratch files under `<scratchpad>/<ticket or job>/`, by full long path. (b) The live-checker's Playwright server writes its output to a folder outside every checkout (`--output-dir`), pinned by `tests/test_roster.py`.
- why: on 2026-11-30, with four agents running at once:
  - Another agent's run emptied #91's builder's timing file in the shared scratchpad. The builder moved its files to `i91/`.
  - The live-checker's browser saved screenshots only inside the repo, so it wrote `.playwright-mcp/` into the lead's checkout, where a merger was working, and then deleted it.
  - The setup-review round 1 integrity check had also seen `__pycache__` changes in the checkout from agents running tests there.
- predicted: in the next batch with three or more agents, no agent reports a lost or overwritten scratch file, and the lead's checkout shows no untracked or ignored file a live check left behind.
- accepted: yes, by the user, 2026-11-30 ("Per-ticket subfolder"; "Temp output folder").
- provenance: claude-setup, lead, claude-opus-5-5; integration branch `setup-review-r1-nits` at af32917. Builder: skill-writer on #94.
- observed:
- status: current
