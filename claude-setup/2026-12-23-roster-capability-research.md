# Roster capability research (2026-12-23, written up 2026-12-24)

On 2026-12-23 the owner asked the claude-setup lead to research again whether each custom agent in the roster has the right capabilities (tools, MCP servers, language servers, hooks, skills, plugins, connectors, third-party programs), "only what actually benefits the specific work, achieving better results than a 'plain default' agent", with a Python language server as the example to check. The same day he said: "Its ok to use LSPs and MCPs . we just to make sure to use a lock so the pc doesn't run out of memory", and decided that the research covers the 9 roster agents and the lead first (the designer's two agents later) and that what it changes is built as a spec of its own after #512 is on `main`.

Related: [the generic installer](2026-12-23-generic-installer.md) (the spec that ran beside it), [language-server memory knobs](../shared/language-server-memory-knobs.md), [SIM 0038](../sim/0038-parallel-builders-language-servers-exhaust-memory.md), [SIM 0007](../sim/0007-text-guards-refuse-ordinary-commands.md), [SIM 0033](../sim/0033-builders-change-files-by-script.md).

## How it was done

Four read-only agents ran in parallel on 2026-12-23, on Claude Code 2.1.357 and `Doofess/claude-setup@2ed6547` (the `spec-512` tip):

- an `engine-scout`, for what an agent file can carry and how language servers behave with subagents, worktrees and memory. Its note: [2026-12-23-roster-levers-and-lsp-memory-2.1.357.md](../shared/notes/claude-code/2026-12-23-roster-levers-and-lsp-memory-2.1.357.md).
- a roster audit, counting what each agent was given against what its transcripts show it used (2026-10-15 to 2026-12-23, the main project folder's subagent transcripts), and reading all 68 SIM records and the last ten merged pull requests' review records.
- a checker run: pyright 1.1.414, basedpyright 1.40.3, mypy 2.5.0, ty 1.5.0, ruff 0.17.1, vulture 2.16, actionlint 1.7.12 and shellcheck on a copy of the branch, a sample of each tool's findings judged real or noise, and "where is this used" asked of pyright and ty for ten functions.
- a web survey of Anthropic's docs, Claude Code's issue tracker and each tool's own pages, fetched that day.

The last three wrote reports into the lead's scratchpad (`caps\audit\report.md`, `caps\tools\report.md`, `caps\web\report.md`), which is not durable; the figures below are taken from them.

## What the evidence said, as of 2026-12-23

**A Python language server**
- No type checker found a real defect: 0 of 125 judged findings across pyright, basedpyright, mypy and ty (five harmless slips). None of the 575 functions outside `tests/` had a type annotation, and basedpyright's output there was 94% "unknown type". The `pyright` command line reported 1,638 errors, 1,462 of them in `tests/test_install.py`.
- Navigation: where a call goes through a module name, pyright and ty were exact where a text search mixes in same-named functions (`commands.run`: 16 real uses, 214 call-shaped hits). Where it goes through an unannotated object, both returned nothing, with no warning (`checkout.files`, 9 real uses; `Part.rows`). Asked right after start-up, pyright returned 1 of 16 uses, again with no warning.
- pyright and basedpyright silently skip dot folders (`.claude/hooks/`, `.claude/plugin/`, `.github/`), even for files named to them.
- Symbol hunts were 6% (`installer-dev`) and 4% (`skill-writer`) of all their searches, a floor; among searches naming only `.py` files, 31% and 22%.
- Engine (2.1.357): a language server comes only from a plugin, session-wide; an agent file has no field for one, and an agent without the `LSP` tool still starts the server by editing a matching file. One server per session, shared by its subagents (proved on 2.1.333 and 2.1.345, not re-proved with subagents on 2.1.357); each further lead session starts its own. It stops only at session end. No engine cap on count or memory was found.
- Memory, pyright on this repo's 40 Python files, driven by the scout's own client: 63 MB idle, 139 MB with one file open, 350 MB with all open (peak 528), about 1.27 GB with four worktree copies also open. A heap cap (`NODE_OPTIONS=--max-old-space-size`) at 512 or 256 MB ended the server process.
- Open: whether a subagent gets the diagnostics of its own edit (the 2026-11-29 probe that said no had no Bash tool, and diagnostics need Bash among the tools); whether Claude Code issue #115987 (references and definitions return nothing in a gitignored worktree folder, reported on Linux on 2.1.339) happens on this PC, where builders work under the gitignored `.claude/worktrees/`.
- Outside: Meta's pyrefly experiment (2026-06-09) found type feedback raised success from about 80% to 84% on well-typed code and gave no meaningful gain on low-annotation code. One preliminary study (arXiv 2608.13568) found mostly no token saving over grep.

**A lock, if a server is turned on** (the scout's probes with a stub server)
- A wrapper that refuses to start (exit 1) is started again on every edit and every `LSP` call, the edits succeed, and the session simply has no language server until a slot frees. A wrapper that waits past 60 s makes `LSP` calls fail with "still starting".
- So the shape that fits is: a machine-wide count of live servers, one slot per lead session, held for the session's life, refused when full, released when the process dies. A real wrapper that runs pyright as a child was not tested. Giving the `LSP` tool to one agent at a time bounds nothing.
- The roster's two MCP servers: Microsoft Learn is remote (no process); the live checker's Playwright starts with each `live-checker` spawn. Its memory was not measured.

**What the roster's own history showed**
- No suite and no CI step ran `ruff check`; on 2026-12-23 a ruff finding reached `spec-512` that way. The edit hook runs only on Edit and Write, and scripted file writes skip it (67 commands by `skill-writer`, 57 by `installer-dev`).
- The edit hook's undefined-name lines: 839 for `installer-dev` in the #512 session alone, 265 distinct across all time; the audit inferred that many are passing states (a use written before its import).
- Held and not used: `skill-writer` called `Skill` 0 times in 198 spawns (the tool brings the whole skill listing into each spawn; preloads arrive without it); Glob was called once in 11,330 `installer-dev` tool calls and never by `docs-writer`, `merger` or `machine-checker`; the live checker really used its browser in 3 of 119 spawns, and in 9 others called `browser_wait_for` with only a time, which failed each time.
- Reached for and not held: `merger` tried Monitor 18 times and a blocked `sleep` 9 times; `machine-checker` tried Write 6 times.
- Used: `platform-scout` called Microsoft Learn 43 times in 19 spawns. `engine-scout` made 89 WebFetch and 8 WebSearch calls in 85 spawns.
- Refusals: `engine-scout` was refused by `git_guard` 36 times, 17 of them a `git init` whose scratch path held a shell variable. The two code builders hit 109 of Claude Code's own worktree-isolation refusals, 89 saying "too complex to verify".
- The review finding that repeated most, in 8 of the last 10 merged pull requests: copied facts and manifest entries left stale (SIM 0006). Platform differences were found only by CI or a first real install.
- A built-in Claude Platform plugin (`claude-platform@builtin`, since 2.1.349) starts a docs MCP server in interactive sessions, and server instructions reach every subagent. The repo's `CLAUDE.md` said then that no MCP server starts with a session.
- On this dev PC a user-level hook of another project of the owner's (`marshell-hook.exe`, 11 events) fires inside every subagent here too. It is that project's install, not this setup's.

**Outside tools looked at**
- Claude Code's own docs have an MCP server (`https://code.claude.com/docs/mcp`, no sign-in, two tools, about 4,600 characters of definitions, probed 2026-12-23). The docs pages can also be fetched as `.md`.
- No official PowerShell language server; PSScriptAnalyzer is not on this PC and `install.ps1` is being retired by #512.
- For docs: lychee, markdownlint, Vale check and do not write; the checkers' own link pass found none broken of 24 local links.
- actionlint found no defect in `ci.yml`. Test-impact tools are pytest plugins; the suite is `unittest`.
- Microsoft's Playwright page says a coding agent may be better served by its CLI than by its MCP server ("more token-efficient"); no figures.

## What the lead offered the owner on 2026-12-24

1. No Python language server for now; the lock above if he wants one anyway.
2. `ruff check` becomes part of the suite and CI.
3. `engine-scout` gets Claude Code's docs MCP server.
4. The built-in Claude Platform plugin is turned off in lead sessions, once a scout has proved the switch.
5. `skill-writer` loses the `Skill` tool, and Glob goes from the agents that never call it.
6. The live checker's browser moves from a server started with every spawn to a pinned command run only for a page, once a probe shows it works on this PC.
7. One line each in three agent files, where an agent reaches for what it lacks: `merger` (how to wait), `machine-checker` (scratch files go through the shell), `engine-scout` (a scratch path written out in full).

Left as they are: each agent's model and effort, the builders' `tdd` preload and edit hook, the guards, `platform-scout`'s Microsoft Learn server, `omitClaudeMd` on the merger and the verifiers, connectors off. Looked at and not offered: a type checker as a gate, PSScriptAnalyzer, link or prose linters, actionlint, test-impact tools, a dead-code finder.

## The owner's answer, 2026-12-24

"recommended on the 7 decisions": all seven as the lead recommended them. So no Python language server for now, and the manifest's `user-level-mcp-and-lsp` entry stays as it was; offers 2 to 7 go into a spec of their own after #512 is on `main` (his decision of 2026-12-23 on timing). Nothing of them was built on this date.

What the lead predicted for each, to go into the SIM attempts that are written when that spec is prepared (with the case pass, as the work reworks agent files and a hook's reach):

- Offer 2, lint in the suite and CI: a planted ruff finding turns the suite red, and across the next ten merged pull requests no lint finding is first found at review.
- Offer 3, the docs server for `engine-scout`: in its next ten spawns that read Claude Code's docs, most use the server and its WebFetch calls to `code.claude.com` fall.
- Offer 4, the Claude Platform plugin off: an interactive lead session lists no MCP server, and a subagent's context holds no instructions of that server.
- Offer 5, `skill-writer` without `Skill` (and Glob gone where unused): in its next twenty spawns no call to either tool is attempted and no ticket stalls for want of one.
- Offer 6, the browser started only for a page: in the next ten `live-checker` spawns no browser process starts in a window check, no `browser_wait_for` fails, and a page check still returns its screenshot.
- Offer 7, the three lines: in the next twenty merges the merger attempts Monitor 0 times; `machine-checker` attempts Write 0 times in its next ten spawns; `engine-scout` gets no `git init` refusal for a scratch path in its next ten.

## Added 2026-12-24, from #543's second part

On Ubuntu 26.04 with Claude Code 2.1.357, in print mode, a session started with a roster agent (`installer-dev`) listed Read, Edit, Write and Bash: no Grep, Glob or PowerShell tool, though the agent file names them, and a plain session there had none either. Offer 5's Glob point and any line that tells an agent to use the PowerShell tool are to be read with that when the follow-up spec is written. Evidence: the lead's scratchpad, `e2e-543\part2.md`, observation 3.
