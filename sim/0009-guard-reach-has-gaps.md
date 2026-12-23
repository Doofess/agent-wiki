---
id: 0009
name: a guard misses the agents or failure modes it was meant to cover
opened: 2026-11-30
---

## Attempt 1 (2026-11-30)
- what: (a) demo_guard is wired into all 11 roster agents, not only the three that preload live-check. The lead and the built-in agents stay unguarded. (b) The roster's guard hooks fail closed: a guard that cannot run (python missing, a syntax error, a bad import) refuses the command. The pre-merge gate stays fail-open, as documented, because it is global and must not block a PC before install. One ticket for skill-writer on integration branch `setup-review-r1-nits`.
- why: setup-review round 1 nits (2026-11-30). live-check is model-invocable, so any agent holding the Skill tool can load it and start a demo with no demo_guard. Hooks that exit with anything other than 2 are non-blocking, so a broken guard lets every command through.
- predicted: setup-review round 2 reports no roster agent that can start a demo without demo_guard, and no roster guard that lets a command through when it cannot run. The lead's own sessions are unchanged.
- accepted: yes, by the user, 2026-11-30 ("Every roster agent"; "Agent guards closed, gate open").
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@2011798.
- observed: 2026-11-30, setup-review round 2 (see [the round's page](../claude-setup/2026-11-30-setup-review-round-2.md)): held for the roster. No factor reported a roster agent that can start a demo without demo_guard, or a roster guard that lets a command through when it cannot run. It found a new reach gap of the same kind elsewhere: the pre-merge gate's matcher misses the Monitor tool (attempt 2).
- status: current

## Attempt 2 (2026-11-30)
- what: the pre-merge gate also reads Monitor commands: the project matcher becomes `Bash|PowerShell|Monitor`, and `gate.py` accepts that tool name. The builder first lists, from the 2.1.332 binary, any other tool that runs a shell command. Ticket #99, skill-writer, integration branch `setup-review-r2`.
- why: setup-review round 2's Toolset load factor (important): the lead and the built-in agents hold Monitor, which runs a shell command, so a PR merge run from it never meets the gate, and `main` needs 0 approvals.
- predicted: setup-review round 3 finds no tool that runs a shell command outside the gate's matcher.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 2's findings as in round 1).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@460929f.
- observed: 2026-11-30, live, before setup-review round 3: in the lead's session after the install from Doofess/claude-setup@1a1111d, a Monitor call running a PR merge was refused by the gate's PreToolUse hook. PR #108's review round 3 found the gate also misses `$(command -v gh) pr merge` (a locator subshell), which the user ruled crafted ([sim 0005](0005-text-guards-get-bypassed.md), attempt 5). Setup-review round 3 ([the round's page](../claude-setup/2026-11-30-setup-review-round-3.md)): held. No factor found a tool that runs a shell command outside the gate's matcher. It found two new reach gaps (attempt 3).
- status: current

## Attempt 3 (2026-11-30)
- what: (a) The merger gets the builders' PostToolUse check_edit, since it edits code while resolving conflicts (#114). (b) The engine-scout's `claude -p` probes run in a non-bypass permission mode with an explicit list of allowed tools. capture.ps1 defaults to bypass only when no -Prompt is given, and CLAUDE.md says a shell can still start a claude session (#113). Both skill-writer, integration branch `setup-review-r3`.
- why: setup-review round 3's Toolset load and Safety factors. check_edit was wired only on the four code builders. A child `claude` session started from a guarded agent's shell inherits the user's bypass default and none of the agent's guards.
- predicted: the confirming round finds no roster agent that edits code without the edit check, and no documented step that starts an unguarded bypass session.
- accepted: yes, by the user, 2026-11-30 ("yes on all three": file and fix setup-review round 3's findings).
- provenance: claude-setup, lead, claude-opus-5-5, Doofess/claude-setup@1a1111d.
- observed: due at the next setup-review of claude-setup. The confirming round 4 did not run (the user's decision, 2026-11-30).
- status: current

## Attempt 4 (2026-12-01, marshell)
- what: in marshell, five reach gaps closed. (a) `guard-shell.mjs` (S1 to S9) is wired on `Bash|PowerShell|Monitor` and reads Monitor's command as Bash, as the git guard and route-cargo already do. (b) The pre-merge gate's project command loses `; exit 0`, so a missing python or `gate.py` trips `onFailure: block`; the SessionStart note names the cause. Unlike claude-setup's own gate (attempt 1), marshell's fails closed: the PC never installs from marshell. (c) S6 covers every start of the app (`tauri dev`, `marshell-app` run directly, `marshell new|focus --start`) and requires the full scratch set `AGENTS.md` lists. (d) `marshell uninstall` with `--yes`, `-y` or piped input is refused in every session, whatever the env. (e) S4 and the Read deny list cover `~/.gemini/oauth_creds.json` and `~/.qwen/oauth_creds.json`. In the fix spec of marshell's setup-review round 1.
- why: marshell setup-review round 1 (Toolset load, Correctness, Safety, Drift; [the round's page](../marshell/2026-12-01-setup-review-round-1.md)). The lead and general-purpose agents hold Monitor; the gate's `; exit 0` made #250's fail-closed decision false while the contract test passed; S6 knew one start form and four variables; uninstall writes Antigravity's, Codex's skill and the WSL distros' files, which no variable but `USERPROFILE` (or none, for WSL) redirects; the credential lists named two of the five CLIs.
- predicted: marshell's setup-review round 2 finds no shell-running tool outside `guard-shell`'s matcher, no guard hook that lets a command through when it can't run, no app start or uninstall form past S6 that an honest agent would type, and no CLI sign-in file outside S4.
- accepted: yes, by the user, 2026-12-01 ("Fail closed"; "Patch inside the promise"; "Every app start, full set"; "Refuse it always").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@df841296.
- observed: due at marshell's setup-review round 2.
- status: current

## Attempt 5 (2026-12-01, omnichannel-platform)
- what: in omnichannel-platform: (a) a writer's Edit or Write outside its own worktree is refused (the area hook judged a file only against the repo holding it); (b) a writer may switch only to a branch it creates or the one its worktree started on, and `--ignore-other-worktrees` is refused; (c) the pre-commit hook (gitleaks, manifest) is registered on Monitor too. Fix-pass group A on #251.
- why: omni-reviewer's review of #251 (2026-12-01) verified `clients` allowed to write in the main checkout, the lead's worktree and a sibling worktree, and a writer's `git switch agent-rollout` allowed by the guard (git refused it only because the lead had that branch checked out); the spec review found the pre-commit hook missing on Monitor. Matched: the guards missed failure modes they were meant to cover.
- predicted: omnichannel-platform's setup-review round 1 finds no writer edit or commit outside its own worktree and branch, and no commit through Monitor that skips the pre-commit hook.
- accepted: the user, 2026-12-01 ("Own worktree only (Recommended)", "Own branches only (Recommended)"; the Monitor registration is a spec gap, fixed without a question).
- provenance: omnichannel-platform, lead, claude-opus-5-5, spec #251's review fix pass (comment on #251, 2026-12-01), integration branch agent-rollout at ca3bd06a.
- observed: 2026-12-04, partly held, partly failed: Edit and Write outside the worktree are refused and pre-commit is on Monitor (L539, L434), but `sed -i` and `Set-Content` writes outside the area or into the main checkout pass every hook (an important finding, L531) (the round-1 report (OS temp, as [the round's page](../omnichannel-platform/2026-12-04-setup-review-round-1.md) cites it)). The branch-switch part was not probed.
- status: current


## Attempt 6 (2026-12-01, omnichannel-platform)
- what: #256 (setup-writer): `git-guard.mjs`, an allowlist of git verbs per role, on Bash, PowerShell and Monitor; the pre-merge gate's registration is fail-closed (`onFailure: block`) with its trailing `; exit 0` removed, on all three tools.
- why: matches the record: attempt 4 found marshell's gate's `; exit 0` made `onFailure` never fire, and attempt 2 found Monitor outside the gate's matcher; this repo's Bash and PowerShell gate commands ended in `; exit 0` and had no Monitor group.
- predicted: setup-review round 1 finds no shell-running tool outside the gate's and the guards' matchers, and no guard that lets a command through when it can't run.
- accepted: the user, 2026-12-01 (grilling round 3: "the pre-merge gate on `Monitor` too, role git guards ... `maxTurns` on every agent", the lead's recommended option; the `; exit 0` removal from the setup spec).
- provenance: omnichannel-platform, lead, claude-opus-5-5, #256 (2fee8a7c; merged 08201cda).
- observed: 2026-12-01, the live proof refused a merge command and a forced push through Monitor; #256 itself proved the gate fail-closed with four settings variants.
- status: current

## Attempt 7 (2026-12-23, better-tui)
- what: in `.claude/agents/engine-scout.md`'s live-probe step: an interactive Claude Code session a probe starts in another app's window is a probe session like a headless one, with `--permission-mode dontAsk --disallowedTools Agent` and no prompt unless the brief gives one. Doofess/better-tui#23, mod-dev, after a case pass.
- why: matches the record: attempt 3 gave the scout's `claude -p` probes a non-bypass mode and a tool list, and reached headless probes only. On 2026-12-23 the engine-scout's first live round for Doofess/better-tui#17 started Claude Code interactive inside scratch VS Code and Cursor windows, at the repository's main checkout and in the owner's bypass mode, with no prompt sent ([page](../better-tui/2026-12-23-first-lead-session.md), "#17: the owner's choice, and the live VS Code windows"); neither the brief nor the scout's file named a mode for it. The second round's brief named `dontAsk` and a scratch folder, and the session then stopped at the trust dialog, as a scratch folder is not trusted.
- predicted: the next probe that starts an interactive Claude Code session in another app's window starts it in `dontAsk` with the Agent tool dropped, and its report names the folder it ran in.
- accepted: by the owner, 2026-12-23 ("Yes to both").
- provenance: better-tui, lead session `better-tui-lead-2ad4` (Fable 5.2), 2026-12-23; Doofess/better-tui#23.
- observed: due at the next probe that starts an interactive session in another app's window, once Doofess/better-tui#23 lands.
- status: current
- 2026-12-23, later: not built. The case pass found that every interactive session stops at the trust dialog in an untrusted folder, so "a scratch folder" cannot hold; the reshaped rule the lead offered is on the [design page](../better-tui/2026-12-23-vscode-live-check-design.md), part B, unanswered when the owner closed the session.
- 2026-12-23, last: the owner accepted the reshaped rule ("yes"): an interactive Claude Code session is started only through the live check's script, which runs it in `dontAsk` with the Agent tool dropped. Not built.

---
