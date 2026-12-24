# The first lead session, and the bundled font grilled again (2026-12-23)

Lead `better-tui-lead-eefa`, the first session of `Doofess/better-tui`'s own lead, at `Doofess/better-tui@a34c2b5`, Claude Code 2.1.357.

## The plan the owner agreed ("recommended on all")
- In parallel: #12 (the writing Project's README, `CONTRIBUTING.md`, the new description, 1.2.3) on branch `i12-readme`; #8, #9 and #10 on `setup-8-9-10`; engine-scout on what changed from 2.1.353 to 2.1.357 and on hiding agent rows (#6); a live check of #4. Then two pull requests, then #13.
- #13: the manifest drops `needs` and cuts each `does` to one sentence, as claude-setup did.
- #7 closed as overtaken: claude-setup's installer has set up nothing for better-tui since 2026-12-19. The owner was asked whether terminals had frozen since and did not say; the cause of the 2026-12-04 freeze was never found.
- Found: README.md, the manual and the new README's brief said the plan meters show what is left; they show what is used (GLOSSARY.md).

## The bundled font, grilled (it continues [the 2026-12-18 page](2026-12-18-better-tui-bundled-font.md))
Round 1, the owner, 2026-12-23:
- Q1: the whole look: JetBrains Mono Nerd Font becomes the terminal's font, not an icons-only font behind the user's own (the lead's recommendation, not taken). It revives what was dropped on 2026-12-19.
- Q2: ADR 0006's rule stands: nothing is installed or edited until the user says so.
- Q3: the cards get Symbol icons where there is no Nerd Font, as a ticket of its own, the symbols approved from pictures first.
- The owner's goal, in his words: "have that font installed with the mod, telling the users that the mod does this before and after the install when it will ask users to restart their terminal".

Round 2, the owner, 2026-12-23:
- Q4: the font is a choice ("We can make the font a choise, since we have alot of icons on the default font"): the mod asks on a first session and acts only on a yes, then says what it did, how to undo it, and to restart the terminal.
- Q5: Windows Terminal only at first; elsewhere the manual says how to set the font by hand.
- Q6: never asked where a Nerd Font is already set; everyone else is asked, the question naming the font it would replace.
- Q7: Terminal's default font changes, or the running profile's own where it sets one; the font alone, not its size or line height; the settings file is backed up first.
- Q8: one command, `/better-tui:font`, installs the font or puts the old one back and removes the files; the README tells users to run it before uninstalling, as no plugin code runs at an uninstall.
- Q9: the font ships inside the plugin, regular and bold with its licence files, about 5 MB; nothing is downloaded at run time.

Facts for round 3 (engine-scout, 2.1.357, [note](../shared/notes/claude-code/2026-12-23-ui-ask-command-fs-for-font-consent-2.1.357.md)): a mod can ask with `$.ui.ask` from `session.start` with no turn, and from its own command; the first option is highlighted, so a stray Enter picks it; Escape rejects; no dialog in `-p` or dontAsk; nothing of it is stored in the conversation. A mod's own command name takes letters, digits, `_` and `-`, so round 2's `/better-tui:font` cannot be one: `/better-tui-font` can (read). Writes outside the config folder raised no prompt (in `-p`, scratch files only).

## Demo windows take the keyboard (2026-12-23)
During that probe a `-Keep` bypass demo took the focus and caught "bot", which the scout had not typed; the scout's own Enter then ran it as a turn in the main checkout (session cf6d3d06). It fetched and read; the lead checked afterwards that `main` was clean and unmoved. The live-check skill had called the focus question "unchecked". It bears on #9, which drops the ask before a capture.

On #4 the same day (live-checker, 2.1.357): the grey rows are Claude Code's own, at 2.18:1 only with a dark theme on a light background; with the light theme or `auto` the mail notice reads at 5.86:1.

## Handover of #12, the README (2026-12-23)
The owner opened a second lead session for this repository and gave it the README. This lead stopped its `mod-dev` on #12 before it had committed or run the suite. From here #12 is that lead's, its branch, pull request, review and merge included.
- The ticket's last comment holds the owner's decisions: the description, patch release 1.2.3, "left" corrected to "used".
- Integration branch `i12-readme`, worktree `C:\dev\better-tui\.claude\worktrees\i12-readme`, at a34c2b5, nothing merged into it.
- The stopped builder's work, unfinished and untested, is in its worktree `.claude\worktrees\agent-a86fe8151684cfe13` (branch `worktree-agent-a86fe8151684cfe13`, no commits), and as a patch against a34c2b5: `C:\Users\Home Office\AppData\Local\Temp\claude\s\705111688944\scratchpad\lead\i12-builder.patch`. Beside it, `i12-README.md` is the Project's text, extracted unchanged from the ticket.
- In it: README.md is the returned text with one word changed ("left" to "used", the plan meters); `CONTRIBUTING.md`; the description and 1.2.3; the same fact corrected in the manual and in GLOSSARY.md (a glossary change, so the owner's to approve). Not seen done: the check of every other claim, the links, what the old README says that is now said nowhere, `npm test`, the validates.
- To weigh: "Every text has 4.5:1 contrast or more" is broader than the mod, as #4 has a row in Claude Code's own grey.
- Once a new builder has the patch committed, or it is not wanted, that worktree and branch can go; the new lead removes them.
- This lead keeps #4, #6, #8, #9, #10, the font grilling and #13. #8 and #9 (branch `setup-8-9-10`) also edit CLAUDE.md and `devops-manifest.toml`, so whichever pull request merges second brings `main` in first. #13 rewrites the whole manifest and waits for #12. The font spec will need its own lines in the README, through the writing Project.

## What 2.1.357 changed for the mod (2026-12-23)
engine-scout, [note](../shared/notes/claude-code/2026-12-23-better-tui-2.1.357-colours-api-agentrow.md), against `Doofess/better-tui@a34c2b5`:
- All 68 reference colours drew their pinned values; nothing the mod renders or hooks differed in the d.ts. No patch release was needed.
- #6: a mod's `AgentRow` hook hides subagent rows with `isHidden` (observed, running agents); with all of them hidden the `main` row, the blank line and `↓ to manage` go too, and the mode label stays.
- #4: the mail notice reaches no `ui.render` a mod hears, so the mod cannot recolour it. Closed.
- Captures timed out three times that day on the machine-wide lock behind test runs, twice leaving a `livecheck-` profile in Terminal's settings; the next capture takes it out.

## #8, #9 and #10 landed (2026-12-23)
On main as `Doofess/better-tui@e77c550` ([PR 14](https://github.com/Doofess/better-tui/pull/14)), no release. The review round found two real bugs in #10's first version of `capture.ps1`: a relative `-Out` was read from the process's folder, which `Set-Location` does not move, and a folder that could not be made failed only after Terminal's settings were edited. Both were fixed first. When the lead went to remove the integration worktree and its local branch, both were already gone, probably through gh's `--delete-branch`.

## The font is suggested, not installed (2026-12-23)
The owner, after rounds 1 and 2: better-tui suggests the font "instead of installing it for the users", because users and Anthropic should accept that better and it should raise the mod's chances of becoming an official one. This supersedes, of the decisions above, the ones on installing: Q1's install, Q4's action on a yes, Q7 (Terminal's settings), Q8 (the command and undo) and Q9 (the font shipped in the plugin). Q3 (Symbol icons on the cards) stands. Round 3's questions on installing (Q10 to Q13, Q15 to Q18) were dropped unanswered; the test install of a spare font never ran.

Facts for the new design, at `Doofess/better-tui@e77c550`: the mod already shows one line above the status bar at a session's start, for 15 s, when the theme and the terminal's background do not match (`hintTheme` in `plugin/hooks/register.tsx`), and changes no setting. winget's JetBrains Mono Nerd Font (`DEVCOM.JetBrainsMonoNerdFont` 3.3.0) is an MSI by a third party, DevelopersCommunity, not by the Nerd Fonts project (`winget show`, 2026-12-23).

## #12 landed: the new README, 1.2.3 (2026-12-23)
Lead `better-tui-lead-2ad4`, from the handover above. On main as `Doofess/better-tui@7cea9ed` ([PR 15](https://github.com/Doofess/better-tui/pull/15)); the GitHub description set to the README's first sentence the same day.
- The writing Project's text was checked claim by claim against the code. Nine facts in it were wrong or too broad, most of them from the lead's own brief; the PR's table lists each. The owner approved the wording of two before the merge ("Every text it draws", "(if it has a colour)").
- The worst was found only by the review round, by two reviewers: the README told VS Code users they need no `TERMINAL_BACKGROUND`. As of 7cea9ed the mod reads the background only from Windows Terminal's settings, so a light VS Code window under `auto` gets the dark palette.
- The owner moved two parts the new README drops into the manual, word for word: the auto-update details and the nerdfonts.com link. The other dropped lines were let go; they are in the README at a34c2b5.
- Afterwards the owner reworded the one-line summary ("displays", "better, more intuitive visuals"; Doofess/better-tui#16, 1.2.4, on main the same day as `Doofess/better-tui@143bdd2`, the GitHub description with it), and accepted two offers: a ticket for VS Code's background (Doofess/better-tui#17; decision 12 of [2026-12-06](2026-12-06-light-mode-and-mod-status-bar.md) had named VS Code's theme as a source, never built) and SIM [0024](../sim/0024-tool-behaviour-claims-pass-unproved.md) attempt 2 (Doofess/claude-setup#513).
- The handover worked as SIM [0063](../sim/0063-a-replacement-builder-cannot-reach-its-predecessors-worktree.md) predicted: a patch in the brief, no edit lost.

## #13 landed (2026-12-23)
[PR 18](https://github.com/Doofess/better-tui/pull/18), no release: the manifest has one sentence per feature and no `needs` ([format page](../shared/devops-manifest-format.md)). Its Spec reviewer was asked to check each new sentence against the text it replaced and the code; it found four that claimed more than the mod does, which the built-in review had passed over. With it, everything in the first plan was done but #11 (blocked by Doofess/claude-setup#497) and #6 (waiting on the owner).

## VS Code's background, and GitHub releases (2026-12-23)
Lead `better-tui-lead-2ad4`.
- Doofess/better-tui#17, engine-scout on 2.1.357 and VS Code 1.151.1 ([note](../shared/notes/claude-code/2026-12-23-vscode-terminal-background-sources-2.1.357.md)): VS Code's undocumented `storage.json` holds its current theme's colours, and a mod can read it. Under `auto` Claude Code resolved light through VS Code's default ConPTY (headless probe) while better-tui fell back to dark. VS Code's default minimum contrast of 4.5 probably keeps the text legible; at 1 it is not. Four options went to the owner.
- `Doofess/better-tui@143bdd2` was published as the repository's first GitHub release, tag `better-tui--v1.2.4`, its text made of the README's own lines. The owner wants one for each version (Doofess/better-tui#20); the case pass found three open cases.
- Friction: the live check's `engine.mjs --types | head` crashed with EPIPE.

## The owner on demo windows and the font line (2026-12-23)
- Demo windows may take the keyboard focus: no fix was wanted, as the owner will say "pause" when they need the PC. The stray turn above needed a kept demo in bypass mode with keys sent to it, so briefs keep ruling that out.
- The suggestion says the font is recommended. Proposed: "better-tui: A Nerd Font such as JetBrains Mono is recommended for richer icons: nerdfonts.com".
- #17 (match the VS Code window's theme) went to the lead `better-tui-lead-2ad4` and lands first; the font line builds on its `font.ts`.

## The font grilling closed: the plan the owner confirmed (2026-12-23)
1. better-tui only suggests a Nerd Font; it installs none and changes no setting.
2. One line, once per PC, for 15 s at a session's start: "better-tui: A Nerd Font such as JetBrains Mono is recommended for richer icons: nerdfonts.com". Only in Windows Terminal and VS Code, only where the font read is no Nerd Font; where the theme hint is due too, it waits for the next session.
3. The README and the manual get a short section on installing the font.
4. The session cards get Symbol icons where no Nerd Font is recognised, picked by the owner from pictures first.
5. All of it ships as 1.3.0, after #17.

#6 (an option to hide the subagent rows) was closed the same day: the owner withdrew the request, as they no longer want a slimmer area under the prompt.

## #17: the owner's choice, and the live VS Code windows (2026-12-23)
Lead `better-tui-lead-2ad4`.
- The owner, on the four options: "Don't go with the easier solution or the smaller change. Let's go with the better result at the end for better UX." The design that followed joins VS Code's own files with its settings and theme files, follows a theme change and covers Cursor and Windsurf (Doofess/better-tui#17, comments of 2026-12-23); the owner confirmed it ("yes to all, windows now").
- engine-scout, in scratch windows of VS Code 1.151.1 and Cursor 3.32.10 with Claude Code 2.1.357 and the plugin at `Doofess/better-tui@143bdd2` ([note](../shared/notes/claude-code/2026-12-23-vscode-terminal-live-windows-2.1.357.md)):
  - VS Code's rule for the terminal's background predicted the true colour in every case tried.
  - `storage.json` names no theme and never holds `terminal.background`, so it cannot be the source the design made it; it changes within 0.5 s of a theme change, and a watch on it fired 3 times of 3.
  - `VSCODE_GIT_IPC_HANDLE` names the window, and through it the folder, its settings and its profile. Where in the window the terminal sits cannot be known.
  - Under `auto` in a light window the bar read at VS Code's default minimum contrast (4.5) but for its separators, and lost four parts at 1.
  - Cursor gave no OSC 11 answer and none of the git variables, and refused a debugging port, so nothing of it was seen.
  - Not settled: "follow the system", interactive terminals, Cursor.
- What the windows left on the owner's PC, though each had its own user-data folder: `~/.vscode/argv.json` with crash reporting off, six scratch folders in VS Code's recent list (`~/.vscode-shared`), one folder under `~/.cursor/projects`. The brief had said scratch only; VS Code 1.151 shares those files across user-data folders.
- The scout's Claude Code ran on the owner's real config, interactive, in `C:\dev\better-tui` and in the owner's bypass mode, with no prompt sent; its report said so. The checkout was clean afterwards and both processes were gone. The brief had not named `dontAsk` or a folder for it.

## #20: the release step (2026-12-23)
- Built as one `## Flow` step and the manifest entry, pull request 21 of Doofess/better-tui. The owner's answers: the highest version is the latest; a release's tag never changes; a lead that finds a version without a release publishes it; approved notes may be added later.
- The lead's mistake: answering the builder's open case, the lead wrote on the ticket that a lower version stays unpublished once a higher one is out, which the owner had not decided and which went against "every version gets a release". The builder built it and flagged the wording; the lead withdrew it on the ticket the same hour, before the pull request opened.
- Landed the same day as `Doofess/better-tui@f153ee1` (pull request 21). The one review round raised seven findings on the step's one line, all fixed: it now names the check for versions without a release, creates each release unmarked and then marks the highest as Latest, spells the release's text out, and protects a release's title and text as well as its tag. No version was raised, as `plugin/` stayed untouched. The release commands themselves stayed unrun until the next version.
- The release's text is now the README's whole Install and Update sections, one paragraph more than 1.2.4's release holds; the owner was told and had not answered by the merge.

## #17: the second round, three scouts (2026-12-23)
Lead `better-tui-lead-2ad4`. The owner was away: "if you're not able to use VS Code or Cursor yourself, we can defer this until I come home". The lead took it as leave to open scratch windows, and deferred only the check in the owner's own signed-in Cursor.
- Theme files, no window ([note](../shared/notes/claude-code/2026-12-23-vscode-terminal-background-from-theme-files-2.1.357.md)): the colour can be worked out from settings and theme files; the default theme is declared only in VS Code's bundle (Dark 2026 on 1.151.1); custom colours merge key by key across scopes; a mod cannot import SQLite, so `colorThemeData` stays out.
- Cursor ([note](../shared/notes/claude-code/2026-12-23-cursor-terminal-live-windows-2.1.357.md)): the first round was blind because a signed-out Cursor covers its window with a sign-in screen; with `--skip-onboarding`, 10 of 10 terminals had the git variables and the window was found as in VS Code. Cursor gives Claude Code no OSC 11 answer. Windsurf was renamed Devin Desktop on 2026-06-02.
- VS Code, round 2 ([note](../shared/notes/claude-code/2026-12-23-vscode-terminal-live-windows-round-2-2.1.357.md)): with "follow the system" on, high contrast comes first and `workbench.colorTheme` is ignored; `VSCODE_GIT_IPC_HANDLE` stays with terminal authentication off and matched every folder and multi-root case; without it nothing names the window; a profile switch writes `storage.json` alone; a watch misses a file whose folder did not exist at the start.
- The design after both rounds: Doofess/better-tui#17, the comment of 2026-12-23 headed "The design after two rounds".
- Left on the PC by round 2: seven folders under `~/.cursor/projects`, which the lead removed with round 1's one after the owner's "Yes to both"; an empty project folder under `~/.claude/projects`; VS Code's taskbar jump list naming scratch folders until its next start. `~/.vscode/argv.json` went back to crash reporting on at the round's first launch.
- macOS, Linux and remote windows, read from source alone ([note](../shared/notes/claude-code/2026-12-23-vscode-terminal-macos-linux-facts-2.1.357.md)): the same hash rule with the path as written; the program folder from `VSCODE_GIT_ASKPASS_MAIN` off Windows; the system's mode by `defaults read` on macOS and the desktop portal on Linux; a remote window (`VSCODE_IPC_HOOK_CLI`) keeps its user settings on the local machine, out of reach. The owner had answered that day: macOS and Linux too, by the automated tests alone, and the live check learns to open a test VS Code window (Doofess/better-tui#17, the comment of 2026-12-23 with his two answers).
- A side effect neither scout reported, found by Doofess/better-tui#23's case pass: the scratch Cursor's start at 15:38 put the marker `.agent-data-cleanup-2026-12-23` in the owner's `~/.cursor/projects`, as Cursor's daily cleanup follows `~/.cursor` whatever `--user-data-dir` says. A reading of Cursor 3.32.10's code ([note](../shared/notes/claude-code/2026-12-23-cursor-agent-data-cleanup.md)) found it deletes only files older than 30 days under a project's `agent-transcripts` and `agent-tools`; none of the owner's four project folders holds either, and no folder inside them changed that day. `CURSOR_DATA_DIR` moves that folder (read, not tried).
- Friction: an interactive Claude Code session in a scratch folder stops at the trust dialog, so the round used `--init-only` and an empty stream-json run to reach the hooks. Doofess/better-tui#23 carries the rule the owner accepted (SIM [0068](../sim/0068-a-scratch-profile-does-not-isolate-another-app.md), [0009](../sim/0009-guard-reach-has-gaps.md) attempt 7).

## The cards' Symbol icons: the owner's picks (2026-12-23)
From pictures of a prototype (`Doofess/better-tui` branch `worktree-agent-aa583b70a283b5470` at 9e55249, never merged; three sets, in Cascadia Mono on dark and light), the owner picked:
- the prompt card: `▲` (U+25B2), set B's;
- the command card: `⌘` (U+2318), set A's;
- the tool rows: set A's (`❯` shell, `✎` edit, `↧` write, `⌸` read, `⌕` search, `★` skill, `?` question, `⊕` web, `⏚` MCP tool, `☼` other tool);
- the subagent rows: set B's (`⬢`, U+2B22). Whether the shield is B's `⬟` too was asked back.

Known when they picked (the prototype builder's font read on this PC, not yet seen on another system): `✎`, `★` and `⛊` have ink 1.25 cells wide and `⏚` 1.12; `⏚` and `⛊` are in neither DejaVu Sans Mono nor DejaVu Sans; macOS was unchecked. The builder also noted that NotebookEdit's row says "Edited" under Write's icon at `Doofess/better-tui@143bdd2`.

## The specimen's live check (2026-12-23)
A live-checker pictured the prototype (`Doofess/better-tui` branch `worktree-agent-aa583b70a283b5470` at 9e55249) four times on Claude Code 2.1.357: Cascadia Mono and Consolas, each on a dark (`#0C0C0C`) and a light (`f6f5f3`) background, 120 columns, 45 rows.
- In all four: no symbol drawn as a box or a blank, none as a colour emoji, every row's text aligned, no symbol cut off or touching a letter. Set A's `✎ ★ ⏚ ⛊` spill into the space after them.
- `contrast.mjs` on the light background, flakes of snow left out: 3.77:1 on the Wrote row in both fonts (the checker took it for set A's `↧`), 4.10:1 on the Read row in Cascadia Mono alone (`⌸` or `□`, not told apart), and 4.05:1 for the status bar's branch symbol in both fonts, which is the Symbol icon `⑂` that ships at `Doofess/better-tui@f153ee1`. On the dark background the lowest row was 6.21:1.
- Consolas against Cascadia Mono: set B draws unevenly (`▷ ◧ ◆ ◈ △` larger, `◍` much larger and grey, `□ ○` smaller); `☼` is smaller and `?` thinner.
- The checker's reading order: A, then C, then B.

What Claude Code itself drew in them:
- Falling snow with `/snow to turn off` in three of the four, which `contrast.mjs` read as failing rows (1.62:1 on light, 3.10:1 on dark). The one without it had started in the classic renderer, under the notice that the fullscreen renderer "didn't finish starting last time on this machine". An engine-scout was sent the same day to find how a demo can start without snow.
- A "You've got mail" line under the sheet.

The machine-wide lock: the first capture saved its picture but exited 1, as its removal of the temporary Terminal profile waited 120 s behind other leads' test runs and one of their merges to main; the next capture took that profile out. The checker then set `LIVECHECK_LOCK_WAIT` to 420 for the other three, which each added and removed their profile. A profile an earlier scout's capture had left (`livecheck-334208a6…`) went out with the first capture. None was left after the four.

The owner picked from the two Cascadia Mono pictures, before the Consolas ones were done. A second sheet followed: the picks alone, with one and two cells after the symbol, both shields, and heavier candidates for Write beside `↧`.

## The mix sheet's live check (2026-12-23)
The second sheet (the same prototype branch at 3e5595f): the owner's picks at one and at two cells after the symbol, both shields, and five Write symbols. Pictured as the first was, on 2.1.357.
- No box, blank or colour emoji, and every row aligned, in all four pictures.
- At one cell, which is what the cards draw at `Doofess/better-tui@f153ee1`, no symbol reaches its letter: of a 10 px cell the pencil leaves 5 px clear, the star 5 to 6 and `⏚` 7. The checker's opinion: one cell reads better, as the icon stays with its verb.
- Write on the light background, both fonts: `↧` 3.77:1; `↨`, `↓`, `◙` and `⭳` 4.50:1. The builder's read from the font files: the icon colour on `#f6f5f3` is itself 4.50:1, so a symbol with no fully covered pixel falls under it. `↨ ↓ ◙` are drawn by Cascadia Mono and Consolas themselves and are in DejaVu Sans Mono; `↧` and `⭳` come from Segoe UI Symbol, and `⭳` is in neither DejaVu font the builder checked. The checker's opinion: `⭳` is the closest to "written", `↨` reads as up-and-down, `↓` as down, `◙` as a blob.
- Shields: `⛊` reads as a shield and leaves 6 px before the `(`; `⬟` reads as a pentagon or a dot.
- The status bar's `⑂` measured 4.05:1 on light again, in both fonts, with no flake in its row: filed as Doofess/better-tui#22.
- With the flakes left out, nothing else was under 4.5:1 on either background.

The snow: the engine-scout sent for it found no clean way to start a demo without it; its flag ends on 2026-12-30 ([engine facts](../shared/claude-code-engine-facts.md), "The seasonal snow").

## Open with the owner (2026-12-23, afternoon)
Asked after the mix sheet and the font lookup on macOS and Ubuntu ([that page](2026-12-23-symbol-fonts-macos-ubuntu.md)), not yet answered when this was written:
- Q24, the shield: `⛊` recommended (on macOS `⬟` is 1.4 cells wide).
- Q25, the gap after a symbol: one cell recommended, as the cards draw at `Doofess/better-tui@f153ee1`.
- Q26, Write: `↓` recommended in place of `↧`, as `⭳` has no font on macOS; the other offer was `⭳` on Windows alone.
- Q27, Doofess/better-tui#22 (the branch symbol's contrast) fixed in the same release: yes recommended.
- Q28, Linux: replacements from DejaVu Sans Mono for `⏚`, `⬢` and `⛊` there, as the status bar already writes words for `⚷` and `⑂` on Linux: yes recommended.

Started before the answers, as each is needed if the owner accepts: a third sheet in the prototype (the set as recommended, candidates for the branch symbol and for the three Linux replacements), and a second round of the probe that renders pictures on macOS and Ubuntu.

The version: on 2026-12-23 the lead `better-tui-lead-2ad4` wrote that #17, a new feature, takes 1.3.0 when it lands. The font work was planned to land after #17, so by ADR 0003 it would then be 1.4.0; the plan's "1.3.0" above meant the next minor.

Friction seen that day and not yet offered to the owner as SIM attempts:
- A capture's removal of its Terminal profile waits 120 s for the machine-wide lock, less than other leads' test runs hold it; one capture exited 1 and left its profile for the next. Both live-checkers then set `LIVECHECK_LOCK_WAIT` to 420.
- The live-checker's report limit of 150 words could not hold what a brief asked it to report.
- An engine-scout's TUI probe needed a folder trusted in its scratch config, which a scout does not accept.
- Earlier the same day: a scout's kept demo took the keyboard, and a kept demo lost its title.

## The owner's answers on the symbols, and on version numbers (2026-12-23)
"Yes to all open ones", to Q24 to Q28 above:
- the shield is `⛊`;
- one cell after a symbol, as the cards draw at `Doofess/better-tui@f153ee1`;
- Write is `↓` on every system;
- Doofess/better-tui#22, the branch symbol's contrast, is fixed in the same release, from candidates in a picture;
- on Linux, `⏚`, `⬢` and `⛊` give way to symbols DejaVu Sans Mono holds, picked from candidates; Windows and macOS keep the picks.

On version numbers the owner then wrote: "we should bump the version after the first point, only if I add a big feature. But what we're doing right now is polishing, so it's like after the second point." So the font work raises the patch part, not the minor one, and "1.3.0" and "1.4.0" above no longer hold. ADR 0003 at `Doofess/better-tui@f153ee1` says minor "for a new feature"; a rewording was put to the owner the same day (patch by default, minor only where the owner calls the change a big feature), and the lead `better-tui-lead-2ad4`, which had planned 1.3.0 for #17, was told.

Read for the next round, at `Doofess/better-tui@f153ee1`:
- Without a Nerd Font the cards draw no icons at all (`docs/manual.md`, the icons paragraph; manifest entry `session-cards-no-nerd-font`), and `BETTER_TUI_NERD_FONT=0` forces that. The cards' Symbol icons change both.
- NotebookEdit's row says "Edited" under Write's Nerd Font icon (`plugin/hooks/register.tsx:332`).
- #17 is the light VS Code terminal that gets the dark palette; its design, by its lead's message, also has `font.ts` read the font from the editor the terminal is in.

## The owner's answers to Q29 to Q33 (2026-12-23)
"Yes to all":
- Q29: the version rule goes into the repository as "the patch part by default; the minor part only when the owner calls the change a big feature", through a ticket on the release rule (CLAUDE.md's Releases line and ADR 0003).
- Q30: two releases. The cards' Symbol icons and the branch symbol's fix (Doofess/better-tui#22) ship first, once the last candidates are picked. The font line and the README and manual section on installing a font ship after #17, as the line must never tell someone who has a Nerd Font to install one and #17 changes how the font is read in VS Code and editors like it.
- Q31: the font line shows wherever the font can be read and is no Nerd Font: Windows Terminal, VS Code, and Cursor and Devin Desktop once #17 reads the font there.
- Q32: NotebookEdit's row takes Edit's icon, `✎` in the Symbol icons and the pencil in the Nerd Font icons.
- Q33: an ADR records "better-tui suggests a Nerd Font and installs none", with the owner's reasons of that day: better accepted by users and by Anthropic, and a better chance of becoming an official mod.

A correction to Q25 as recorded above: at `Doofess/better-tui@f153ee1` the tool rows have one cell after the icon and the prompt and command cards two. The owner's "as the cards have now" keeps both; the mix sheet's left column, labelled "Gap 1, cards 2 (as at main)", is what they chose.

Still open after this: the branch symbol and the three Linux replacements, each from a picture of candidates (a third sheet, prototype branch `worktree-agent-aa849f7c77c6b5582` at 2723ec5), and a look at the picks as macOS and Ubuntu draw them (the probe's second round). The release rule's change takes the case pass's clash question before `to-spec`.

## The candidates sheet's live check (2026-12-23)
A `live-checker` pictured the third sheet (prototype branch `worktree-agent-aa849f7c77c6b5582` at `Doofess/better-tui@2723ec5`, never merged) five times on Claude Code 2.1.357, at 120 columns by 45 rows: Cascadia Mono dark and light, Consolas light, DejaVu Sans Mono dark and light. In each, the 27-row sheet was whole, its rows aligned, and no sheet symbol a box, a blank or a colour emoji. Contrast was measured on each symbol's own pixels, so no snowflake counted.
- **Branch, on `#f6f5f3`:** the shipped `⑂` 4.23:1 (the mix sheet's check measured 4.05:1); `┣`, `ψ`, `Υ`, `⋔` and `⎇` 7.32:1 each. From the symbol's ink to the name, Cascadia / DejaVu: `⑂` 11 / 14 px, `┣` 9 / 11, `ψ` 9 / 12, `Υ` 9 / 11, `⋔` 8 / 11, `⎇` 3 / 6 (it spills 5 to 6 px past its cell).
- **Linux candidates, in DejaVu Sans Mono 2.37:** all twelve take one cell, 10 to 14 px from the next letter. On light, the MCP and subagent rows read 4.70:1 each and the shields 8.49:1 each.
- **The set:** every symbol at least 4.5:1 in the three light pictures.
- Each capture took its temporary Terminal profile out again.
- Friction the checker reported: the machine-wide lock held the first capture for some minutes, and `contrast.mjs` rates whole rows, so it wrote a script of its own to measure one symbol.

The pictures were in the lead's scratchpad, temporary.

## Questions put to the owner after it (2026-12-23), unanswered when this was written
- **Q34 to Q37**, from the case pass's clash question on the release rule (a read-only `Plan` agent): where the owner's "big feature" call is written (recommended: one dated line in the spec's issue, "Version: minor, the owner's call of <date>"; with no such line, the patch part); who raises the version in a pull request of several plugin tickets (recommended: one raise per pull request, by the first plugin ticket to land); a call made after the release is out (recommended: nothing changes); Doofess/claude-setup's ADR 0007, whose line 53 repeats the old wording (recommended: leave it, a dated record).
- What that agent found settled at `Doofess/better-tui@f153ee1`: the lead plugin's `gate.py release` checks only that the version rises, and `tests/release.test.mjs` only its format and place; the manual, the README, CONTRIBUTING.md, `merger.md` and the manifest's `better-tui-releases` entry name no part. The old wording sits in CLAUDE.md's Releases line, `.claude/agents/mod-dev.md:51` and ADR 0003 (lines 25-26 and 42-43).
- **Q38** the branch symbol (recommended `ψ`, U+03C8); **Q39** Linux's MCP tool (`⇄`, U+21C4); **Q40** Linux's subagent (`◆`, U+25C6); **Q41** Linux's shield (`☗`, U+2617); **Q42** the bar on Linux keeps the words `Repo →` and `Branch →`.
- After the probe's second run (`2026-12-23-symbol-fonts-macos-ubuntu.md`, "Second run") the lead asked the owner to hold Q39 to Q41: with Ubuntu's default terminal font the replacements are no narrower than the picks they replace. A third probe round, a real terminal's screenshot on Ubuntu, and web research on how Linux terminals draw a fallback glyph wider than its cell were started the same day.

## The owner's answers to Q34 to Q42 (2026-12-23)
- **Q34**, in his words: "i decide what is a big feature. So lets do it this way, you are allowed to bump the version after the second point and i will decide when to bump after the first one." So an agent raises the patch part and nothing else; the minor part rises only on the owner's word, which the lead writes as a dated line on the spec's issue.
- **Q35 to Q37:** as recommended. One raise per pull request, by the first plugin ticket to land, the later ones leaving the version as they find it. A call made after the release is out changes nothing. Doofess/claude-setup's ADR 0007 keeps its wording; the lead told `claude-setup-lead-d83a` the same day, by a cross-session message that asked for nothing.
- **Q38, the branch symbol: not settled.** He sent an example he likes, a branch icon of three dots joined by lines, the kind a Nerd Font draws (with a Nerd Font the bar draws Powerline's U+E0A0, `plugin/hooks/bar.ts:67` at `Doofess/better-tui@f153ee1`), and asked whether a candidate matches it. None of the five does: none has dots. A fourth sheet with thirteen symbols of dots and lines (`☋ ☊ ☍ ☌ ⚯ ⧟ ⊶ ⟟ ⫯ ϒ ɣ ᚴ ᚠ`) was briefed to a fresh `mod-dev` the same day, and the same points sent to the probe's third round. On this PC, read from the font files: Segoe UI Symbol holds all of them but `ɣ`, `ᚴ` and `ᚠ`; Consolas holds `ϒ`, `ɣ` and `ψ`; Segoe UI Historic alone holds the two runes; Cascadia Mono's file could not be read.
- **Q39:** `⇄` (U+21C4) for the MCP tool on Linux. **Q40:** `◆` (U+25C6) for the subagent on Linux. **Q41:** "The tower icon", `♜` (U+265C), for the shield on Linux, against the lead's recommended `☗`. He answered these after the lead had asked him to hold them for the real terminal's screenshot; the symbols stand, and the gap after them on Linux is still to ask.
- **Q42:** yes, and as a rule in his words: "The wording + connected arrow is the fallback when we can't display an icon safely." The bar on Linux keeps `Repo →` and `Branch →`.

## The fourth sheet: branch symbols with dots (2026-12-23)
A fresh `mod-dev` cut the prototype down to "The set" and one Branch group of 17 rows (branch `worktree-agent-acff9fbcdcba6537f` at `Doofess/better-tui@482a5f9`, never merged): the thirteen briefed, `⑂` and `ψ` kept for comparison, and two it added, `⚷` (U+26B7, which is the bar's repo symbol already) and `⡗` (U+2857, Braille). It could read Cascadia Mono's file: of the 17, that font holds `ψ`, `ɣ` and `⡗`.

A `live-checker` pictured it four times on Claude Code 2.1.357: Cascadia Mono and Consolas, each on `#0C0C0C` and on `#f6f5f3`. No Branch symbol was a box, a blank or a colour emoji, and no snowflake sat on a measured one. Contrast on light from each symbol's own pixels, the gap from its ink to the `m` of `main`, and how far its ink passes its 9 px cell (one value where both fonts match):

| Symbol | Contrast, Cascadia / Consolas | Gap px | Past px | Reads as (the checker's words) |
|---|---|---|---|---|
| `⑂` U+2442 | 4.05 / 4.05 | 11 | 0 | tiny faint fork |
| `ψ` U+03C8 | 7.01 / 7.01 | 9 | 0 | Greek psi, trident |
| `☋` U+260B | 6.14 / 6.14 | 6 | 3 | cup, two knobs |
| `☊` U+260A | 6.14 / 6.14 | 6 | 3 | headphones, omega |
| `☍` U+260D | 6.14 / 6.14 | 8 | 1 | two linked dots, slanted |
| `☌` U+260C | 7.01 / 7.01 | 10 | 0 | circle with stalk |
| `⚯` U+26AF | 6.14 / 6.14 | 1 | 8 | chain link, crowds `main` |
| `⧟` U+29DF | 5.30 / 5.30 | 6 | 3 | tiny dumbbell |
| `⊶` U+22B6 | 7.01 / 7.01 | 6 | 3 | hollow-to-solid link |
| `⟟` U+27DF | 5.30 / 5.30 | 12 | 0 | pin on base |
| `⫯` U+2AEF | 7.01 / 7.01 | 12 | 0 | thin upright pin |
| `ϒ` U+03D2 | 7.01 / 7.01 | 8 / 9 | 1 / 0 | capital Y |
| `ɣ` U+0263 | 7.01 / 7.01 | 9 | 0 | looped gamma |
| `ᚴ` U+16B4 | 7.01 / 7.01 | 10 | 0 | rune, forked stick |
| `ᚠ` U+16A0 | 7.01 / 7.01 | 8 | 1 | rune, slanted F |
| `⚷` U+26B7 | 7.01 / 7.01 | 10 | 0 | small old key |
| `⡗` U+2857 | 7.01 / 7.01 | 10 / 8 | 0 / 1 | dotted commit graph |

The shipped `⑂` was again the only one under 4.5:1 (this check and the mix sheet's 4.05:1; the third sheet's 4.23:1). The checker's order of those nearest a branch with dots joined by lines: `☋`, `⡗`, `☍`, `⊶`, `⧟`. Each capture took its temporary Terminal profile out again. The checker noted that the cells are 9 px wide, so the window showed about 133 columns, not the 120 asked for.

The lead put the pick to the owner as Q43, recommending `☋`, with macOS still to check for these points (the probe's third round).

## The owner's answers to Q43 to Q45 (2026-12-23)
- **Q43, the branch symbol:** "fifth row", `☍` (U+260D, OPPOSITION), after "i like the two dots ?" and the lead's question which of the three two-dot rows he meant. The lead had recommended `☋` and warned that `☍` is the smallest of them and can pass for a percent sign at real size. On Windows it comes from Segoe UI Symbol, 6.14:1 on `#f6f5f3`. macOS had not drawn it when he picked; the probe's third run does.
- **Q44:** yes. On Linux, two spaces after the icon on tool rows and after the shield.
- **Q45:** yes. On Linux, two spaces after each of the status bar's Symbol icons and after the arrow of `Repo →` and `Branch →`, so Linux follows one rule, two spaces after a symbol; the bar grows by about 7 columns there.

What he saw for Q44 and Q45: screenshots of Ptyxis 50.1 (VTE 0.84.0, font `Ubuntu Sans Mono 11`, read from the desktop's setting) and of kitty with its default font, from the third round's builder's trial run in a scratch Ubuntu 26.04.1 root on this PC. With one space, `★`, `◆`, `♜`, `✻`, `▦` and `◷` sat against the word after them in Ptyxis, and `→` against `Doofess` and `main`; two spaces cleared each. In kitty every symbol sat in one cell, and two spaces only looked roomier. The builder's reading of all three terminals it ran (Ptyxis, kitty, Alacritty): a wide symbol overflows into the blank after it, and none clips or shrinks it.

## Case pass on the version rule (2026-12-23)

The lead ran the case pass (`case-pass.md`) on the owner's version rule before any text was written: a read-only `Plan` agent, given the six decided points (a pull request that changes `plugin/` raises; agents raise the patch part only; the minor part on the owner's dated line on the spec's issue; one raise per pull request by the first plugin ticket to land; a call after the release changes nothing; claude-setup's ADR 0007 stays) and the files the rule meets, as of `Doofess/better-tui@f153ee1`. It returned 13 open cases and 5 settled ones.

**Settled by the files** (the agent's list): a manifest-only pull request raises none (ADR 0003, line 43); a dropped spec's raise goes with its branch (`CLAUDE.md`, `## Flow`); two pull requests merged at one number get a new raise (`## Flow`, the release step's last clause); no line means patch; a line on a spec that leaves `plugin/` alone raises nothing (`CLAUDE.md`, `## Tests`).

**Open, as the agent put them:**
1. A ticket with no spec (#16 landed from `i16-summary`): where is the line written, and does "one raise per pull request" apply?
2. #16 was titled `README and description:` yet changed `plugin/` and raised: does a ticket not titled `better-tui:` raise (`docs/agents/ticket-routing.md`, line 6)?
3. The builder reads only its ticket (`mod-dev.md`, step 1): does it read the spec's issue, or does the brief carry the part to raise?
4. `mod-dev.md`'s base step names the integration branch, never `main`: against what does a builder, resumed or a replacement, tell the version is already raised?
5. Tickets are built side by side (`ticket-routing.md`, line 10), so "first to land" is known only at the merge: do both raise, and who resolves two numbers, as the merger reads tickets, not the spec?
6. `main` reaches or passes the branch's number meanwhile: who raises again, counting from which `main`?
7. Who makes a raise no ticket owns: a `release missing:` finding of the review, or the new pull request of the release step's last clause? After two minor calls collide, is it 1.3.1 or 1.4.0?
8. The owner's line arrives, or is withdrawn, after the raise landed: who rewrites the number, how is a withdrawal written, and does that commit fit `pre-merge-review`'s step 8 once the reviewed head is recorded?
9. `spec-<n>-fix` opens a second pull request while the spec stays open: does the minor line count again?
10. The raising ticket is reverted, or a review fix removes every `plugin/` change: `gate.py release` skips an untouched plugin, so who removes the raise?
11. `gate.py release` passes any raise, the major part included, and `npm test` sees neither `main` nor the issue: what catches a minor raise without the line, and who raises the major part?
12. Is a release "out" at the merge or at `gh release create`?
13. Does any step ask the owner before the merge, or is the line written only when he volunteers?

**What the lead made of them.** Cases 3, 4, 5 and 6 fall away if the raise belongs to the slice's last ticket, the one the others block, which is one ticket, runs after the rest and already merges `origin/main` (`devops-manifest.md`, the `to-tickets` step): it sets the version to one step above `main`'s, and its brief says which step. That reverses the "first plugin ticket to land" of the owner's Q35, which the lead had recommended, so it went back to him as Q48. Case 12 is a fact, not a decision: the marketplace serves the repository's default branch, so a release is out at the merge to `main`. The lead also planned the rule as a ticket of its own with no spec (`Agents:`, no raise), landing before the icons' spec is implemented, as Q29 said "through a small ticket"; the icons' spec then reworks no rule file and needs no pass of its own.

**Questions put to the owner on 2026-12-23** (with the lead's recommendation):
- **Q48** (cases 3 to 6): the last ticket of a release writes the number, one step above `main`'s, and the lead's brief names the step. Yes.
- **Q49** (cases 1, 2): a change with no spec follows the same rule; the owner's line goes on that ticket's issue; what decides a raise is whether the pull request changes `plugin/`, whatever a title says. Yes.
- **Q50** (cases 6, 7): when another release takes the number first, the last ticket's builder, resumed, merges `main` and raises again; two merges at one number get a small ticket for a fresh builder. Yes.
- **Q51** (case 7): two releases both called big get 1.3.0 and then 1.4.0. Yes.
- **Q52** (case 8): a call or its withdrawal counts until the merge; the newest dated line wins; the last ticket's builder changes the number as one more fix. Yes.
- **Q53** (case 9): a follow-up fix to a release called big raises the patch part only. Yes.
- **Q54** (case 10): a raise with no other change left in `plugin/` is removed; the lead checks at the review round. Yes.
- **Q55** (case 11): the lead checks the number against the issue's line at the review round; the major part too rises only on the owner's word. Yes.
- **Q56** (case 13): no separate question each time; the summary the owner confirms before a spec names the planned number. Yes.

Also open with him from the same day: **Q46** (`BETTER_TUI_NERD_FONT=0` gives Symbol icons on the cards too; recommended yes) and **Q47** (one look at the cards' symbols in VS Code's terminal before the release; recommended yes).

## Handover of #17 and #23 (2026-12-23, evening)
Lead `better-tui-lead-2ad4`, whose session the owner opened for #12 alone. After two rounds of questions on #17's live check (seven, then an eighth) he answered: "I don't mind what you do with Cursor or VS Code because I don't really use them myself. As for updating VS Code, I can only do it when I'm home. And ultimately, this session was only open to update the README, so I think we can close it." Nothing needed him to update VS Code: the eighth question was what the script does once VS Code has updated itself.
- What this session landed: #12 (the README, 1.2.3, `7cea9ed`), #16 (the one-line summary, 1.2.4, `143bdd2`), the 1.2.4 release, #20 (the release step, `f153ee1`). Doofess/claude-setup#513 was landed by that project's lead.
- #17, as it stood: nothing built; no spec, branch, worktree or pull request. Its design is on the ticket (the comments of 2026-12-23: "The design after two rounds", the macOS and Linux addition, the owner's answers that macOS and Linux are in and that the live check learns to open a test VS Code window). The live check's own design, with two case passes worked in, is [its page](2026-12-23-vscode-live-check-design.md); part E3 changes #17's part 1 (a window started with its own data folder is found).
- #23, as it stood: open, `needs-triage`, not built. The owner accepted its first shape ("Yes to both"); its case pass left [30 cases](2026-12-23-scout-rule-case-pass.md), and the reshaped rule (the design page's part B) was offered and not answered. SIM [0068](../sim/0068-a-scratch-profile-does-not-isolate-another-app.md) attempt 1 and [0009](../sim/0009-guard-reach-has-gaps.md) attempt 7 carry it.
- What his words settle, and what they do not: they answer the questions on his own VS Code and Cursor (the taskbar jump list, the stop of the scratch `Code.exe`, a scratch Cursor, the script's windows, a newer VS Code) and lower what #23 guards; a lead may read them as leave there. They answer neither whether the rule takes the reshaped form, nor whether #17 is a big feature (the minor part of the version) or polish (the patch part: the first lead relayed his rule of that day). Ask those two before the spec.
- Next, for whoever takes #17: those two answers; then cue `to-spec` (both case passes are done); the clash check and the manifest-only pull request (`session-cards-terminal-background`, `session-cards-nerd-font-detection` and `better-tui-theme-mismatch-hint` changed; `dev-live-check-vscode-window` new; `dev-live-check-stop-demo` and `dev-roster` changed); `to-tickets` with the mode's ticket blocking #17's last one; then `implement-spec`. The README and manual text goes through the writing Project.
- Left on the PC: this session's scratchpad (1.2 GB, the scratch VS Code and Cursor profiles of the three rounds under `vsc17`, `vsc17-cursor`, `vsc17-themes`, `vsc17-unix`), which the owner was told of; six scratch folders in VS Code's recent list and its taskbar jump list, both his VS Code's next start or a click removes; an empty marker in `~/.cursor/projects`; an empty project folder under `~/.claude/projects` whose name ends `vsc17-cc-q4`. No process, worktree or branch of this session was left; the worktrees listed that evening were the first lead's.
- 2026-12-23, later: on the owner's word ("clear the temp folders") the lead removed the scratch VS Code and Cursor profiles (`vsc17\inst`, `vsc17-cursor\inst`) and the downloaded VS Code source (`vsc17-unix\dl` and `tree`) from its scratchpad, 1.2 GB. The scouts' scripts, logs and pictures stay there, 7 MB, with the lead's own notes; the notes' pointers to `inst` folders and to the downloaded source no longer resolve.
- 2026-12-23, last: the owner said "Just send whatevers left to the other lead session that is currently open and working". The lead sent this handover to `better-tui-lead-eefa` by message, with his words, and told it to confirm with him if it wanted them from him; that lead had not answered when this session closed.
- 2026-12-23, after the handover: asked the two open points once more, the owner answered "yes. and everything is polish until i say otherwise". So the rule of Doofess/better-tui#23 takes the reshaped form (an agent opens another app only through the live check's script), and #17 raises the patch part of the version, as everything does until he says otherwise (Doofess/better-tui#24, the first lead's ticket, holds the rule). Recorded on #17, #23 and #24 and sent to `better-tui-lead-eefa`. Nothing was left open with him on #17.
- Told to the owner and not answered: a release carries the README's whole Update section, one paragraph more than 1.2.4's; it stands as merged.

## The owner's answers to Q46 to Q57 (2026-12-23, evening)
His message: "For Q46, of course, I want the symbols in the cards as well. The Ubuntu icons look great. I like those. Recommended on the rest of them".
- **Q46:** yes. `BETTER_TUI_NERD_FONT=0` gives Symbol icons on the cards as on the bar; there is no switch for cards without icons.
- **The Linux symbols** (`⇄`, `◆`, `♜`, two spaces after each): he saw them in Ubuntu's own terminal on GitHub's runner and likes them.
- **Q47:** yes. One look at the cards' Symbol icons in VS Code's terminal before the release.
- **Q48 to Q56, the version rule's open cases:** each as the lead recommended (the section above lists them). In short: the slice's last ticket writes the number, one step above `main`'s, the step named in its brief; a change with no spec follows the same rule, its line on the ticket's own issue, and the diff decides a raise, not a title; when `main` takes the number first, the last ticket's builder merges `main` and raises again, and two merges at one number get a ticket for a new raise; two releases both called big get 1.3.0 and then 1.4.0; a call or its withdrawal counts until the merge, the newest dated line winning; a follow-up fix to a big release raises the patch part; a raise with no other plugin change left is removed; the lead checks the number at the review round, and the major part too rises only on his word; no separate question per release, the summary before a spec names the planned number. Q48 replaces the "first plugin ticket to land" of Q35.
- **Q57:** yes. The lead `better-tui-lead-eefa` takes #17, with #23 beside it, once the cards' Symbol icons release is out, and then asks him #17's two open questions (big feature or polish; the shape of #23's rule). The other lead, `better-tui-lead-2ad4`, had closed that evening and handed both over (the section "Handover of #17 and #23" above).

## The version rule's ticket, and a look in VS Code (2026-12-23, evening)
- The lead filed the version rule as Doofess/better-tui#24 (`Agents:`, no spec, no raise), its body holding the rule in seven points and its one comment the owner's decisions Q34 to Q37 and Q48 to Q56. Its integration branch `i24-version-rule` was cut from `main` at `f153ee1`, and a `mod-dev` builder was started on it.
- For Q47 the lead sent an engine-scout on one freehand probe: the fourth sheet's prototype (`worktree-agent-acff9fbcdcba6537f` at `482a5f9`) in a scratch VS Code window, dark and `Light Modern`, by the method of the other lead's rounds that day. It ran before the spec so that a symbol VS Code draws badly could still change.
- The lead noted on #17 and #23 that the owner had given it both.

## The owner confirms the first release (2026-12-23, evening)
Q58: the lead put the whole of release 1 to him (the cards' Symbol icons where no Nerd Font is recognised, the set as picked, the Linux set and its two spaces, `☍` for the bar's branch, `BETTER_TUI_NERD_FONT=0` giving Symbol icons everywhere, the notebook pencil, the docs and the decision record, the checks, version 1.2.5 as polish; the font line and the README's font section left for release 2 after #17). His answer: "yes". The lead held the `to-spec` cue for the VS Code look's result.

The same evening the closed lead `better-tui-lead-2ad4` relayed two answers he gave it on #17 and #23: "yes. and everything is polish until i say otherwise" (agents open another app only through the live check's script; #17 raises the patch part). The lead told him it would go by that relay, and he did not correct it.

## The Symbol icons in VS Code's terminal on Windows (2026-12-23, evening)

Source: an `engine-scout`'s note, `shared/notes/claude-code/2026-12-23-vscode-terminal-symbol-icons-2.1.357.md` (four rounds). The owner had agreed to one look in VS Code (Q47).

- On 2026-12-23 the scout opened the prototype's sheet (`Doofess/better-tui`, local branch `worktree-agent-acff9fbcdcba6537f` @ `482a5f9`, never pushed) in a scratch VS Code 1.151.1 window on the owner's PC, Claude Code 2.1.357, dark and `Light Modern`. Three more runs printed candidate rows as plain text, with no Claude Code session.
- Observed: every symbol of the set was drawn, none as a box, none cut. Four card symbols were squeezed to under one cell: `⌘` (command), `⌸` (read), `⊕` (web), `⬢` (subagent). So were three of the status bar's, shipped in 1.2.4 (`Doofess/better-tui@f153ee1`): `◷`, `▦`, `◴`.
- Cause, read in xterm's WebGL addon inside VS Code 1.151.1 and confirmed by a run with `terminal.integrated.rescaleOverlappingGlyphs` off (its default is on): a one-cell glyph above U+00FF whose ink is wider than one and a half cells is squeezed to the cell. U+2600 to U+26FF and U+2700 to U+27BF are exempt, so those spill into the next cell instead. The terminal font was Consolas, 14 px, a 7x17 cell. Two spaces after a symbol do not stop the squeezing.
- With one space after it, `✎`, `★` and `⛊` ended 2 to 3 px before the word; with two, 9 px or more.
- On macOS the same day's probe (`better-tui/2026-12-23-symbol-fonts-macos-ubuntu.md`) measured those seven symbols at 0.97 to 1.23 cells under Menlo, VS Code's default there, below the rule's one and a half. Inferred: not squeezed on a Mac. VS Code on a Mac and on Linux was not looked at.
- Stand-ins seen clean at one cell (Consolas holds them): `► » § ≡ □ ¶ ○ Φ ¤ ● ■ ◊ ♦ ◘ ☻ ∞ τ #`. Stand-ins from the exempt block, seen whole and clear of the word at two spaces: `❖ ➤ ❱ ➜ ✦ ✱ ☛`, `☰ ☷ ☲ ❏ ❐ ❑ ❒`, `☉ ✪ ❂ ⚇ ⛒ ☸`, `☗ ⛋ ⚉ ♟ ⚑`, `⚆ ☽`, `⚃ ⚅ ⛶`, `✇ ⚲ ⛭`. None was drawn as a colour emoji.
- `●` is the engine's own marker for the assistant's text, so the lead did not recommend it for a card.
- Left on the PC by the first run, which needed a real Claude Code session on the owner's `~/.claude`: two project entries in `~/.claude.json` and their folders under `~/.claude/projects/`, for `C:\dev\livecheck-scratch\better-tui-lead-eefa\sym-dark` and `sym-light`. VS Code rewrote its jump list file `1ced32d74a95c7bc` in each run. The owner was told the same evening.
- The scout's harness stayed in the lead's scratchpad (`vsc-sym\`, `vsc-sym3\`): temporary.

Put to the owner the same evening, not yet answered when this was written: Q59 (stand-ins only in VS Code, Cursor and Devin Desktop on Windows), Q60 (two spaces after every symbol there), Q61 (fix the status bar's three in the same release), and the picks themselves.

## #24's builder stopped before committing (2026-12-23, evening)

The `mod-dev` builder of Doofess/better-tui#24 ended with its five edited files uncommitted and no final report; its output file was empty. Its worktree was still there (`git worktree list`), so the lead resumed it to run the suite, commit and report.

## The owner's answers to Q59 to Q69 (2026-12-23, late evening)

The owner's words: "For web search use a looking glass icon if there is one in the set, whenever the globe icon isn't. For the 5h window we could also use an hourglass icon if there's one available in the set. I didn't call any change 'big' yet. Let's clear things up about the version bump. New features will bump it after the first point. Just like a big tech company would do, e.g. Claude Code own versioning pattern. And recommend for the rest of them." Then, to Q69: "Lets do it like it is in Claude Code".

- **Q59 yes.** The stand-ins apply only in VS Code, Cursor and Devin Desktop on Windows; every other terminal keeps the picks. The spec notes VS Code on Linux as unchecked.
- **Q60 yes.** Two spaces after every symbol in those terminals on Windows, as on Linux.
- **Q61 yes.** The status bar's three squeezed symbols are fixed in the same release.
- **Q62 to Q65.** Command cards and "You ran": `❖` (U+2756) for `⌘`. Read: `☰` (U+2630) for `⌸`. Web fetch: `Φ` (U+03A6) for `⊕`. Web search: the magnifier `⌕` (U+2315), the owner's own pick, which file searches already use; both rows say "Searched", so there the two differ only by what was searched, and the lead told him so. Subagent rows: `♦` (U+2666) for `⬢`.
- **Q66.** 7-day meter `☷` (U+2637), session time `✇` (U+2707). 5-hour meter: an hourglass if one draws well, else `☉` (U+2609); a fifth sheet was being taken when this was written. The bar's Symbol icons carry no character with the Emoji property (`plugin/hooks/bar.ts` at `Doofess/better-tui@f153ee1`, the comment above `SYMBOLS`), which rules out U+231B and U+23F3.
- **Q67 and Q68 yes**, and **Q69 (b)**: the version rule of Doofess/better-tui#24 stands. The lead had read "New features will bump it after the first point" as a change and asked. Fact put to him: Claude Code's changelog on 2026-12-23 held 469 releases, 291 of them in 2.1 (up to 2.1.357), and its minor part had changed three times; 273 of the 469 release notes add something new. He chose that pattern: nearly every release raises the patch part, and the minor part moves only on his call.

## #24 after its build (2026-12-23, late evening)

- The builder reported `worktree-agent-a6b84924a48e9bdea` at `8f7f34d` green (518 plugin tests, 149 Node with 1 skipped, 137 guard tests with 1 skipped, Biome clean, three validates). It had stopped earlier only because `npm test` queued about 30 minutes for the machine-wide lock and its turn ended first.
- It brought back five open cases. The lead settled three from the owner's earlier answers and the owner answered two (Q67, Q68); all five are a dated comment on the issue. The builder was resumed to write them in.
- Friction: the builder saw at least six of claude-setup's runs take the machine-wide lock ahead of its own, so the lock is not first come, first served. Not yet offered as a SIM attempt.

## The owner's answer to Q70, and the icons release ready for its spec (2026-12-23, late evening)

- The scout's fifth sheet (its note's fifth round) showed two hourglasses that take one cell in VS Code's terminal on Windows, unsqueezed and monochrome: `⧖` (U+29D6) and `⧗` (U+29D7). U+231B and U+23F3 took two cells, in colour, or monochrome with U+FE0E but still two cells.
- Q70, the owner's words: "Only in where the ◷ isn't available". So the 5-hour meter's hourglass is drawn only in VS Code, Cursor and Devin Desktop on Windows; every other status bar keeps `◷`. The lead had recommended the solid `⧗` and he named no other, so the solid one stands.
- With that, nothing was open on the icons release. The stand-in set for those terminals on Windows: cards `❖` command, `☰` read, `Φ` web fetch, `⌕` web search, `♦` subagent; status bar `⧗` 5-hour, `☷` 7-day, `✇` session time; two spaces after every symbol. Planned number 1.2.5. The lead cued `/mattpocock-skills:to-spec`.

## #24's review round, the owner's animation question, and two open questions (2026-12-23, late evening)

**The owner's answers.** Q69: "Lets do it like it is in Claude Code", so the rule #24 already held stands (the patch part for nearly every release, the minor part only on his call). Q70: the hourglass "Only in where the ◷ isn't available", so `⧗` (U+29D7) stands for the 5-hour meter only in VS Code, Cursor and Devin Desktop on Windows.

**The owner typed `/mattpocock-skills:to-spec`** for the icons release. The draft spec was written in the lead's scratchpad and is not published as of this note. Two questions were put to him first and are unanswered:
- Q71, the test seams: the plugin's own suite, the Symbol icons' rule test widened to every icon, the live check in Windows Terminal dark and light, and one look in VS Code's terminal. No new seam.
- Q72: the lead's own recommendation for the agent row in the VS Code family, `♦` (U+2666), has Unicode's Emoji property, which the Symbol icons' rule and `plugin/tests/bar.test.tsx` ("each Symbol icon is one code point with no Emoji property", at `Doofess/better-tui@f153ee1`) forbid. A node check of every picked symbol found it the only one. The lead recommended `☗` (U+2617) instead.

**The owner asked** "Is there a way to make the fable text, xhigh text and max text animated ?". As of `Doofess/better-tui@f153ee1` the three are still frames of the `/effort` picker's animations, by his own answer Q83 of 2026-12-14 (`better-tui/2026-12-06-light-mode-and-mod-status-bar.md`); the reason is not recorded. An engine-scout was sent to find how the engine animates them, whether the status bar and the agent rows can redraw on a timer, and what that costs in CPU at 250 ms and 125 ms against the still bar. Its report had not arrived when this note was written.

**#24's build.** The builder wrote the five cases in and reported head `2494768`. `npm test` was green only on its third whole run: `tests/live-check-capture.test.mjs` failed twice with "the second turn did not end within 90 s" and passed alone. Filed as Doofess/better-tui#25 (`needs-triage`). The merger merged the branch into `i24-version-rule` at `7fa9081` and pushed; the pull request is Doofess/better-tui#26.

**The review round on `7fa9081`** (the built-in `/code-review high` and Matt's two axes). Seven findings were confirmed against the files and sent back to the builder; none changes a decision of the owner's:
1. The builder's Version step checked `git diff origin/main...HEAD -- plugin` before merging the integration tip, so a `plugin/` change that sat only on the integration branch was invisible and the step dropped a raise the lead had asked for. Confirmed in a scratch repository: the three-dot diff listed only the version file before the merge of the integration branch, and both files after it.
2. "Unless the raise is what the ticket itself asks for" read two ways, as ticket routing puts the raise in every last ticket's criteria.
3. "The issue the pull request closes" left out a spec the pull request only refers to while a ticket waits on a live check.
4. "The slice's last ticket" had no answer for a `spec-<n>-fix` pull request, and "slice" also names one ticket in ticket routing.
5. The rule did not say whose `Version:` line counts; the repository is public.
6. "The summary the owner confirms" named no step.
7. The Version step set the number before saying when to leave it, had no Done line and no reason beside its refusal.

Left unchanged, each checked: the ADR restating each reader's part (#24's acceptance criteria 1 and 4 ask for it) and the patch part as the default when a brief names no step (criterion 3).

**The builder's own question**, whether a `Version: patch` line on one issue may cancel an older minor call on another issue of the same pull request: the lead answered yes, as the call is about the release and Q68 says the newest line wins across the issues.

## The scout's answer on animation, and #24's fixes (2026-12-23, night)

**Animation.** The engine-scout reported on 2.1.357: all three sites can be animated (the status bar, an Agent row in the transcript, an agent row in the task list). The facts are in `shared/claude-code-engine-facts.md`, "What a mod can animate, and where", from the note `shared/notes/claude-code/2026-12-23-animating-fable-xhigh-max.md`. What bears on a decision:
- The status bar can move only by a full redraw on a timer, and it cannot tell whether the window is focused or motion is reduced. Measured on an idle session: 0.6% of one core still, 2.6% at four frames a second, 4.7% at eight.
- The agent rows can pause when the window loses focus; their cost was not measured.
- The engine animates xhigh and max in its `/effort` picker at about 112 ms a step, and no model's name anywhere, so a moving gold for Fable would be this plugin's own design.
- Doofess/claude-setup#322 on 2026-12-14: the owner's Q82 asked for live effects "if the mod can draw them", light; his Q83, 13 minutes later, replaced it with still frames. No reason is recorded.

The probes ran in this repository's folder on the real config, so they left transcripts in `~/.claude/projects/C--dev-better-tui/`; `settings.json`, the known marketplaces and the theme files were unchanged (same sha256 before and after). The harness is in the lead's scratchpad, `anim-probe`.

**Side finding, filed as Doofess/better-tui#27** (`needs-triage`): the unmodified plugin at `f153ee1`, started with `--model opus --effort xhigh` and idle, showed no effort piece on the status bar. Seen once.

**Friction.** `engine.mjs --types` crashed with EPIPE when its output was piped to `head` (the scout's report).

**#24's fixes.** The builder fixed the seven findings in `33c566e` (`npm test: OK` on its first run); the merger merged them into `i24-version-rule` as `b48f4dd`, same tree. The reviewed head `7fa9081` was recorded on Doofess/better-tui#26 with the fixes pending, and the pull request's description gained `Refs #25`.

## #24 merged (2026-12-23, 18:16 UTC)

Doofess/better-tui#26 merged as `Doofess/better-tui@ee69c42`, closing #24. From that commit on, `CLAUDE.md`, `.claude/agents/mod-dev.md`, `docs/agents/ticket-routing.md` and ADR 0003's 2026-12-23 update hold the version rule the owner decided: the patch part for every release unless he calls it bigger, written once by the pull request's last ticket. `plugin/` was untouched, so no version rose and no GitHub release was owed (1.2.4 stayed Latest).

- The review's record and the fixes' record are comments on the pull request: reviewed at `7fa9081`, fixes recorded at `b48f4dd`. CI was green on `b48f4dd` on all three systems before the merge.
- The merge command waited 9 minutes for the machine-wide lock. While it waited, the lock passed from one claude-setup test run (pid 38224, since 20:06) to another (pid 24188, since 20:11): a second sighting that the lock is not first come, first served.
- After the merge the integration worktree `.claude/worktrees/i24-version-rule` and its branch were already gone when the lead went to remove them; what removed them was not looked into. The builder's worktree and branch were removed by the lead.
- Asked on the same evening and unanswered when this was written: Q71 and Q72 (the icons spec), Q73 and Q74 (whether to animate Fable, xhigh and max, and whether only while a turn runs).

## The owner's answers to Q71 to Q74, and the icons spec published (2026-12-23, night)

The owner answered "yes to all" to the four open questions:
- **Q71**: the test plan for the icons release stands: the plugin's own suite at its standing seam, the Symbol icons' rule test widened to every icon, the live check in Windows Terminal dark and light, one look in VS Code's terminal. No new seam.
- **Q72**: the agent row's stand-in in VS Code, Cursor and Devin Desktop on Windows is `☗` (U+2617), not `♦`; the no-emoji rule stays.
- **Q73**: the animation of Fable's gradient, xhigh's shimmer and max's rainbow is to be built, as a release of its own after the icons release.
- **Q74**: they move only while a turn runs, and stay still while the session waits.

He also asked "does the effort picker also takes resources like that ?". The scout was resumed to measure the `/effort` picker open on xhigh and on max, by the method of its cost table.

**The icons spec** is Doofess/better-tui#28, "better-tui: Symbol icons on the session cards" (`ready-for-agent`), published from the draft with `☗` in. Its manifest-only pull request is Doofess/better-tui#29, cut from `Doofess/better-tui@ee69c42`: `better-tui-symbol-icons`, `session-cards-hint-shield` and `session-cards-tool-rows` take the pointer `#28` at their status, `session-cards-no-nerd-font` becomes being removed, and two features decided without a slice go in as planned, `better-tui-nerd-font-suggestion` and `better-tui-animated-effects`. The clash check before it found no pointer on `main` and no open manifest-only pull request.

**For the animation's own grilling, still to come:** speed, how Fable's gold moves (the engine animates no model's name), reduced motion, and whether agent rows move too. One fact for it: on 2026-12-19 the owner had the earlier pulse on Fable agent rows removed (Doofess/claude-setup#407: "instead of the flashing purple on fable agents change it to be constant red"), so a flash is what he turned down then; the manifest keeps it as `session-cards-fable-neon`, removed.

## The manifest pull request's review round, #30, and the owner on animation cost (2026-12-23, night)

**The manifest-only pull request for #28** is Doofess/better-tui#29 (branch `manifest-spec-28`). Its one review round ran on `45f712c`: the built-in `/code-review high` raised one finding and withdrew it (it had read this page before commit `d4586d9` held the answers to Q73 and Q74), Matt's Spec axis found nothing, and his Standards axis raised four judgement calls. Two were fixed in `20c2f62`: the two planned entries' `does` read in the present and now say what the feature will do, as the planned fixture in `tests/manifest.test.mjs` does; the suggestion's `decided` names the points of the plan it cites. Two were not changed: the pointer set (the manifest keeps the icons as entries of their own, and the seven card and status bar entries the reviewer named record no icon, so each `does` stays true), and a `decided` with no issue for a feature decided without a slice. `npm test: OK` and the three validates passed on `20c2f62`; the record comments are on the pull request. Not merged when this was written: it waited on GitHub's checks.

**For #28's last ticket**, from the Spec axis: the removed entry `statusbar-labels` names `session-cards-no-nerd-font` as what replaced it, and #28 removes that entry in turn.

**Doofess/better-tui#30** (`needs-triage`): on 2026-12-23 the owner typed a better-tui request into claude-setup's lead session by mistake, "i would also like to add to the status bar the cache's status in %", and that lead filed it, built nothing and told this session. As of `Doofess/better-tui@ee69c42` the plugin reads each response's `cache_read_input_tokens` and `cache_creation_input_tokens` for the agent rows' token counts and draws no cache figure on the status bar. Put to the owner as Q75: (a) the time left before the prompt cache expires, as a meter; (b) the share of the last request read from the cache; (c) both. Recommended (a), with a scout to check first whether a mod can know which lifetime applies. Unanswered when this was written.

**The owner on the animation release**, 2026-12-23, after the cost figures: "Try and make the animations as efficent in resources as we possibly manage". The lead takes it as a requirement of that release's spec, to weigh in its grilling beside Q74 (moving only while a turn runs).

**The owner typed `/mattpocock-skills:to-tickets`** for #28. The scout's measurement of the `/effort` picker's own cost had not come back: its run ended with no report and no picker section in its note, and the lead resumed it.

**Peer sessions seen** by `ListAgents` that night: `claude-setup-lead-d83a`, and `better-tui-b8`, which is no lead by its name.

## The `/effort` picker's cost, and the breakdown put to the owner (2026-12-23, night)

**The scout's answer to the owner's question** ("does the effort picker also takes resources like that ?"), on 2.1.357: yes, less. An idle session with the picker left open used 1.3% of one core on xhigh and 1.8% on max, against 0.3% still (60 s, three runs each); the figures and the method are in [the engine facts](../shared/claude-code-engine-facts.md), "What a mod can animate, and where". Its first resumed run ended without a report and was resumed again. One change it saw that it did not make on purpose: `claude-plugins-official.lastUpdated` in `plugins/known_marketplaces.json` became 2026-12-23T20:04:47Z during the runs (inferred: the marketplace's background refresh); `settings.json` and the theme files kept their sha256.

**The breakdown of #28 put to the owner** (seven tickets, four waves), unanswered when this was written: (1) Symbol icons on the prompt card, the command cards and the hint line, with the one icon set, the switch and `☍` (closes #22); (2) the tool rows, blocked by 1; (3) the agent rows, blocked by 1; (4) the Linux variant, blocked by 2 and 3; (5) the variant for VS Code, Cursor and Devin Desktop on Windows, with the one look in VS Code's terminal, blocked by 2 and 3; (6) the decision record, unblocked; (7) the manual's icons section, the live check, the manifest's end and 1.2.5, blocked by all. Q76: seven tickets or five (recommended seven). Q77: one picture of the cards with Symbol icons in the manual (recommended yes).

**Checked for the breakdown**, as of `Doofess/better-tui@ee69c42`: the README's lines on icons (its "Icons or Words" section and the `BETTER_TUI_NERD_FONT` line) stay true after the release; the manual's lines 87 to 93 say the cards draw no icons without a Nerd Font and name `⑂`, so they are rewritten, through the owner's writing Project.

## The manifest pull request merged (2026-12-23, 20:14 UTC)

Doofess/better-tui#29 merged as `4ea8336` after GitHub's checks passed on Windows, Ubuntu and macOS at `20c2f62`; the clash check run again just before found no pointer on `main` and no other open pull request. As of `Doofess/better-tui@4ea8336` the manifest holds four `#28` pointers (`better-tui-symbol-icons`, `session-cards-hint-shield`, `session-cards-tool-rows`, and `session-cards-no-nerd-font` as being removed) and two planned entries with none (`better-tui-animated-effects`, `better-tui-nerd-font-suggestion`). `plugin/` is untouched, so no release. The merge waited about two minutes on the machine-wide lock, held by a claude-setup test run. The manifest worktree and its branch were gone once the merge command returned, as the integration worktree was after #26: seen twice with the squash merge's `--delete-branch`, cause not looked into.

## The owner's answers to Q75 to Q77, #28's tickets, and his question on partial redraws (2026-12-23, night)

**The owner**: "recommended on the open questions". So:
- Q75 (Doofess/better-tui#30): the cache's status is the time left before the prompt cache expires, as a meter that drains. A scout first checks whether a mod can know which lifetime applies; the answer is a comment on #30, which stays `needs-triage`. No manifest entry yet: it rides as planned in the next spec's manifest-only pull request once the engine fact shows it can be built.
- Q76: seven tickets, four waves.
- Q77: one picture in the manual, the session cards with Symbol icons on a dark background, taken by the live check at the last ticket. It is not in #28's body; a comment on #28 records it.

**#28's tickets**, published as its sub-issues with GitHub's blocking edges: #31 (the prompt card, the command cards and the hint line, with the one icon set, the switch and `☍`; fixes #22), #32 (the decision record), #33 (the tool rows, blocked by #31), #34 (the agent rows, blocked by #31), #35 (the Linux variant, blocked by #33 and #34), #36 (the variant for VS Code, Cursor and Devin Desktop on Windows, blocked by #33 and #34; its builder reports "needs a look in VS Code"), #37 (the manual, the end-to-end check, the manifest's end and the version; blocked by all, labelled `ready-for-human` until the text returns from the owner's writing Project). Each ticket that alters a manifest entry carries the criterion; #37 also re-points the removed `statusbar-labels` at `better-tui-symbol-icons`. The step check on `.claude/agents/mod-dev.md` at `Doofess/better-tui@4ea8336` found both steps (2, Base; 8, Merge the integration tip).

**The owner asked** whether the plugin can redraw only the part of the status bar that changed, as Claude Code does. Known from the scout's note of the same day: the engine already writes only the changed cells to the terminal (a redraw wrote two cells, 47 to 70 bytes); what repeats per frame is the plugin's whole status bar hook and the engine's render pass. A fresh engine-scout was sent to measure the engine's floor for a mod's status line redraw, the real bar with its laid-out line kept between frames, whether part of a `StatusLine` can redraw alone, and whether a mod's Text can select the engine's own animated modes (`autoAccept-shimmer`, `rainbow-animated`). Not back when this was written.

**The advisor** was switched to Opus for the project before the `implement-spec` cue; it goes off when the run ends.

## The scout's answer on partial redraws (2026-12-23, night)

On the owner's question whether the plugin can redraw only the part of the status bar that changed: no. On 2.1.357 a mod's status line redraws as one hook; the engine already writes only the changed cells; a redraw costs about 2.5 ms of CPU whatever the bar holds; the plugin's own layout was already cached, so cutting its work saved nothing clear; and no engine-run shimmer or rainbow is reachable from a mod. The figures are in [the engine facts](../shared/claude-code-engine-facts.md), "What a mod can animate, and where". What is left to make the animation cheap is the frame rate and when it runs: at 2 frames a second the bar measured 1.0% of one core against 0.4% still, at 4 frames a second 2.05%. For the animation's grilling.

**Seen in that run:** Claude Code stopped the scout's first background run "for low system memory"; the scout ran the last three measurements afterwards, with 7.7 GB free. The PC ran several sessions and a claude-setup test run that evening.

## The build starts, the owner's own pull request, and the cache's engine fact (2026-12-23 night to 2026-12-24)

**Spec #28's build** has its own page from here: [spec #28](2026-12-23-spec-28-symbol-icons.md).

**The animation's next round** went to the owner as Q78 to Q82 (a prototype to watch at 2, 4 and about 9 frames a second; how Fable's gold moves; agent rows still; off by Claude Code's reduced-motion setting and a `BETTER_TUI_MOTION=0` switch; back to the designed still frame when a turn ends or Claude asks something). Unanswered when this was written.

**Doofess/better-tui#38**, the owner's own pull request from GitHub's web editor (2026-12-23, 21:53 UTC): the README's first sentence, "displays more information in the status bar" to "displays more information to the session". Its checks passed. As of `Doofess/better-tui@4ea8336` the same sentence is the `description` in `plugin/.claude-plugin/plugin.json` and in `.claude-plugin/marketplace.json`, and no test holds the three together. Put to the owner as Q83: (a) he merges it and the two descriptions follow in #37; (b) the same with "in the session"; (c) the descriptions stay. Recommended (b). Unanswered when this was written.

**The cache meter's engine fact** (Doofess/better-tui#30), from the scout on 2.1.357: a mod reads the prompt cache's lifetime, expiry time and warmth from `$.session.usage().promptCache`, so the owner's choice (the time left, as a meter) can be built. The facts are in [the engine facts](../shared/claude-code-engine-facts.md), "The prompt cache, as a mod sees it"; a comment on #30 holds what the design must take in. Its design questions wait for the owner's answers on the animation.

**Friction, third sighting:** `engine.mjs --types | head` crashes with EPIPE (the scout's report).

## The owner answers Q78 to Q84 (2026-12-24)

His words: "recommended on all open questions". What that settled:

- **Q78** (the animation): a prototype to watch, at 2, 4 and about 9 frames a second, with Fable's gold, xhigh and max each moving; he picks the speed and the style from it.
- **Q79**: Fable's gold moves as a lighter sheen sliding through the letters, shown in the prototype beside one lighter letter walking along the name.
- **Q80**: agent rows stay still; only the status bar moves.
- **Q81**: on by default; still when Claude Code's own reduced-motion setting is on, and `BETTER_TUI_MOTION=0` turns it off.
- **Q82**: when a turn ends the bar returns to the designed still frame, and a permission prompt or a question counts as waiting, if the plugin can tell (a scout checks).
- **Q83** (Doofess/better-tui#38): the one-line summary reads "A Claude Code plugin that displays more information in the session and gives the whole terminal window better, more intuitive visuals." in the README's first sentence, the plugin's `description` and the marketplace entry's. #38 stays his to change and merge; the two descriptions ride in Doofess/better-tui#37, recorded there.
- **Q84** (spec #28): `☰` and `☷` stay in the VS Code variant, written with one space after them and counted as two cells; recorded on Doofess/better-tui#28 and #36. See [spec #28](2026-12-23-spec-28-symbol-icons.md).

Sent out on these answers: a `mod-dev` prototype of the animation, and an engine-scout on what a mod's status line can know of a turn running, a prompt waiting and the reduced-motion setting.

## The cache meter's design round (2026-12-24)

Asked as Q85 to Q92 once the engine fact was in; the owner answered "yes to all". The decisions are in a comment on Doofess/better-tui#30 (2026-12-24): the share of the lifetime left as a percent with the time until expiry (`62%  → 37m`); colours the reverse of the other meters, dim once expired; right after the context meter; in a narrow window its time drops with the reset times and the meter first of the meters; absent while Claude Code gives no reading; the main conversation's cache only.

Open: its symbol (Q91: a sheet of candidates in Windows Terminal, dark and light, for him to pick from), then his confirmation of the whole.

**The order after the icons release** (Q92): the VS Code live check (Doofess/better-tui#17 with #23), the font suggestion, the cache meter, the animation; each its own release.

The feature has no manifest entry yet: it rides as planned in the next spec's manifest-only pull request.

**Also on 2026-12-24:** GitHub's About line for the repo was found to hold the one-line summary too, a fourth place beside the README, the plugin's description and the marketplace entry. The lead told the owner it changes it when 1.2.5 is published.

## The animation's prototype (2026-12-24)

A `mod-dev` built a throwaway prototype on branch `worktree-agent-a64092423ad1f44b8`, head `790a709`, from `Doofess/better-tui@4ea8336`, never to merge. The owner starts it himself: `claude --plugin-dir` with that worktree's `plugin` folder; a `claude -p` probe logged that a `--plugin-dir` copy of better-tui overrides the installed one. In it a digit in the empty prompt switches: `0` still, `2`, `4`, `9` frames a second; `1` a sheen through the gold, `3` one letter walking; `5` xhigh, `6` max; `/proto 9 walk max` does the same. One timer writes one value per frame, only the moving letters are rebuilt, and the still mode has no timer. Not as the real one would be: it always shows Fable 5.2, moves while idle, ignores reduced motion, and leaves the pieces on the hint line still.

What the builder met: each frame moves the light by one letter, so the frame rate also sets the pace (a sheen pass takes 8, 4 or 1.8 seconds); the `/effort` picker's max uses seven colours where the bar's still frame uses four, and the prototype uses seven; the owner's installed better-tui was 1.2.2 while `main` held 1.2.4. It was not seen in a live window when handed to the owner.

## The session ends (2026-12-24)

The owner asked for a fresh session. The state of everything in flight, the spec's build and what lies outside it, is in the handoff section of [spec #28](2026-12-23-spec-28-symbol-icons.md).

## The owner on Q105 to Q108 and the animation's speed (2026-12-24)

- **Q105 to Q108** (Doofess/better-tui#43, the session time at the bar's top right), "recommended on the open ones": everything but the context meter gives way before it; flush at the right margin without its `│`; the cost does not go with it; release 1.2.6 with Doofess/better-tui#42. Recorded on #43.
- **The animation's speed**: he likes 9 frames a second, on the condition that the plugin redraws only the animated letters, as Claude Code does. The lead answered that this holds for what reaches the terminal (only the changed cells) but not for the work behind it (a mod's whole status line is redrawn each frame), with the measured cost of both ([the engine facts](../shared/claude-code-engine-facts.md), "What a mod can animate, and where"), and asked him to confirm 9 on that.
- **Fable's gold**: the sheen, Q79's recommended style, by the same "recommended".

## The animation is dropped (2026-12-24)

Told that a mod's whole status line is redrawn on every frame (only the changed cells reach the terminal), and that about 9 frames a second measured near 4.7% of one core against 0.4 to 0.6% still and 1.3 to 1.8% for Claude Code's own `/effort` picker, the owner answered: "this is too much cpu just for that so we will go with still."

- The status bar's and the agent rows' effects stay as the designed still frames. Q78 to Q82, Q97 and Q98 and the speed pick are closed with it; no `BETTER_TUI_MOTION` switch is built.
- `better-tui-animated-effects` in `devops-manifest.toml` goes from planned to removed, never built, in the manifest-only pull request Doofess/better-tui#44.
- The order after the icons release (Q92) loses its last item: the VS Code live check (Doofess/better-tui#17 with #23), the font suggestion, the cache meter. Doofess/better-tui#42 and #43 ship before them as 1.2.6.
- The prototype (branch `worktree-agent-a64092423ad1f44b8`, head `790a709`) is no longer needed. A session of the owner's own was running from its worktree when this was written (started 09:38), so the worktree stays until he closes it.
- **Doofess/better-tui#44 merged** (2026-12-24) as the commit `main` holds after `e8fde2b`. Asked as Q110 whether the entry is deleted or marked removed, the owner answered that it stays and says "its was never built and why we decided not to": `decided` holds both, with the measured figures. The round: the built-in review no findings; the Standards axis three judgement calls, two fixed (an entry id written in prose in `replaced_by`, history in `does`), the third his decision. It raises no version, so no release and no install.
- **A new report the same morning**: "clearing a session also clears all that the mod draws", filed as Doofess/better-tui#45 (`needs-triage`); an engine-scout was sent to reproduce it on 2.1.358 and 2.1.357.
- **The scout's answer on Doofess/better-tui#45** (2026-12-24, 2.1.357 and 2.1.358): `/clear` empties the plugin's `$.state` and raises no `session.start`, where alone the plugin fills its state in full; not a change of the engine's update. The facts: [the engine facts](../shared/claude-code-engine-facts.md), "`/clear` empties a mod's `$.state`". The probe ran on the owner's real config and left nine transcripts under `~/.claude/projects/C--dev-better-tui/`, its prompts in `history.jsonl` and its scratch folder `i45` in the lead's scratchpad.
