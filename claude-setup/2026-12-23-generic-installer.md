# The generic, cross-platform installer

Lead `claude-setup-lead-d83a`, from 2026-12-23. The history before this page, with every decision's date, is in [better-tui-next](2026-12-20-better-tui-next.md) (entries of 2026-12-22). No spec issue existed on 2026-12-23.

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

## History

- 2026-12-23: the case pass started, beside an inventory of what is Windows-only in the installed parts and a scout on the package managers.
