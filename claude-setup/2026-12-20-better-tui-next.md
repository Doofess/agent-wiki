# better-tui-next: the bar's repo and branch, Fable's rows, capture test fixes

Lead `claude-setup-lead-e0c0`, picking up the handoff at the end of [better-tui with a bundled font](2026-12-18-better-tui-bundled-font.md).

## The owner's decisions, 2026-12-20

- The status bar gets a separator between the repo and the branch: the bar's own ` │ ` in the text colour ("white"). The repo and the branch fall back the same way, an icon first, then a word label with its arrow: the branch's Nerd Font icon U+E0A0 again (in the meters' yellow), else ⑂ (U+2442, from the [icons note](../shared/notes/windows/2026-12-19-icons-without-nerd-font.md)), else `Branch →`. With no icons at all: `Repo → owner/name │ Branch → main`. This reverses #437's joining arrow and, for the branch, #414's word label with any font. A narrow bar cuts a label's word before the name ("shorten Branch instead of main"). Filed as #466.
- Fable's agent rows draw its name in the bar's gold gradient (static, five stops), reversing #407's red on the rows. Filed as #467.
- No better-tui version bump for these yet: "only when we will make bigger changes". As `gate.py release` (#342) refuses a mod PR to `main` without a bump, the mod tickets collect on the integration branch `better-tui-next` (cut from `Doofess/claude-setup@b3065af`) and go to `main` in one PR with one bump when the owner says.
- The docs pictures: `statusbar.png` and `statusbar-light.png` are fine but for the missing branch icon; `statusbar-narrow.png` should show the label shortened, not the name; `hint-overflow.png` is right as it is (the owner had read "hint" as something else). A Docs ticket retakes them after `better-tui-next`, with the foreground `Ran Subagent` row the handoff offered.
- Triage, in order: #429 retitled "Skills: the live-check capture tests time out under load", fix by raising the timed waits to 90 s; #447 reads the demo agent's `initialPrompt` too; both on the integration branch `capture-fixes`, #447 after #429. #451 is built last on `better-tui-next`, blocked by #466 and #467. All four `ready-for-agent`.
- Handoff leftovers: the owner had restarted Claude Code, archived the Remote Control sessions and closed the stray "Plain greeting" window. The lead removed the old `livecheck-*` temp files (30 left, not 31).

## History

- 2026-12-20: mod-dev on #466 and skill-writer on #429 started, in parallel.
