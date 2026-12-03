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

## Attempt 2 (2026-12-01, omnichannel-platform)
- what: (a) ticket #265 "The laptop reproduces the setup exactly", blocked by #264, closing after the laptop run, after #240 merges. (b) The session-start note warns when the pre-merge gate script is missing, when Python won't run (it runs `python --version`, since the Store stub is on PATH) and when the enabled Matt plugin is missing from Claude Code's undocumented `installed_plugins.json` (#258, merged 281ed12c); #260 (merged 1020f3da) adds the Android SDK warning; fix pass B5.
- why: matches the record: this clone had no `.claude/settings.local.json`, no `node_modules`, no kotlin-lsp and no gitleaks (the commit hook refused a wiki commit); the plugin installs per clone; and #256's fail-closed gate refuses every shell command on a PC without the skill or Python. The user: "make sure the laptop will be able to clone this setup exactly before i continue working from there".
- predicted: the laptop run of #265 shows the SessionStart warnings for each missing piece until it is fixed, and after that the first builder commit and the Android gate pass with nothing set by hand.
- accepted: the user, 2026-12-01 ("A closing check ticket" for #265; the session-start warning decided in PR #239's round 2 and the spec).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #258 (merged 281ed12c), #260 (merged 1020f3da), fix pass B5 (integration tip 924d3715), #265 (filed, not built).
- observed: due at the laptop run of #265.
- status: current

## Attempt 3 (2026-12-03, omnichannel-platform)
- what: the SessionStart note warns when gitleaks is missing and gives its install command, beside its warnings for the gate script, Python, the plugin and the Android pieces. In the fix spec of omnichannel-platform's setup-review round 1 (setup-writer).
- why: matches the record. The pre-commit hook needs gitleaks on every PC, and on the desktop it refused a wiki commit for lack of it with no warning beforehand (the lead's friction list, 2026-12-01).
- predicted: on #265's laptop run, the note names gitleaks until it is installed, and no commit is refused for lack of it without that warning showing first.
- accepted: yes, by the user, 2026-12-03 ("Add the warning (Recommended)").
- provenance: omnichannel-platform, lead, claude-opus-5-5, agent-rollout at eebfa21d.
- observed: due at the laptop run of #265.
- status: current

---
