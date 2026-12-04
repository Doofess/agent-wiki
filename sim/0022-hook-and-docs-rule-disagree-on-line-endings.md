---
id: 0022
name: the commit hook and the docs rule disagree about line endings
opened: 2026-12-03
---

## Attempt 1 (2026-12-03, omnichannel-platform)
- what: the commit-time trailing-whitespace check stops counting a CR right before the newline. A payload test covers it. Built by setup-writer in the fix spec of omnichannel-platform's setup-review round 1.
- why: the commit hook flags every CRLF line as trailing whitespace, but `.claude/rules/docs.md` says docs keep their line endings. In Matt's per-repo setup (2026-12-01), a worker converted `docs/agents/triage-labels.md` from CRLF to LF just to get past the hook. No record covers a hook and a rule that disagree about what an honest file looks like. The nearest is [0007](0007-text-guards-refuse-ordinary-commands.md), but that one is about command text, not file content.
- predicted: in the next omnichannel-platform spec, no worker changes a file's line endings to get past the hook, and a CRLF doc commits unchanged.
- accepted: yes, by the user, 2026-12-03 ("Hook ignores the CR (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, agent-rollout at eebfa21d.
- correction (2026-12-04): the premise was wrong. #287's builder found no commit-time whitespace check in Doofess/omnichannel-platform (pre-commit.mjs checks only FILE_MANIFEST.json and gitleaks, at a7b3051f and at 95edb1d8). The report most likely came from git's own `git diff --check`, which by default reports the CR before every newline; the lead confirmed it in a temp repo (a clean CRLF `.md`: `x.md:1: trailing whitespace.`, exit 2; with `*.md whitespace=cr-at-eol` a clean file exits 0 and a real trailing space is still reported). The user chose (2026-12-04) the `.gitattributes` `whitespace=cr-at-eol` fix, with no new commit-blocking check; #287 builds it.
- observed: due at the first omnichannel-platform spec after round 1's fixes merge.
- status: current

---
