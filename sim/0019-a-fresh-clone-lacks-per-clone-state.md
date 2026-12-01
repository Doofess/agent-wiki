---
id: 0019
name: a fresh clone lacks per-clone state the setup assumes
opened: 2026-12-01
---

## Attempt 1 (2026-12-01, marshell)
- what: (a) marshell's README gets a New PC section: pnpm through corepack, the MSVC build tools, PowerShell 7, and `install.cmd -Project <clone>` once per clone. (b) marshell's SessionStart note warns when the clone has no commit identity, or no project-scope install of Matt's plugin for that clone. (c) Doofess/claude-setup#136: `install.ps1 -Project` sets the named clone's commit identity from the gh account, as it does for its own clone, with a `-Check` row. (a) and (b) in the fix spec of marshell's setup-review round 1; (c) for claude-setup's lead.
- why: marshell setup-review round 1 (Reproducible on another PC; [the round's page](../marshell/2026-12-01-setup-review-round-1.md)). On the desktop, marshell commits work only because its `.git/config` holds an identity set by hand, and no global identity exists; a fresh clone on the laptop fails every agent commit. Matt's plugin is enabled at project scope but installed per clone, so a new clone's builders lose their preloaded `tdd` with only a debug-log warning. claude-setup's #82 solved the plugin for its own clone only.
- predicted: the first marshell session on a fresh clone (the laptop) shows the SessionStart warnings until `install.cmd -Project` runs, and after it the first builder commit succeeds with no hand-set identity.
- accepted: yes, by the user, 2026-12-01 ("Steps, warnings, installer").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@df841296.
- observed: due at the first marshell session on a fresh clone (the laptop).
- status: current
