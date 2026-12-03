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
- observed: due at the first omnichannel-platform spec after round 1's fixes merge.
- status: current

---
