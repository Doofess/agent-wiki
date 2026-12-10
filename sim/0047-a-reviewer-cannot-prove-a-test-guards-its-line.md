---
id: 0047
name: a reviewer has no sanctioned way to prove a test guards its line
opened: 2026-12-10
---

On 2026-12-10 ([session 7](../marshell/2026-12-10-current-directory-implement-spec-7.md)), `marshell-reviewer` re-reviewed #459's fix round. To check that each new test fails without the line it guards, it needed a copy of the source with the line removed. Its reviewer git guard refused `git archive` ("a git command that changes state; a reviewer only reads"). It then copied the clean worktree with `cp` into the lead's scratchpad, removed each line there and ran the tests. The builder's worktree was never touched. The copy left a multi-GB `target` behind.

CLAUDE.md (Tools, "The guards") says not to reach a refused end another way. The owner accepted it this once (2026-12-10) and asked for this record. Related: [0005](0005-text-guards-get-bypassed.md) (text guards get bypassed), [0024](0024-tool-behaviour-claims-pass-unproved.md) (claims pass unproved).

Possible changes, not yet offered:
- The builder's report proves each test red with its line removed, quoting the failing run, as AGENTS.md's "a test that fails without the fix" asks. The reviewer then checks the quotes, not the mutation.
- The reviewer gets one sanctioned scratch copy with its own `target`, cleaned up afterwards.

More evidence, 2026-12-10 (session 7): #460's builder made the scratch branch `check-base-460`, and #450's builder a scratch worktree `base-check`, to run tests on the base commit. The guards refused their cleanup, so both went to the owner.

## Attempt 1 (2026-12-11, marshell)
- what: a project script, `node scripts/agent/with-base.mjs <commit> -- <command>`, that checks a commit out as a detached worktree in the agent's own scratch, with its own `target`, runs one command and removes it, allowed by the git guards. `ticket-loop` and `marshell-reviewer` point at it. Doofess/marshell#484, setup writer, after #400. The match: the same root cause, no sanctioned base copy, now seen in builders too.
- why: the events above.
- predicted: no agent makes a scratch branch, worktree or hand copy for a base run, and no cleanup reaches the owner.
- accepted: by the owner, 2026-12-11 ("recommended", at the retro of #400 session 7).
- provenance: marshell, lead session 7 of #400, Opus 5.5, `/mattpocock-skills:retro`.
- observed: due at the first ticket after #484 lands whose builder or reviewer shows a test red without its fix.
- status: current
