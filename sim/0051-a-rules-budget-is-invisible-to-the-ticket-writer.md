---
id: 0051
name: a size budget on the global rules is invisible to whoever files a ticket that grows them
opened: 2026-12-10
---

On 2026-12-10 Doofess/claude-setup#259, filed from a Marshell session, asked for a 161-byte line in `global/CLAUDE.md`, 125 bytes over `RULES_BUDGET` in `tests/test_global_rules.py`. The builder stopped, and the owner was asked twice (a shorter line, a deleted line, a dropped test anchor).

## Attempt 1 (2026-12-10, claude-setup)
- what: the `chief-of-staff` skill, where the lead changes a rule: before filing a ticket that grows `global/CLAUDE.md`, check the budget and name in the ticket what moves out. Doofess/claude-setup#277, skill-writer.
- why: the 2026-12-10 event above.
- predicted: the next ticket that grows `global/CLAUDE.md` names what moves out, and its builder does not stop on the budget.
- accepted: by the owner, 2026-12-10 (retro, "the recommended on all these points").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-10 retro of the #259/#250 session; Doofess/claude-setup#277.
- landed: 2026-12-10, `Doofess/claude-setup@ca2c1a6` (PR #280, four review rounds; rounds 1 to 3 fixed two stale manifest entries, an unguarded branch delete and a resume that could reach the base reset); `install.ps1` ran from main the same day.
- observed: due at the next ticket that grows `global/CLAUDE.md`, once #277 lands.
- status: current
