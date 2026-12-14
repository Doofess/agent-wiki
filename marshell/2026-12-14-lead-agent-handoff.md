# Marshell's lead agent: handoff from claude-setup's lead (2026-12-14)

On 2026-12-14 the owner asked claude-setup's lead to brief a Marshell session to give Marshell a lead agent, as claude-setup has. This page is that brief's material. It cites; it copies nothing.

## Where things stood on 2026-12-14
- Marshell (`C:\dev\Airport`, its main checkout; `C:\dev\marshell` is a junction to it; `Doofess/marshell` at `a964308f`) has a 13-agent roster in `.claude/agents/` and a `.claude/settings.json`, but no lead agent: no `.claude/agents/marshell.md`, no `.claude/marshell-settings.json`. So `lead` refuses there, and a plain session there is the lead (the global rules' Scope).
- Marshell still uses the user-level `pre-merge-review` skill and `gate.py`. On 2026-12-13 the owner decided those user-level copies stay until Marshell (and omnichannel-platform) move to the lead plugin, each by a ticket in its own repo, Marshell's also moving its `marshell` skill ([lead agents page](../claude-setup/2026-12-13-lead-agents.md), decision 8). No such ticket existed in `Doofess/marshell` on 2026-12-14.

## What a lead agent is, and how claude-setup did it
- The design and why: `Doofess/claude-setup` ADR 0001 (`docs/adr/0001-lead-agents.md`) and the manual's "Lead agents" section (`docs/manual.md`, from "### Lead agents"), as of `Doofess/claude-setup@b92e8af`: an agent file `.claude/agents/<name>.md`, a settings file `.claude/<name>-settings.json` (never `settings.json`), an optional project plugin in `.claude/plugin/` (not named `claude-*`), started by `lead`, which also loads the lead plugin (`pre-merge-review` and the merge gate) from `~/.claude/claude-setup-plugins/lead`.
- claude-setup's own files, as the worked example: `.claude/agents/claude-setup.md`, `.claude/claude-setup-settings.json`, `.claude/plugin/` (plugin `setup`).
- What the settings file may not hold, and the per-PC wiring: the same manual section; `install.ps1 -Project <clone>` checks a lead settings file and wires the plugins it turns on (run from claude-setup's main checkout).
- The decisions and their history (Q1 to Q31, the move of `pre-merge-review` into the lead plugin, focused context per session): the [lead agents page](../claude-setup/2026-12-13-lead-agents.md).

## Order claude-setup's lead suggests (the Marshell session decides with the owner)
1. Read the material above, Marshell's `CLAUDE.md`, its DevOps manifest and its `.claude/` (roster, hooks, rules, settings).
2. Grill the owner on Marshell's lead: its name, what goes in `.claude/marshell-settings.json` versus `.claude/settings.json`, whether Marshell wants a project plugin (its own skills, the `marshell` skill among them or not), the move from the user-level `pre-merge-review`/`gate.py` to the lead plugin's, and the roster's changes. Run a case pass first (chief-of-staff `case-pass.md`): this adds an agent file and reworks rules.
3. Spec and tickets in `Doofess/marshell`, built by Marshell's own roster; then `install.ps1 -Project C:\dev\Airport` from claude-setup's main, and a check that `lead` starts in Marshell.
4. Once Marshell's lead runs, tell claude-setup's lead, so the user-level `pre-merge-review` and `gate.py` can retire when omnichannel-platform has moved too.
