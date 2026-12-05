---
id: 0035
name: a demo in a fresh folder stops at the trust prompt, and the folder stays behind
opened: 2026-12-05
---

## Attempt 1 (2026-12-05, claude-setup)
- what: one standing scratch folder under `C:\dev`, at a literal path, trusted once by the owner. Before each check, the live-check skill empties it through one script that acts only on that path. The skill and `.claude/agents/live-checker.md` say checks use it and make no other folder under `C:\dev`. Doofess/claude-setup#224, skill-writer, after #223. engine-scout proves first whether trust covers subfolders.
- why: on 2026-12-05 the designer's live check made `C:\dev\lc-designer-project` and `C:\dev\lc-plain-project` to get past the trust prompt, and the owner had to approve removing them ([the designer run](../claude-setup/2026-12-04-designer-implement-spec.md), "After the merge").
- predicted: the next live check that needs a project folder shows no trust prompt and leaves no new folder under `C:\dev`.
- accepted: yes, by the user, 2026-12-05 ("Yes, one standing folder").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@60a4c14.
- observed: 2026-12-05, #224's live check held. `capture.ps1 -Project lc-designer -Agent designer` on 5bf57e9 started `@designer` in `C:\dev\livecheck-scratch\lc-designer` with no trust prompt and no step by the owner, since `C:\dev` was already saved as trusted and covered it. The only new folder under `C:\dev` was `livecheck-scratch`, and `empty_scratch.py` emptied it afterwards; about 23 s. Why `C:\dev\lc-*` prompted on 2026-12-05 under the same trusted parent is unknown (a `.git` in them would explain it; not checked). Still due: the next live check that needs a project folder.
- status: current
