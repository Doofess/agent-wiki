---
id: 0001
name: a bare skill name runs Claude Code's built-in, not the plugin's
opened: 2026-11-29
---

## Attempt 1 (2026-11-29)
- what: global rule in `global/CLAUDE.md`: inside Matt Pocock's skills, "code-review" means `/mattpocock-skills:code-review`. `pre-merge-review` keeps Claude Code's `/code-review high`.
- why: a probe plugin with its own `code-review` skill, beside Claude Code's, showed that a bare `Skill("code-review")` ran Claude Code's (2.1.332). Matt's `implement` and `implement-spec` call a bare "code-review", so his loop would silently get the wrong review. `skillOverrides` "off" hides only the built-in.
- predicted: Matt's loop runs his two-axis review (standards plus spec); merges still get Claude Code's correctness review.
- accepted: yes, by the user, 2026-11-29 ("Both, each where best").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@6173f7e (T1, #76).
- observed: 2026-12-01, held in marshell's #266 run ([the round's page](../marshell/2026-12-01-setup-review-round-1.md)). The end review ran as `mattpocock-skills:code-review` (Standards and Spec axes, in parallel). The pre-merge review ran Claude Code's `/code-review high` five times on PR #274. No bare `code-review` ran the wrong skill.
- status: current

## Attempt 2 (2026-11-30)
- what: the lead skill itself names Matt's review bare ("`tdd`, `code-review`, ..." in chief-of-staff's procedures). Write `mattpocock-skills:code-review` there (#103, skill-writer).
- why: setup-review round 2's Matt Pocock workflow fidelity factor. Attempt 1's rule covers names used inside his skills only, so a lead following its own skill's line would load the built-in review.
- predicted: setup-review round 3 finds no bare `code-review` meant as Matt's in the global rules, the lead skill or the roster.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 2's findings as in round 1).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@460929f.
- observed: 2026-11-30, held (found by the 2026-12-08 sweep). Setup-review round 3's Matt Pocock workflow fidelity factor confirmed no finding (3 raised, 3 refuted) and wrote that a bare `code-review` reaching the built-in "matches the global rule at global/CLAUDE.md:41, so there is no finding on it" (`%TEMP%\setup-review\setup-review-claude-setup-round-3-20261130-173300.md`, section 5). At Doofess/claude-setup@1a1111d, `skills/chief-of-staff/SKILL.md:43` names `mattpocock-skills:code-review`, and `git grep` finds no bare `code-review` meant as Matt's in `global/`, the lead skill or `.claude/agents/`.
- status: current

## Attempt 3 (2026-12-01, omnichannel-platform)
- what: the agent files and `CLAUDE.md` name Matt's skills with the plugin prefix: `mattpocock-skills:tdd` and `mattpocock-skills:diagnosing-bugs` in the builders' preloads (#254) and in `CLAUDE.md`'s "Bugs and failures" line and Agent skills block (#261); `environment.md` and `CLAUDE.md` say which `code-review` is which.
- why: matches the record: PR #239's round 1 confirmed a bare `code-review` still runs the built-in once Matt's plugin is on (engine facts), and grilling round 1 had Matt's `tdd`, `diagnosing-bugs` and `code-review` replace superpowers, so every file that preloads or names them would hit the same ambiguity.
- predicted: no omnichannel-platform agent file or instruction file names one of Matt's skills bare, and in the first implement-spec run under the roster the spec-branch review runs Matt's two-axis review. Checked by setup-review round 1 and that run's review step.
- accepted: the user, 2026-12-01 (grilling round 1: "Superpowers is removed ... Matt's `tdd`, `diagnosing-bugs` and `code-review` take over", the lead's recommended option).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #254 (e1ee2610, head; merge commit not on the page) and #261 (merged ca3bd06a).
- observed: 2026-12-04, the round-1 half held: omnichannel-platform's setup-review round 1 raised no bare Matt skill name in an agent or instruction file, and `CLAUDE.md:19` maps `code-review` to `/mattpocock-skills:code-review` (the round-1 report (OS temp, as [the round's page](../omnichannel-platform/2026-12-04-setup-review-round-1.md) cites it), L524). The implement-spec half is still due at the #279 run's review step.
- observed: 2026-12-04, the implement-spec half held (found by the 2026-12-08 sweep). The #279 run's spec-branch review called the Skill tool with `mattpocock-skills:code-review` on `s279-guards` (head 3c264b05), which spawned "Standards review of s279-guards" and "Spec review of s279-guards" (transcript `C--dev-omnichannel-platform--claude-worktrees-agent-rollout/6788147a-…`, subagents `agent-a1730cebd1a250d93` and `agent-a96e8511fceeeb3e0`). Spec #291's run did the same on `s291-context` at 25526c20 (session `7640f950-…`). Pre-merge reviews kept the built-in `code-review high`.
- status: current

---
