---
id: 0037
name: a test of a guard aims the guarded thing at the real data the guard protects
opened: 2026-12-06
---

## Attempt 1 (2026-12-06)
- what: one rule in `.claude/skills/marshell-live-check/SKILL.md` ("Rules the past checks taught"): a check that tests a guard or fence never points the app at a real home (`~/.marshell`, a real CLI home, the real `USERPROFILE`). It aims at a copy, a scratch folder made to look like that home, so a guard that fails damages only the copy.
- why: on 2026-12-05 the dev-marker live check for PR #323 (run 3, `docs/research/2026-12-05-dev-marker-live-check.md`) set `MARSHELL_HOME=~\.MARSHELL\` to prove the dev fence refuses the real home, and left `USERPROFILE` real, so agy's targets were the real `~/.gemini`. The fence held and the real files' hashes didn't change. But a fence bug, the thing under test, would have let the dev build write the installed app's live home and token. That breaks SCOPE.md (Never: real configuration). Found by PR #338's pre-merge review, 2026-12-06; see [2026-12-06 four fix PRs shipped](../marshell/2026-12-06-four-prs-shipped.md).
- predicted: the next live check that tests a guard against a home names a scratch copy in its note's Home line, and no real home path appears among its run's variables.
- accepted: by the user, 2026-12-06.
- provenance: marshell, lead (Opus 5.5), session of 2026-12-05/06; live checker's note at Doofess/marshell@5b7d978f.
- observed: due at the next live check that tests a guard against a home.
- status: current.
