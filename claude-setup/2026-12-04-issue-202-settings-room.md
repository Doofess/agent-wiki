# 2026-12-04: #202, room for another app's settings.json entries

Doofess/claude-setup#202 (filed by the user) asks that an install and `setup-check` leave alone the `settings.json` entries another app adds. On 2026-12-04 the marshell lead asked, on the user's behalf, for it to be built first, because Marshell's onboarding sets its own `statusLine`, and every install overwrote it. Marshell's side of that bug is Doofess/marshell#292 (not claude-setup's to fix).

## Decisions (the user, 2026-12-04)
- Build both halves now, on their own integration branch and PR, in parallel with PR #204 (the designer).
- Install: set `statusLine` only when it is missing or already runs `statusbar.py`. Otherwise keep it, and name it in the install summary.
- `-Check`: the status bar row reads `kept` with the other command in its Actual. It doesn't run that command or judge its output.
- `setup-check`: list `hooks` entries as the user's or another app's, never a failure and never repaired, and read a `kept` status bar row as fine.

## Run
- Tickets: #209 (installer-dev, the statusLine) and #210 (skill-writer, setup-check), both sub-issues of #202, built in parallel with no blocking edge. #208 (opting a PC out of the status bar) stays separate.
- Integration branch `issue-202-settings-room`, cut from main at Doofess/claude-setup@8a61fb5. The builders' worktrees start at the lead's HEAD (`spec-182-designer`, which descends from 8a61fb5). So the ancestor check would pass wrongly, and their briefs reset to the integration branch first.
- Whichever PR merges second, #204 or #202's, merges main into its branch first: both touch `install.ps1` and `skills/setup-check/SKILL.md`.
- The marshell lead was told to hold Marshell's onboarding until the PR merges and `install.ps1` runs from main.
