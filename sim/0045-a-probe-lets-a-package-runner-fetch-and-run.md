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

## Attempt 2 (2026-12-19)
- what: in claude-setup, every brief the lead writes for a review or a builder says "never run `npx` with a bare tool name: lint only with the checkout's own `node_modules` Biome". The lead adds the line itself, as claude-setup's agent files and the lead plugin's `pre-merge-review` skill don't yet carry attempt 1's rule. The leftovers were removed with the owner's leave: the npx cache folder `_npx/b040de3f3c289dd6` and an empty `~/.biome`.
- why: on 2026-12-19, while reviewing PR #423 (`Doofess/claude-setup`), the Standards sub-agent of Matt's `code-review` ran `npx biome` to lint, with no `node_modules` in the review worktree. npx downloaded and ran the unrelated npm package `biome` 0.3.3, an environment-variable manager, not `@biomejs/biome`. It created an empty `~/.biome`, and `core-js`'s postinstall ran. Nothing in its code read or sent files. This matches this record's root cause: a bare word handed to a package runner was read as a package name. It is the same as attempt 1's, in another project.
- predicted: no claude-setup agent report or tool log shows npx fetching a package by a bare name. Checkable at the next claude-setup review whose worktree lacks `node_modules`.
- accepted: by the user, 2026-12-19 (Q36 in the #409 session).
- provenance: claude-setup, lead `claude-setup-lead-f202` (Opus 5.5), PR #423's review round.
- observed: due at the next claude-setup review whose worktree lacks `node_modules`.
- status: current.
