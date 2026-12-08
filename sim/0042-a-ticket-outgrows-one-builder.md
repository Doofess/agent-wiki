---
id: 0042
name: a ticket outgrows one builder's context and turn budget
opened: 2026-12-08
---

## Attempt 1 (2026-12-08, marshell)
- what: one line in marshell's `CLAUDE.md`, Ticket routing (the lead's section): before cutting a ticket that deletes or renames across the code, the lead counts its footprint (`git grep -il <word>`). Over about 40 files it splits by sequence: the protocol change with its callers, then Rust by folder, then TypeScript, each blocked by the one before. The ticket lists its files, and a brief names prior art as `git show --stat` only, with a hunk opened only where the pattern is unclear. setup-writer, on a fix branch.
- why: on 2026-12-07 #360 (delete the Qwen Code adapter, 156 files, −7,918 lines) went to one `adapters-builder` (agent-a61f3e9ae67c9ef04). It was compacted at 11:25 and 11:46 and stopped at `maxTurns` 250 with an untested WIP commit `4bd6eef6`. A third of its largest tool results were hunks of #359's diff (`git show e638ab3c -- …`, about 120k characters), read because the brief said to follow #359 "for the shape". Routing had no size bound, and the rule that a non-additive protocol change fixes its TypeScript callers in the same ticket pulled both languages into one. See [the implement-spec page](../marshell/2026-12-07-harnesses-implement-spec.md) ("Big deletions outrun a builder's turn budget"). The user's preference for small agent tasks is in auto-memory.
- predicted: the next marshell ticket whose footprint passes 40 files is split before a builder takes it, and no builder of the split tickets is compacted or stops at its turn limit.
- accepted: yes, by the user, 2026-12-08 (retro items 1 and 3, "recommended").
- provenance: marshell, lead, claude-opus-5-5, base Doofess/marshell@9cb10a36.
- outcome (2026-12-08): merged as Doofess/marshell@091de7e8 (PR #390) after four pre-merge rounds. The rounds reshaped the line: as of that commit, the count is `git grep -il -e <spelling> -- crates src src-tauri scripts ':!src/generated'`, one `-e` per spelling of the whole identifier, and every split is additive (any new field or name first, callers by folder with Rust before TypeScript, the old one's removal last), each ticket green on its own. Uncovered cases went to #394.
- observed: due at the next marshell ticket with a footprint over 40 files.
- status: current
