# The generic, cross-platform installer

Lead `claude-setup-lead-d83a`, from 2026-12-23. The history before this page, with every decision's date, is in [better-tui-next](2026-12-20-better-tui-next.md) (entries of 2026-12-22). The spec is Doofess/claude-setup#512, filed 2026-12-23.

## The owner's decisions, 2026-12-22

Asked by lead `claude-setup-lead-e0c0` in two rounds. Each line is the question as asked with the answer it got ("as recommended" unless said).

- **The aim.** The installer stays (reversing the same day's decision to drop it). Anyone can copy the owner's setup exactly with it, and it runs on Windows, macOS and Linux. The designer is optional.
- **G1, what is generic.** The owner: "whatever is personal values and also my personal paths" leave the installer for one config file on each PC, outside the repo, with sensible defaults: the notes wiki (optional, any repo URL); the projects folder (`C:\dev` on Windows, `~/dev` on macOS and Linux); the memory sync (optional, any synced folder); better-tui (an optional extra). The installer never sets a git identity.
- **G2, what must run on all three.** The installer and everything it puts on a PC: the global rules, skills and workflows, the plugins, the `lead` and `designer` commands, the merge gate, the guards and the machine-wide lock. The repo's own development tools, mainly the live check's window screenshots, stay on Windows until a later spec. The owner had only Windows PCs that day, with an Ubuntu PC at home soon and a Mac later.
- **G3, the language.** A rewrite in Python 3.11+, test-first, of only what the generic setup needs. `install.ps1` keeps working until the new one replaces it (I6).
- **G4, the extras.** Asked: drop the Windows Terminal profiles and start folder, the VS Code terminal colours and installing PowerShell 7. The owner declined: PowerShell 7 and VS Code are supported on every platform (I4).
- **G5, the designer.** Installed only with `--designer`, the choice remembered per PC. Its tools come through each system's package manager; one a system cannot get is named in the output, never failed silently.
- **G6, proof.** GitHub Actions CI on Ubuntu, macOS and Windows, a required check on `main`. Tests that need Windows skip on the other two.
- **G7, the roster.** All nine agents stay. `installer-dev` builds the new installer, `platform-scout` covers all three systems, `machine-checker` checks the PC it is on, and CI covers the others.
- **G8, setup for other people.** `SETUP.md`, written for an agent: clone the repo, run the installer with the options the person picks (designer, wiki, memory sync), check the result. The README links to it.
- **I1, the config file.** `~/.claude/claude-setup.json`. The first run writes it from the flags, or asks when a value is missing; later runs reuse it. It holds the paths, the wiki URL, the memory-sync folder, the designer choice and the projects.
- **I2, the commands.** `lead` and `designer` as small launchers in `~/.local/bin`, plus a `.cmd` each on Windows. The installer makes sure that folder is on PATH; no shell profile is edited.
- **I3, package managers.** winget on Windows, Homebrew on macOS, apt on Ubuntu and Debian. On any other Linux the installer prints the tools to install by hand.
- **I4, terminal and editor.** PowerShell 7 installed on all three; VS Code's terminal settings applied on all three; Windows Terminal profiles on Windows only; no terminal-app step on macOS or Linux.
- **I5, Python.** `SETUP.md` has the agent install Python 3.11 or later first; the installer stops with a clear message on an older one.
- **I6, the move.** Built beside `install.ps1` and proven on Windows first (the owner's PC and CI), then on Ubuntu (CI, and the home PC when ready); macOS by CI alone until there is a Mac. `install.ps1` is removed once the new one passes on Windows on the PC and in CI. `-Check` becomes `--check`.
- **I7, tests.** They install into a scratch home, never the real one, and run in CI on all three.

Order: this spec after spec #500 (done 2026-12-22), then Doofess/claude-setup#497 (the lead and roster as a project plugin).

## The owner's decisions, 2026-12-23

Asked by lead `claude-setup-lead-d83a` after the case pass (31 cases), in one round. The owner: "I'm with you lets go", so every line stands as recommended. Where a line below narrows a decision of 2026-12-22, this one holds.

- **N1, PATH (narrows I2).** On Ubuntu and Debian `~/.local/bin` is picked up at the next login. On macOS, when the folder is not on PATH, the installer asks, then adds one marked line to the shell profile. Windows keeps the PowerShell profile block `install.ps1` writes.
- **N2, sudo (narrows I3).** The installer never runs `sudo`. It prints the exact commands, vendor repositories included, for the person to run, and does everything else; the check fails until those tools are there.
- **N3, VS Code (narrows G4, I4).** One setting only: PowerShell 7 as VS Code's default terminal on Windows. macOS and Linux keep their own shell. (`install.ps1` at `Doofess/claude-setup@a80fa6e` set none; it only took back retired colours.)
- **N4, the designer (narrows G2, G5).** Its work off Windows is a spec of its own, after Doofess/claude-setup#497. Until then `--designer` works on Windows and says "not supported here yet" elsewhere.
- **N5, this repo on Ubuntu.** Its lead, agents and guards run there too, except the live check and the live-checker, Windows-only for now.
- **N6, permission settings.** The setup agent explains three template settings (bypass permissions, the skipped danger prompt, Remote Control at startup) and asks. A "no" is saved in the config, and later runs respect it.
- **N7, an existing setup.** The first run stops and lists the files it would replace that it did not write; it goes on only with an explicit flag, and still makes a backup.
- **N8, no terminal.** With a value missing and nobody to ask, the run writes nothing, names the missing options and exits.
- **N9, an option off, or uninstalling.** Turning an option off removes only what the installer wrote for it, never tools, notes, clones or synced files. `SETUP.md` says how to undo the rest by hand.
- **N10, two installers on one PC.** The new one is in charge once it has run there, and `install.ps1` then refuses to install. The new one's first run carries over the PC's choices: the designer, the OneDrive folder, the projects.
- **N11, removing `install.ps1` (narrows I6).** A separate ticket, after both Windows PCs have run the new one. The spec can end before it, so #497 is not held up.
- **N12, clean-ups of old installs.** None carried over; a PC that missed them can run the last `install.ps1` from git history.
- **N13, `-Project`.** Kept as `--project <path>`; the config remembers each project.
- **N14, syncing between systems.** Memory and the designer's taste notes sync everywhere; keybindings only between PCs on the same system.
- **N15, CI and merging.** CI becomes required only once all three systems are green on `main`. A lead waits for CI before it takes the merge lock. Only the owner decides to lift the requirement.
- **N16, the test seam.** Tests run the real installer command in a scratch home with fake package managers. One CI job per system also does a full real install on its throwaway machine.
- **N17, an early Linux test.** A new, separate WSL Ubuntu on the owner's PC, deleted afterwards; the existing one is not touched.

Defaults the lead stated in the same round, with no objection:

1. Hooks and guards use `python`, or `python3` where that is all there is; `lead` refuses to start without 3.11 or later. The four skill instructions that say `python` need their own edits.
2. Skills and guards read the wiki's path from the config; with no wiki, those steps are skipped.
3. A wiki outside GitHub uses the person's own git sign-in, and the lead creates its index.
4. `SETUP.md`'s agent sees to git, Python, Homebrew and Claude Code before the installer runs, and asks for the person's git name and email.
5. A failed step is reported and the run goes on; running it again repairs it.
6. A required tool the package manager lacks (`ruff` on Ubuntu) comes from its vendor's release, in the user's own folder.
7. A `lead` or `designer` command that is not ours is never overwritten. The old launcher files go; their folder stays, as `vtracer` lives there.
8. better-tui is installed once if chosen, never updated by this installer.
9. The lock is one per user on macOS and Linux.
10. CI installs the commit being tested, not `main`.
11. `setup-check` and the shell comparison work on all three systems.
12. The user-level `pre-merge-review` stays until the owner confirms #299.
13. Marshell, omnichannel-platform and better-tui get tickets for what still names `install.ps1` and for hooks that call `python`.
14. The spec takes in #147, #189, #216, #249, #303, #304 and #305; #207 and #284 close as no longer needed.

## History

- 2026-12-23: the case pass started, beside an inventory of what is Windows-only in the installed parts and a scout on the package managers.
- 2026-12-23, facts for the grilling. platform-scout ([note](../shared/notes/windows/2026-12-23-cross-platform-installer-facts.md), macOS and Linux from docs only): no bare `python` or `python3` is safe on all three systems; on macOS `~/.local/bin` reaches PATH only through sudo or a profile edit, on Ubuntu and Debian at the next login once the folder exists; apt needs vendor repositories for VS Code, PowerShell 7 and Claude Code and has no ruff; Homebrew has no vtracer or rembg; Ubuntu 22.04 has Python 3.10. engine-scout ([note](../shared/notes/claude-code/2026-12-23-cross-platform-hooks-and-ci-plugins-2.1.357.md), 2.1.357, probed on Windows): without `python` the merge gate passes every merge silently and the guards refuse every call they match; `"$(command -v python || command -v python3)"` in the hook's command needs no shim; plugin marketplace add, install and list work with no sign-in.
- 2026-12-23, the inventory of the installed parts at `Doofess/claude-setup@a80fa6e` (read, not run elsewhere): 50 spots, of which 13 break off Windows: five are only the `python` command name (the merge gate's hook among them), one is the fixed wiki path in `skills/chief-of-staff/SKILL.md`, seven are the designer's (its PowerShell-only tool list, fonts, Inkscape, Playwright, `py -3.13`, Photoshop over COM). `gate.py` and `machine_lock.py` already had branches for other systems. The case pass returned 31 cases; its questions go to the owner in one round.
- 2026-12-23: the grilling and the case pass are answered (N1-N17 and the defaults above). Next: the owner types `to-spec`; then the manifest-only pull request with the spec's number, before its integration branch is cut.
- 2026-12-23: spec Doofess/claude-setup#512 filed, corrected the same day after an advisor pass (a PC that has not moved reads the wiki's folder from the state file; `install.ps1` refuses all but `-Check` on a moved PC; no consent defaults to yes). Open with the owner: whether VS Code is required or only set up where it is already installed. Next: the manifest-only pull request, then `to-tickets #512`.
- 2026-12-23: the manifest-only pull request Doofess/claude-setup#514 merged (ac429ce): 26 entries carry #512, and `ci`, `docs-setup-guide` and `installer-config` are being built. Doofess/claude-setup#515 filed: removing `install.ps1`, blocked until the owner confirms both Windows PCs have moved. For the ticket breakdown: CI early and not required; the chief-of-staff skill's budget measured before its ticket is filed; the owner's-PC move is a check after the merge, so its ticket and #512 get `Refs`, not `Closes`, in the pull request. Open with the owner: VS Code (above), and whether Doofess/claude-setup#513 is built first. Next: the owner types `to-tickets #512`.
- 2026-12-23, the owner on VS Code (V1): "Use the VScode on my pc", taken as: never installed, only set up where it is already there. It narrows N2 and N3, and #512 says so.
- 2026-12-23: the owner approved the breakdown ("Yes to all"): 29 tickets, Doofess/claude-setup#516 to #544, in dependency order with native blocked-by links. Start: #516, #520, #521. #544 (the owner's PC moves over) is a check after the merge, so the pull request says `Refs` for it and for #512. Agreed with it: the spec's pull request opens as a draft once #517 (CI) is in the integration branch, so CI judges every later ticket; Doofess/claude-setup#513 is built first as its own small pull request, before #536, which changes the same skill.
- To do by the lead, not in any ticket: before #524, an engine-scout on whether the template's Opus 5.5 model settings apply to the model it selects, and which Claude Code version first honours the claude.ai sync switches (#189, #249); once the new installer is on `main`, a ticket in each of the owner's other projects for what names `install.ps1` and for hooks that call `python`; CI made required only on the owner's yes, once green on `main`.
- 2026-12-23: `implement-spec #512` started by the owner, in lead session `claude-setup-lead-d83a`. Integration branch `spec-512` in `.claude/worktrees/spec-512`, cut from Doofess/claude-setup@ac429ce. First builders: #516, #520, #521. Doofess/claude-setup#513 is being built at the same time on its own branch `ticket-513`; once it is on `main`, `main` is merged into `spec-512` before #536 starts. The lead named the new installer's module folder `installer/`.
- 2026-12-23: the owner decided that Opus 5.6 gets what Opus 5.5 had in the template, high effort and auto-compact at 400,000 ("I'll go with your recommendations"); recorded on Doofess/claude-setup#524. Why it came up: nothing kept for Opus 5.5 carries over ([engine facts](../shared/claude-code-engine-facts.md)).
- 2026-12-23: #516 is on `spec-512` (e455bc8). Doofess/claude-setup#513 merged to `main` as 30fb3c5, which was then merged into `spec-512` (83b87cd). Builders on #517, #520, #521 and #522.
- 2026-12-23: `install.ps1` ran from `main` at Doofess/claude-setup@30fb3c5 (#513's merge) on the dev PC, exit 0, every row ok. Its auto-compact row passed on the template's Opus 5.5 entry while sessions ran Opus 5.6, as the engine-scout's note of the same day predicted. #519 and #520 are on `spec-512` (1840b2b); three of 29 tickets done.
- 2026-12-23, #519's limit, read from the hooks docs at Claude Code 2.1.357 and not run: on Windows without Git Bash, hooks run in PowerShell, where the POSIX hook commands fail, so the gate lets every merge through and each guard refuses every command. The owner was asked whether `lead` refuses to start there (for #525).
- To do by the lead once #512 is on `main`: tell better-tui's lead that its `tests/live-check-capture.test.mjs` (line 33 on 2026-12-23) names the machine-wide lock's Windows place, which #520 moved to the home folder on macOS and Linux.
- 2026-12-23: the owner on Windows without Git Bash: no refusal is built. "claude setup repo is just for me. It is public, but I don't care that people will be able to easily copy it. If they want to copy it, they can just clone it and play with it themselves." Recorded on #525. The lead asked the owner the same day whether this also trims the parts of #512 that serve only other people's PCs (N6, N9, a `lead` that is not ours, no wiki, another Linux, parts of `SETUP.md`); until answered, nothing is trimmed.
- 2026-12-23: #522 is on `spec-512` (aba6c9e); four of 29 tickets done. Before #523 starts, a fresh agent reads the foundation for what would hurt the tickets that plug into it. The machine check after #513's install found nothing; its one friction is SIM 0007 attempt 12, built in #538.
- 2026-12-23: #517 (CI) is on `spec-512`, pushed for the first time at a9403f5, and the spec's draft pull request is Doofess/claude-setup#546, opened so that CI judges every later ticket; its first run on Ubuntu, macOS and Windows started at once. #521 is built and being merged. Builder worktrees stay until #546 merges.
- 2026-12-23, the scope cut. Asked whether "just for me" also cuts the parts of #512 built only for other people's PCs, the owner answered: "Yes, cut everything that comes to serve other people installing this." Cut that day from Doofess/claude-setup#512 (its new Scope section; stories 3, 7, 8, 18, 19, 20, 25, 27, 28, 29 marked cut, 52 shortened) and from tickets #523, #524, #525, #526, #528, #529, #532, #536 and #540: asking before the template's three permission settings (they are applied as before); removing what an option installed when it is turned off (turning one off only stops installing and checking it); protecting a `lead` or `designer` that is not ours; a PC with no wiki, an empty wiki or a wiki off GitHub (the wiki became a required config value); the tool list for another Linux; the setup guide's parts on forks and undoing. This supersedes N6 and N9 above, and the parts of G1, G8 and I3 that served other people. None of it had been built. Kept: the first-run stop (N7, built in #522), the per-PC config, the three systems, CI, the setup guide for the owner's agent, and #303 (a home folder with letters outside ASCII), which the new launcher closes anyway.
- 2026-12-23: #521 is on `spec-512`, pushed at d947ab1 (1684 tests, OK, 16 skipped on Windows); six of 29 tickets done.
