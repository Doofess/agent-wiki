# 2026-12-09 the DevOps manifest rule (#246)

Source: Doofess/claude-setup#246 (filed by the owner from a marshell lead session), the owner's decisions comment on it (2026-12-09), PR #247. Root cause and attempt: [SIM 0044](../sim/0044-a-features-lifecycle-lives-only-in-an-issue.md).

## The owner's decisions (2026-12-09)

The lead grilled six questions in chat, and the owner accepted every recommendation ("I'm with you on this"):

1. Land the rule now, with format-neutral wording ("an industry-standard format the project settles by research"), without waiting for marshell#436's research.
2. `global/CLAUDE.md` gets a short `## DevOps manifest` section that binds every session. The lead-only steps go in the skill.
3. The lead's steps go in a new `skills/chief-of-staff/devops-manifest.md`, not in `roster-routing.md`, because the rule covers projects without a roster too.
4. `pre-merge-review` adds a finding for a feature change that leaves its manifest entry unchanged, only where the project has a manifest. The builder side stays in each project's own roster files.
5. `GLOSSARY.md` gets the term "DevOps manifest" (written by the lead, as `NO_BUILDER` routes the glossary).
6. claude-setup's own manifest is a separate issue, filed after this lands.

## The build

- skill-writer built it on `devops-manifest-246`, at `f5c2e8d`. It made two calls of its own, both accepted by the lead:
  - moving the entries on at slice end is a criterion on the slice's last ticket, not a commit after the merge;
  - the owner's answer to a manifest offer is filed, dated, in the project's wiki folder, so the offer is not repeated.
- The merger merged it as `0459ff7` (no conflicts; mod suites 119 pass). PR #247 was opened 2026-12-09.

## The review: four rounds

- **Round 1** (`0459ff7`): 7 findings. The owner decided four of them on 2026-12-09:
  - the lead opens a manifest-only PR right after `to-spec`;
  - each entry goes with the change that needs it, so any builder edits its own feature's entry;
  - the project's CLAUDE.md or AGENTS.md names the manifest's path;
  - "shipped" means on main, not a health flag.

  The others were wording fixes. The lead fixed the glossary (`90ac5dc`, "every session reads it").
- **Round 2** (`a8528ba`): 10 findings. The owner decided:
  - only a change to what an entry records needs an entry update;
  - changed features are marked "being built" ahead of the slice;
  - a dropped slice's entries are moved back by another manifest-only PR;
  - no work is proposed on a "removed" feature.

  The manifest-only PR merges before the integration branch is cut.
- **Round 3** (`1259b17`): 5 defects fixed. Three open cases went to the follow-up issue Doofess/claude-setup#248.
- **Round 4** (`0552b23`): 8 nits, none a defect the PR introduced, all left to #248. Recorded clean.
- Merged 2026-12-09 as `Doofess/claude-setup@f5ac1b7` (squash) and installed from main on the desktop PC; every `-Check` row passed.
- Decision 6 filed as Doofess/claude-setup#250 (claude-setup's own manifest).
- Lesson, as SIM 0016 predicts: prose rules drew new findings every round, since each added clause opened another case. The round-3 cut ("only defects the PR introduces") is what ended the loop.
- While this ran, the marshell lead was reviewing PR #245 (installer, claude.ai sync keys) in its own session; this session left that PR to it.

## Follow-ups: #248 and PR #251

- On 2026-12-09 the lead grilled #248's eight questions; the owner took every recommendation (decisions comment on #248; [SIM 0044](../sim/0044-a-features-lifecycle-lives-only-in-an-issue.md) attempt 2). Item 4 revised the round-2 decision: a changed shipped feature keeps "shipped", with a "being changed by #N" pointer.
- A fresh skill-writer built it; PR #251 took four review rounds. Round 1 brought one more owner decision (the pointer joins the global rule's list: read spec #N first, propose nothing conflicting). Round 2 turned the offer's per-area tickets into a chain and cut the manifest PR's worktree from `origin/<default branch>`. Round 3 fixed three defects of its own fixes and filed four cases as Doofess/claude-setup#252. In round 4 the owner chose to merge and leave five wording nits to #252.
- Merged as `Doofess/claude-setup@e9652d9` and installed on the desktop PC; every `-Check` row passed. As of that commit `global/CLAUDE.md` is 4091 of its 4096-byte budget, so the next rule there needs a cut.

## PR #245 handed over

- On 2026-12-09 the marshell lead, closing its session, handed PR #245 to this session: the installer's claude.ai sync switches, and `disableClaudeAiConnectors` out of the template by the owner's ruling. The owner's rulings reached this session only through that session's message.
- This session ran round 5 at `34049a9`: no defect the PR introduced. Its nits went to Doofess/claude-setup#249 with the drift-check row. Merged as `Doofess/claude-setup@e22f769` and installed; every check passed.

## #252 and PR #253

