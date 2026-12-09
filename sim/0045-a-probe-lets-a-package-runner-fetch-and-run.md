---
id: 0045
name: a probe hands a package runner a word it reads as a package, so it downloads and runs code
opened: 2026-12-09
---

## Attempt 1 (2026-12-09)
- what: Doofess/marshell#444. One binding line, with its reason, in `.claude/skills/ticket-loop/SKILL.md`, `.claude/agents/marshell-reviewer.md` and `.claude/agents/scout.md`: a probe never gives a package runner (bun, bunx, npx, deno, `pnpm dlx`, uvx, pipx) a word it could read as a package name, only absolute paths to files the agent made, with `--no-install` or `--offline`.
- why: on 2026-12-09 #422's reviewer passed a bare `a.js` to bun 1.4.2's `-r`. Bun downloaded `a.js@0.0.1` from registry.npmjs.org and ran it (`alert(123);`), leaving it in the owner's real bun cache, which the owner had removed ([page](../marshell/2026-12-09-current-directory-implement-spec-4.md)).
- predicted: no agent report or tool log shows a package runner fetching from a registry during a probe. Checkable at the next ticket whose probes run a package runner.
- accepted: by the user, 2026-12-09 (ruling 10 in #400 session 4).
- provenance: marshell, lead (Opus 5.5), #400 session 4.
- observed: due at the next ticket whose probes run a package runner.
- status: current.
