---
id: 0010
name: read-only scouts can't build the fixtures a probe needs
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: #95 item 5. `git_guard.py scout` allows, for the scout profile only, `git init` and git writes inside a repo created that way, under the session's scratch or temp folder only, never in a claude-setup checkout, a worktree or the wiki clone. CLAUDE.md's scout rows and the scouts' files say so.
- why: on 2026-11-30 engine-scout could not probe the engine's worktree-isolation shell check, because the guard refused `git init` in a scratch folder. Its finding rests on reading the binary only (`shared/notes/claude-code/2026-11-30-isolated-worktree-shell-check-2.1.332.md`).
- predicted: the next scout question that needs a scratch repo comes back with an observed probe, not a binary read, and no scout writes to the repo, a worktree or the wiki outside its notes folder. setup-review round 2's safety factor finds no way to use the allowance on the real checkout with an honest command.
- accepted: yes, by the user, 2026-11-30 ("Allow git init in scratch only").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798. Builder: skill-writer on #95.
- observed: held (2026-11-30): engine-scout's resume probe built and used a scratch repo under the temp folder, reported an observed `pwd`, and wrote nothing in the repo or the wiki but its notes (engine facts, "Resuming an isolated agent"). Filled 2026-12-01.
- status: current

## Attempt 2 (2026-12-01, marshell)
- what: a sanctioned way for marshell's `marshell-reviewer` (git guard role `reviewer`, an allowlist of git reads) to build a scratch repo for a probe. Either a fixture helper in the hook tests' shared code, or `git init`/`add`/`commit` allowed for the reviewer only inside a folder under the system temp folder, with the reason beside the rule. Its file names the way and forbids running git through another program. Built in Doofess/marshell#276.
- why: on 2026-12-01, reviewing spec #266's #272 (PR #274), `marshell-reviewer`'s probe script ran `git init` and `git commit` through node in its scratchpad to build a test repo. Its guard refuses those commands from the shell. When the guard refused a direct `git init`, it stopped and left a finding unrun ([the round's page](../marshell/2026-12-01-setup-review-round-1.md), Friction). It's the same root cause as attempt 1, for a read-only reviewer.
- predicted: in the next spec with a high-risk ticket, the reviewer builds any probe repo it needs the sanctioned way. Its reports show no git run through node or another program, and no finding left unrun for want of a repo.
- accepted: yes, by the user, 2026-12-01 (friction offer after spec #266, "Reviewer probe repos").
- provenance: marshell, lead, claude-opus-5-5, PR #274 merged as Doofess/marshell@d39a398b.
- observed: not tested (2026-12-04, spec #284, merged as Doofess/marshell@da52e96a): none of the seven `marshell-reviewer` sessions needed a probe repo. Their transcripts hold no `git init`, and the one `execSync("git ...")` match was a reviewer reading `scripts/check-generated` text, not running it. Due again at the next marshell spec with a high-risk ticket.
- status: current

## Attempt 3 (2026-12-04, marshell)
- what: marshell's `notes-guard.mjs` also lets the scout's file tools write in a scratch folder under the OS temp folder that is in no git checkout; never the repo, a worktree or the wiki clone. `scout.md`'s Sources and Guards lines agree. Doofess/marshell#295, setup-writer.
- why: on 2026-12-04 the Copilot scout (spec #284, branch `research-copilot-error-order`, note `docs/research/2026-12-04-copilot-error-order.md`) needed three probe files. `scout.md:38` put them in the brief's scratch folder, but the notes guard refused Write there, Claude Code's isolation check refused the heredoc, and the scout git guard refused `./run.sh`. The scout wrote them with `node -e "fs.writeFileSync(...)"`, around the notes guard (retro of subagent `a3f6c7650b03574b6`). Same root cause as attempt 1, for marshell's scout, which never got attempt 1's fix.
- predicted: the next marshell scout whose probe needs files writes them with Write or Edit in its scratch folder. Its transcript holds no file write through `node -e` or another program, and no notes-guard refusal for a scratch path.
- accepted: yes, by the user, 2026-12-04 (retro on the Copilot scout, "1 Scratch writes"). Declined the same day: a positive rewrite of "never route around it" and a pitfall line on GitHub paths tripping the isolation check (see [the slice page](../marshell/2026-12-04-slice-6aa-2-unread.md), Retro).
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@da52e96a, issue #295.
- observed: 2026-12-06, partly held (found by the 2026-12-08 sweep). The first such scout, "Copilot/Qwen live info" (`C--dev-Airport/5357f2eb` subagent `agent-a323bca11d7ce9d23`), built its probe in `%TEMP%\marshell-scout\copilot-qwen-live` with Write and met no notes-guard refusal, but also wrote a file by shell heredoc. That evening, two scouts of the #353 run were refused by the notes guard for probe files under the session scratchpad, since the guard allows only `%TEMP%\marshell-scout`: "harness footer" (`agent-ad4f9cd56964c8d29`) and "mod loading" (`agent-a58cafc29f572c594`, which moved to `%TEMP%\marshell-scout\mod`). A new gap: a brief that points a scout at the session scratchpad sends it where the guard refuses.
- status: current