- On 2026-12-09 the owner confirmed six grilled decisions on #252 (the decisions comment there):
  - one spec per manifest entry at a time; a clash goes to the owner at `to-spec`;
  - a removed feature comes back only through a spec;
  - every entry a spec touches carries its "#N", under one general global clause;
  - features decided without a slice ride in the next spec's manifest-only PR, or get their own;
  - the 4096-byte budget is kept by tightening `## DevOps manifest` only;
  - the five wording fixes.
- PR #253 took four review rounds:
  - Round 1 settled features riding along (no pointer, held by the open PR) and an ignored worktree folder.
  - Round 2 added the "Manifest:" title prefix and its search, "through a spec", fill pointers and a re-check before merging.
  - Round 3 fixed five defects of its own fixes and filed Doofess/claude-setup#254.
  - In round 4 the owner chose to merge.
- Merged as `Doofess/claude-setup@31fafea` and installed; every check passed. As of that commit `global/CLAUDE.md` is 4060 of 4096 bytes.
- The owner's ruling (2026-12-09): #254 waits (`ready-for-human`) until a project has a real manifest (marshell#436), so real use picks which of the reviewers' imagined cases matter. All three PRs took four rounds each, and every round found new edge cases in the prose (SIM 0016's pattern).
- Friction, 2026-12-09: in its first pass the #252 builder emptied `tests/test_global_rules.py` with a scripted `open()` and restored it from HEAD (SIM 0033's root cause, observed in claude-setup's skill-writer). Its round-3 grep was refused by git_guard for a `gh pr list` pattern (SIM 0007's known false refusal).

## Environment fixes offered (2026-12-09)

- After the three PRs, the lead offered fixes for SIM 0016 and SIM 0033. The owner accepted:
  - A1, a case pass before building a rule change (#255; SIM 0016 attempt 5);
  - B, the builders' Edit-or-Write line (#256; SIM 0033 attempt 4).

  Both are built on `agent-process-255` by two skill-writers in parallel.

## Declined offers

- A2: one full review round for prose-only PRs, then defect-only fixes (SIM 0016), offered 2026-12-09. The owner chose A1 alone.

## PR #257: the case pass and the Edit-or-Write line (2026-12-10)

- Two skill-writers built #255 (case pass) and #256 (Edit or Write) in parallel on `agent-process-255`; PR #257 took four review rounds.
  - Round 1 widened the Edit-or-Write line to the whole ticket loop, and made a spec's decisions reach its tickets.
  - Round 2 scoped the line to a file's text (generated files by their tool, deletes and renames by git), and moved the case pass before `to-spec`. It also added a manual paragraph, NotebookEdit, and SIM attempts.
  - Round 3 fixed untracked deletes and the SIM-attempt skips, and filed Doofess/claude-setup#258.
  - In round 4 (5 nits) the owner chose to merge.
- Merged as `Doofess/claude-setup@f4cbf9b` and installed; every check passed. #258 holds the merger's conflict edits, open cases in large work, and five wording nits.
- No builder in the #255 or #256 sessions edited a file by script, the first of the three sessions SIM 0033 attempt 4 waits for, though the line only landed with this PR. One whole-suite run had a timing flake in `CaptureScriptTest.test_a_kept_second_prompt_demo_keeps_its_turn_marker` (passed on rerun).

## 2026-12-10: the owner accepts a manifest for claude-setup
Offered by the lead after #259 landed (`Doofess/claude-setup@8dd9ede`). The owner accepted, with the lead's recommendations:
1. claude-setup gets a DevOps manifest.
2. One format pick serves claude-setup and marshell#436, filed under `shared/`.
3. Six tickets: one creates the file and writes its path and route (`skill-writer`), then one fill ticket per area (statusbar-dev, mod-dev, installer-dev, skill-writer, docs-writer), chained by "Blocked by"; the last carries the end-to-end check. #254 stays held until this manifest exists.
4. The format research starts now, beside marshell #400; the pick goes to the owner before any ticket is filed.

Correction, same day: the owner had already decided on 2026-12-09 that claude-setup gets its own manifest (Doofess/claude-setup#250); the lead missed it when offering. #250 is the parent; the format decisions are on it, and the six tickets are #261 (skill-writer: file, schema, test, path, route), then #262 to #266 (statusbar-dev, mod-dev, installer-dev, skill-writer, docs-writer), each blocked by the one before, on the integration branch `devops-manifest-250`.

Round 2 of decisions, same day (on #250): decided but unbuilt features (open `ready-for-agent` / `ready-for-human` issues) go in as planned, through #265, #266 and the top-ups #267 to #269; the test suite may need Python 3.11+ (`tomllib`) while `statusbar.py` keeps 3.10. **Pending:** on the next machine-checker run on the other PC, check its `python` is 3.11 or newer. The owner also accepted SIM 0033 attempt 5 (#270).

Landed 2026-12-10: claude-setup's manifest merged as `Doofess/claude-setup@cbfd397` (PR #272, two review rounds). Round 1 found the suite's Python 3.11 need unchecked by `-Check`; the owner raised the `Python version` row to 3.11 (decision 9 on #250). 181 entries (as of `cbfd397`); the top-ups #267 to #269 found nothing to add. `install.ps1` ran from main the same day. Still pending: the other PC's `python` must be 3.11+.
