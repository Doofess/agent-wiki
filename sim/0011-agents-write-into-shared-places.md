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
- observed: held (2026-11-30 to 12-01): in PR #133's batch, four builders in parallel on one integration branch, no agent reported a lost or overwritten scratch file, and the lead's checkout stayed clean at every merge. Filled 2026-12-01.
- status: current

## Attempt 2 (2026-12-01, marshell)
- what: two shared places get a guard in every marshell session, the lead and general-purpose agents included. (a) The lead's checkout: discards of uncommitted work (`git checkout -- <path>` or `.`, `git restore` without `--staged`, and the like) are refused. (b) Machine-wide git config: `git config --global` and `--system` writes are refused; reads stay allowed. Tests for each. In the fix spec of marshell's setup-review round 1.
- why: marshell setup-review round 1 (Safety; [the round's page](../marshell/2026-12-01-setup-review-round-1.md)). The roster's git guard covers its own agents only; general-purpose agents work in the lead's checkout, where a worker once wiped the lead's uncommitted edits (the user's auto-memory, 2026-11). Global git config is shared by every repo on the PC, claude-setup and the wiki included.
- predicted: marshell's setup-review round 2 finds no plain discard or global config write that a session without a roster git guard can run, and the next spec's lead reports no lost uncommitted edit.
- accepted: yes, by the user, 2026-12-01 ("Refuse in every session", both).
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@df841296.
- observed: due at marshell's setup-review round 2.
- status: current

## Attempt 3 (2026-12-01, omnichannel-platform)
- what: omnichannel-platform's git guard always protects the main checkout from discards (reset --hard, checkout -- <path>, stash, clean and the like), besides the lead's current folder, for every session. Fix-pass group A on #251.
- why: omni-reviewer's review of #251 (2026-12-01): while the lead worked in the `agent-rollout` worktree, `git -C C:/dev/omnichannel-platform reset --hard`, `checkout -- AGENTS.md` and `stash` passed for the lead and built-in subagents. Matched: the main checkout is a shared place holding the owner's uncommitted work.
- predicted: omnichannel-platform's setup-review round 1 finds no discard that reaches the main checkout from any session.
- accepted: the user, 2026-12-01 ("Always protect it (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, spec #251's review fix pass (comment on #251, 2026-12-01), integration branch agent-rollout at ca3bd06a.
- observed: 2026-12-04, held by absence: round 1 raised no discard reaching the main checkout (L585 treats git discard verbs as protected); its recursive-delete gap (L582) lies outside the git verbs this attempt covers (the round-1 report (OS temp, as [the round's page](../omnichannel-platform/2026-12-04-setup-review-round-1.md) cites it)). Not probed directly.
- status: current


## Attempt 4 (2026-12-01, omnichannel-platform)
- what: two shared places get a guard. (a) Machine-wide slot locks for the local Supabase stack (`db:start`, `db:reset`, `test:db`, `test:api`) and the Android gate, in `scripts/lock/slot.mjs` (lock files in `%LOCALAPPDATA%\omni\locks` or `~/.cache/omni/locks`, dead holder by pid check, reentrant), one slot each (#259, narrowed in the fix pass). (b) Every roster agent keeps scratch files in its own per-ticket subfolder (#254).
- why: matches the record: the shared Postgres on 127.0.0.1:54322 and one Android gate are places that three to four parallel agents in their own worktrees would clobber, as attempt 1's shared scratchpad was. The page notes no record covered shared databases or ports before.
- predicted: in the first implement-spec batch, no run reports a db reset under another run's test, a lost scratch file, or a second Android gate on the same emulator; a waiting caller says what it waits for.
- accepted: the user, 2026-12-01 (grilling round 1: "machine-wide locks for the local Supabase stack ... and the Android gate, one slot each", the lead's recommended option).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #259 (merged dfc66bf6), #254 (e1ee2610, head), narrowed in fix-pass group A (merged a23a1a01).
- observed: partly (2026-12-01): in the live proof, `test-runner` waited on the supabase slot, then got it. The batch-wide events (no clobbered db, no lost scratch file) are due at the first slice's implement-spec run.
- status: current

## Attempt 5 (2026-12-01, marshell)
- what: one line in marshell's `ticket-loop` and `test-runner.md`: a copy of a checkout made for a path test gets its own `pnpm install --frozen-lockfile`, never a junction or link to another checkout's `node_modules`. Pinned by a contract test. Built in Doofess/marshell#276.
- why: on 2026-12-01, #269's builder (spec #266) copied its worktree to a path with a space and junctioned its own `node_modules` into the copy. `pnpm exec vitest` there ran pnpm's pre-run install through the junction and emptied the worktree's real `node_modules`. The builder reinstalled them ([the round's page](../marshell/2026-12-01-setup-review-round-1.md), Friction). It's a write through a shared place, the same root cause as the earlier attempts.
- predicted: no agent's report in the next marshell specs mentions a junctioned or linked `node_modules`, or an emptied one. Path-test copies run their own install, as the lead's test-runner runs for #266 did.
- accepted: yes, by the user, 2026-12-01 (friction offer after spec #266, "No node_modules junctions").
- provenance: marshell, lead, claude-opus-5-5, PR #274 merged as Doofess/marshell@d39a398b.
- observed: due at the next marshell spec that runs a path-dependent test from a copy.
- status: current

## Attempt 6 (2026-12-04, claude-setup)
- what: one line in claude-setup's `skills/chief-of-staff/SKILL.md` wiki rules: stage the pages you changed by name before each wiki commit. Doofess/claude-setup#214.
- why: on 2026-12-04 the marshell lead's `git add -A` in the wiki swept another session's untracked note (`shared/notes/claude-code/2026-12-04-auto-compact-window-parsing.md`) into its commit ([the slice page](../marshell/2026-12-04-slice-6aa-2-unread.md)). The wiki clone is a place several sessions write into.
- predicted: no lead wiki commit after the line lands holds a file its session didn't write.
- accepted: yes, by the user, 2026-12-04 ("Yes, by path").
- provenance: marshell session, lead, claude-opus-5-5, Doofess/claude-setup#214.
- observed: due at the first wiki commits after #214 lands.
- status: current

---
