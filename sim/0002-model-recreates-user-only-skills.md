---
id: 0002
name: the model works around user-only phase skills
opened: 2026-11-29
---

## Attempt 1 (2026-11-29)
- what: chief-of-staff copy, Procedures: Matt's `disable-model-invocation` skills (to-spec, to-tickets, implement-spec, retro, setup) are the user's to type. The lead prepares the context and cues the exact command. It never reads and follows their SKILL.md.
- why: on 2026-11-29 the lead followed to-spec and to-tickets by reading their files, with the user's go. T1 then found that the Skill tool refuses these skills and tells the model not to recreate them by other means (2.1.332). Matt designed them as human phase gates.
- predicted: no phase skill is run by the model; the user starts each phase on the lead's cue.
- accepted: yes, by the user, 2026-11-29 ("You type them, lead cues you").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@1662370 (T1, #76).
- observed: 2026-12-01, held: marshell's spec #266 ran as `/mattpocock-skills:implement-spec 266`, typed by the user. The lead ran no phase skill by other means ([the round's page](../marshell/2026-12-01-setup-review-round-1.md)).
- status: current

## Attempt 2 (2026-11-30)
- what: chief-of-staff's large-work procedure cues `/mattpocock-skills:grill-with-docs` (user-only) before `to-spec`, so grilling updates `GLOSSARY.md` and `docs/adr/`. One ticket for skill-writer on integration branch `setup-review-r1-nits`.
- why: setup-review round 1 (2026-11-30) found that the procedure starts at to-spec. The lead would grill with the bare `grilling` primitive, which leaves the glossary and ADRs alone, or, by calling grilling plus domain-modeling, rebuild grill-with-docs, which attempt 1 forbids.
- predicted: at the next large work (marshell's setup), the lead cues grill-with-docs, the user types it, and the glossary or an ADR changes during grilling. The lead never chains grilling and domain-modeling itself.
- accepted: yes, by the user, 2026-11-30 ("Cue grill-with-docs first").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798.
- observed: held (2026-11-30): marshell's rollout grilling ran as `/mattpocock-skills:grill-with-docs`, typed by the user, and wrote marshell's GLOSSARY.md (Doofess/marshell@fa596b28) ([marshell rollout](../marshell/2026-11-30-agent-workflow-rollout.md), Grilling round 1). Filled 2026-12-01.
- status: current
