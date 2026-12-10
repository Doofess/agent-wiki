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
