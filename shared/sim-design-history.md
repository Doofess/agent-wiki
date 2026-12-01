# SIM design history: the paper and our implementation

How the agents' self-improvement memory follows arXiv 2611.18856, "Self-Improvement Memory Enables Continual Recursive Self-Improvement" (Yu et al., submitted 2026-11-13). History of the design, with dates. The procedure itself lives in the `chief-of-staff` skill (Doofess/claude-setup, `skills/chief-of-staff/`).

## What the paper specifies (read 2026-12-01 by a web-fetch agent; sections cited)

- **Unit:** one entry per root-cause hypothesis, holding an ordered list of attempts: m_i = (c_i, [(a_ij, o_ij, p_ij)]_j), the modification, its outcome and its provenance (§3.2, eq. 2). Example names: P5 "premature completion without execution verification", P8 "premature termination on feasible but suboptimal solutions in optimization tasks" (F.2).
- **New or existing:** the proposer decides by judgement, with no similarity model (D.1). "Each proposal cites an existing root cause or names a new one" (§3.2). D.2 says to start from an existing diagnosis when it explains the failure, and to open a new entry only when none does. Related causes stay separate, with no parent links (F.2: P5 and P8).
- **What is written:** only the selected change and its measured outcome, regressions and missed predictions included. Memory stays unchanged when nothing is accepted (§3.2). Predictions are "recorded before evaluation and checked afterward."
- **Schema:** one JSON file per run (D.3): `next_id`, `carried_from`, `aliases`, and `problems[]` with `id`, `name`, `opened_round` and `attempts[]` (`round`, `sample`, `accepted`, `backfilled`, `what`, `files`, `predicted`, `fixed`, `missed`, `passed`, `total`, `domain`).
- **Organisation:** a flat list keyed by root cause. The domain is a field on each attempt, not a grouping, and there is no index or hierarchy (D.3). The whole store carries into new domains and models (`carried_from`), which is the paper's headline transfer result.
- **Reading:** the proposer and selector get the complete store, "all entries without retrieval or truncation" (§3.2).
- **Merging:** entries with identical root-cause text merge without dropping their histories, with an alias map (P6 → P5) (§3.2, D.3).
- **Ablation:** full records beat problem-only memory (root causes without changes, outcomes or provenance) in all six cross-dataset settings (§4.2).
- Appendix C (C.1–C.4) covers the experiment setup (models, seeds, conditions, reporting), not the memory's design.

## Our implementation, 2026-11-29 to 2026-11-30 (as of Doofess/claude-setup@3a7845e)

- Matched the paper:
  - one markdown file per root cause, attempts newest last;
  - each attempt holds what, why, a prediction written before the change, observed, provenance and status;
  - the lead decides new versus existing by judgement, in the open;
  - nothing is deleted.
- Departed from the paper:
  - **Grouping:** records were grouped by project (`<project>/sim/`, `shared/sim/`). All 17 sat in `claude-setup/sim/`, though most concern the global layer every project runs, and the marshell lead was already citing them and adding attempts (sim 0008 attempt 4).
  - **Reading:** the lead read at most about 3 records found by grepping the index, which is close to the paper's weaker problem-only variant.
  - **Declined offers:** they were logged as attempts (sim 0007 attempt 3, sim 0016 attempt 2), with no outcome.
  - **Outcomes:** `observed` was filled mainly at retros; on 2026-12-01 about 20 of 40 attempts were still due.
  - **Merging:** there was no merge rule.
  - **Schema:** the 2026-11-29 overhaul page said the paper published no schema, which is wrong (D.3).

## The user's decisions (2026-12-01)

1. **One flat store:** `sim/NNNN-<slug>.md` at the wiki root, one record per root cause, for every project. The project is named in each attempt's provenance, and `index.md` has one SIM section. The user added: update the project-specific setups too.
2. **Read all:** the lead reads every record before offering an environment fix and at every retro. The option the user chose said to revisit this only if the store grows large; on 2026-12-01 it was 17 records, about 56 KB (about 14k tokens).
3. **Accepted attempts only:** a declined offer goes on the session's wiki page, not into a record.
4. **Observed at the predicted event:** each prediction names a checkable event, and the lead fills `observed` when it happens. Retros sweep what is still due.

The lead added a merge rule in the same spirit as the paper's: identical root causes become one record that keeps both histories, with an alias line in the index.

## What was done (2026-12-01)

- **The wiki move:** the 17 records moved from `claude-setup/sim/` to `sim/` with their numbers kept, and every link was rewritten (records, the claude-setup and marshell pages, the index). Sim 0007 attempt 3 and sim 0016 attempt 2 became pointers, and their offers moved to the "Declined offers" sections of [setup-review round 1](../claude-setup/2026-11-30-setup-review-round-1.md) and [plans and the roster](../claude-setup/2026-11-30-plans-and-the-roster.md).
- **The procedure:** chief-of-staff's SIM procedure is Doofess/claude-setup#135 (skill-writer).
- **The other projects:**
  - marshell's and omnichannel-platform's repos name no SIM path (checked 2026-12-01), so they needed no edit;
  - their lead sessions were told by message;
  - they get the skill change at their next install.

## Merged and installed (2026-12-01)

- **The procedure:** Doofess/claude-setup#135 merged as Doofess/claude-setup@329a30f (PR #137, four review rounds) and was installed. It lives in `skills/chief-of-staff/sim-records.md`, behind a pointer in `SKILL.md`. In it:
  - one flat `sim/`, read in full;
  - the paper's new-or-existing rule (D.2);
  - attempts hold accepted changes only, written on acceptance with the prediction from the offer;
  - a declined offer goes on the dated page for the work in hand, linked from its record. For a new root cause the record still opens, with no attempt (the user's decision at round 3);
  - `observed: due at <event>` until filled, with a sweep before named events (a grep in `SKILL.md`'s pointer) and the fill after;
  - a merge marks the newer record `merged_into` the older; both keep their numbers.
- **The wiki's own fields:** on 2026-12-01 the lead filled the 20 empty `observed` fields. Four were settled from evidence (0002 held, 0007 missed, 0010 held, 0011 held) and the rest marked due at their events (agent-wiki 11a5702).
- **What remains:** round 4's findings are #138. Three are regressions to fix soon:
  - the read trigger narrowed to the lead's own fix offers;
  - the template's `merged_into: 0000` line copies into new records;
  - the sweep covers only five events.
- **Lead lesson:** the wiki clone is shared by every project's lead session on a PC, so stage named files, never `git add -A`, or another session's half-done edit can ride along in your commit.

## #138 merged (2026-12-01)

- **What merged:** Doofess/claude-setup#138 merged as Doofess/claude-setup@0c20431 (PR #139, three review rounds) and was installed. It fixed #137's regressions:
  - the store is read before the lead changes or offers a change to any rule, hook, agent or skill, and at every retro;
  - the template's `merged_into` line is gone; the merge bullet names it as frontmatter;
  - due outcomes are swept at a session's first wiki read and at every retro, and each other one is filled right after its event;
  - records hold a `## Declined offers` section, and records 0007 and 0016 were moved to that shape (agent-wiki 2171b81).
- **What remains:** round 3's nits are #140 (ready-for-agent): the heading note that would be copied, naming the section in the declined-offer bullet, and marking a replaced attempt `revised`.

