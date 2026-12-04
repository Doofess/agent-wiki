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
- #210 (skill-writer): builder head b362549, 1212 OK, 3 skipped. setup-check step 7 lists each `hooks` entry as the user's or another app's. It reads the `Status line command` row's `kept` as fine; the lead held #209's builder to that row name.
- #209 (installer-dev): builder head 9df8153, 1223 OK, 3 skipped. Only `python` running `statusbar.py` counts as ours: wrappers are kept, and the retired `statusline.py` commands are replaced. Step 5 no longer deletes every command containing "statusline" (`ccstatusline` included). The builder was resumed so `shell_matrix.py` also skips another app's command. Live checks after the install: the kept statusLine and the `kept` row.
- On 2026-12-04 this PC's `~/.claude/settings.json` had no `statusLine` at all, so `-Check` fails that row until the next install.
- Merged into `issue-202-settings-room` as Doofess/claude-setup@3237d9e (#210) and e1a4598 (#209), 1229 OK, 3 skipped, pushed. The merger ran in a worktree of the integration branch (`.claude/worktrees/int-202`), because the lead's checkout held PR #204 under review. PR Doofess/claude-setup#211 is open, with `Refs` lines for #202, #209 and #210 until the live check.
- #211's pre-merge review, round 1 (e1a4598), had 4 findings. The lead read the code and all hold: any folder's `statusbar.py` counted as ours; the retired pattern missed the quoted interpreter path the old `_find_python` wrote; setup-check's `.hooks` one-liner printed `System.Object[]`; the docs' rule left out the retired case. Fixes went back to #209's and #210's builders, resumed.
- #211 round-1 fixes: #210 at 6ba8322 (the hooks one-liner piped to `ConvertTo-Json -Depth 10`, with a pwsh pin, 1230 OK) and #209 at a3c5efd (ours only `~/.claude/statusbar.py` or its expanded form; the quoted retired command; the docs; parity over 19 commands, 1229 OK). A merger is merging them in `int-202`.
- #211 round 1 was recorded `--pending` at e1a4598 (4 fixed) after the merges f6c91fd and a2cd106 (1230 OK). Round 2 (a2cd106) had 5 findings: 3 fixed (retired variants, now any `.claude` `statusline.py` or `import statusline`; the row's Ok from the owner rule; `-Encoding UTF8`, unshown on this PC, whose code page is 65001) and 2 not changed (judging another app's command, against the user's decision; a `$HOME` premise disproved by `about_Automatic_Variables` and both engines on this PC).
