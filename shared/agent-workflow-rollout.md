# Agent workflow rollout

On 2026-11-29 the user set the goal. Every project's main agent is a team lead on Opus at xhigh effort, in the role of an adapted chief-of-staff. It grills the user, plans with Matt Pocock's skills (to-spec, to-tickets, implement-spec), and hands the building to a roster of subagents made for that project. It keeps three to four of them running in parallel whenever the work splits, and it remembers here. Source: Doofess/claude-setup#75.

## Order

The user set it on 2026-11-29. Context is cleared between projects, and each project gets a fresh session opened in its own folder.

1. **claude-setup:** the global layer (settings template, user-level rules file, chief-of-staff skill, this wiki) and its own 11-agent roster. Spec #75, tickets #76 to #79.
1b. **Review with the new setup (claude-setup, 2026-11-29 request).** After spec #75 merges and `install.ps1` runs from main, the user restarts Claude Code in `C:\dev\claude-setup` and the new roster reviews its own work, five times. The lead proposed one angle per round:
    1. Spec conformance: `/mattpocock-skills:code-review` against #75 and its tickets.
    2. Correctness: Claude Code's `/code-review high` over the whole overhaul diff.
    3. The live machine: machine-checker (install `-Check`, shell matrix, setup-check) and test-runner.
    4. The live engine: engine-scout and live-checker probe every roster agent's model, effort, skills, hooks, MCP and language servers.
    5. The workflow itself: one small real change through grill, to-spec, to-tickets, implement-spec and the merge.
   Each round: parallel reviewers, the lead checks every finding against the code, fixes go to builders, and every setup change gets a SIM entry. The context is cleared before marshell.
2. **marshell.**
3. **omnichannel-platform.** Normally worked on from the laptop; the desktop has a clone at `C:\dev\omnichannel-platform`. Push laptop work before its session. After this step, everything must be on GitHub main, so the laptop can clone claude-setup, run the installer, and continue omnichannel-platform there.
4. **Inwire.**

No other project gets this setup (explicitly not bookandry).

## Rules for each project's session

From the claude-setup grilling on 2026-11-29:
- **Toolset:** each project's main agent gets its own, in its project `.claude/settings.json` and `.mcp.json`.
- **Matt's plugin:** `mattpocock-skills@claude-plugins-official`, installed at project scope, followed by his per-repo setup (GitHub Issues, the default triage labels, a single-context `GLOSSARY.md` and `docs/adr/`).
- **Roster:** the agents live in the project's `.claude/agents/`, with no user-level agents. Each roster is sized from that project's merged-PR history, "bigger for bigger variety". Every agent's toolset (tools, skills, MCP servers, language servers, hooks, permission mode, memory, isolation, model, effort) is designed lever by lever and proven live, and the user grills the design before it is built.
- **Built-in agents:** Explore, Plan and general-purpose stay.
- **Merging:** each PR merges once reviewed (the pre-merge-review skill), so later sessions run on the installed global layer.
