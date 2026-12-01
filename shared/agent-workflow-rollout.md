# Agent workflow rollout

On 2026-11-29 the user set the goal. Every project's main agent is a team lead on Opus at xhigh effort, in the role of an adapted chief-of-staff. It grills the user, plans with Matt Pocock's skills (to-spec, to-tickets, implement-spec), and hands the building to a roster of subagents made for that project. It keeps three to four of them running in parallel whenever the work splits, and it remembers here. Source: Doofess/claude-setup#75.

## Order

The user set it on 2026-11-29. Context is cleared between projects, and each project gets a fresh session opened in its own folder.

1. **claude-setup:** the global layer (settings template, user-level rules file, chief-of-staff skill, this wiki) and its own 11-agent roster. Spec #75, tickets #76 to #79.
1b. **Review with the new setup (claude-setup).** On 2026-11-29 the user asked for five review rounds after the restart, then made each round a run of a saved workflow, `setup-review`, with one reviewer per factor:
    1. context focus;
    2. toolset load;
    3. correctness;
    4. reproducible on another PC;
    5. Matt-workflow fidelity;
    6. safety and guards;
    7. speed and cost;
    8. drift, docs and rollout.
   Each reviewer is piped into its own adversarial verifier, about 16 agents per run. It runs after #80 merges, `install.ps1` runs from main, and the user restarts in `C:\dev\claude-setup`. Each run: the lead triages the confirmed findings, the roster fixes them, the next run reviews the fixes. It stops when a run comes back clean, at the latest after five. The workflow is installed globally, so marshell, omnichannel-platform and Inwire each end their setup with the same review. The context is cleared before marshell.
   Round 1 ran on 2026-11-30: 41 of 60 findings confirmed, 8 important, fixed as #82 to #86 and merged as Doofess/claude-setup@2011798 (PR #87), with four review nits deferred to #88 ([round 1](../claude-setup/2026-11-30-setup-review-round-1.md)).
   On 2026-11-30 the user cut claude-setup's limit from five rounds to three ("lets do 3 rounds instead of the original 5"): it still stops at the first clean run, then moves to marshell. This supersedes "at the latest after five" above for claude-setup. Round 1's remaining nits and #81 were triaged with the user and built as #81, #88 to #95 on integration branch `setup-review-r1-nits` the same day.
   On 2026-11-30 claude-setup's step ended. Round 3's fixes went in as PR #118, merged as Doofess/claude-setup@16a95f3, and were installed. The user skipped the confirming round 4 ("Skip it, go to Marshell"); its findings and deferrals are #119 ([round 3](../claude-setup/2026-11-30-setup-review-round-3.md)).
2. **marshell.** Started 2026-11-30 in a fresh session in `C:\dev\Airport` at Doofess/marshell@f3d163f2 ([marshell rollout](../marshell/2026-11-30-agent-workflow-rollout.md)). On 2026-11-30 the user set its setup-review to 3 rounds. That supersedes "at the latest after five" above for marshell. Round 3's remaining findings become issues for later sessions, and a fourth round runs only if they are too important to leave.
3. **omnichannel-platform.** Normally worked on from the laptop; the desktop has a clone at `C:\dev\omnichannel-platform`. Push laptop work before its session. After this step, everything must be on GitHub main, so the laptop can clone claude-setup, run the installer, and continue omnichannel-platform there. Started 2026-12-01 in a fresh session in `C:\dev\omnichannel-platform` at Doofess/omnichannel-platform@85977d78 ([omnichannel-platform rollout](../omnichannel-platform/2026-12-01-agent-workflow-rollout.md)). On 2026-12-01 the user set its setup-review to 3 rounds, as for marshell, and paused its slice-2 queue until the overhaul finishes, its future plans then reworked for the new setup. On 2026-12-01 the user added: "when we finish this setup and Marshell's we will make sure the laptop will be able to clone this setup exactly before i continue working from there". So laptop work waits until both omnichannel-platform's and marshell's setups are finished, and a check that the laptop reproduces them exactly comes first. (Q4's unpushed branch on the laptop, needed before omnichannel-platform's slice 1, is the one known piece of laptop-only work.)
4. **Inwire.**

No other project gets this setup (explicitly not bookandry).

## Rules for each project's session

- **claude-setup stays generic (the user, 2026-11-30).** Nothing about a personal project goes into the public claude-setup repo. A project's setup lives in its own repo; marshell may keep its setup committed ("the Marshell repo can have its setup in it"). Anything project-specific that has to sit in a claude-setup clone is gitignored there, and the README follows the same rule. The user's reason: "if users from github want to clone my setup, they can do it without getting my personal project's setup". So any claude-setup change a project's rollout needs must be useful to anyone who clones it. As of Doofess/claude-setup@16a95f3, `tests/test_workflows.py` checks tracked text files outside `tests/` for the project names, hashed (since #97). Issues and PR text are outside the reason, since a clone doesn't carry them.

From the claude-setup grilling on 2026-11-29:
- **Toolset:** each project's main agent gets its own, in its project `.claude/settings.json` and `.mcp.json`. *Superseded for MCP servers on 2026-11-29:* claude-setup ended with no `.mcp.json`. Each MCP server is written into the frontmatter of the one agent that needs it (`mcpServers:`), so it starts and stops with that agent and the lead never loads its tools; tests pin it (as of Doofess/claude-setup@3d1d8a5, PR #80). Follow that pattern in the next projects, and use `.mcp.json` only for a server the lead itself needs. Found stale by setup-review round 1 (2026-11-30).
- **Matt's plugin:** `mattpocock-skills@claude-plugins-official`, installed at project scope, followed by his per-repo setup (GitHub Issues, the default triage labels, a single-context `GLOSSARY.md` and `docs/adr/`).
- **Roster:** the agents live in the project's `.claude/agents/`, with no user-level agents. Each roster is sized from that project's merged-PR history, "bigger for bigger variety". Every agent's toolset (tools, skills, MCP servers, language servers, hooks, permission mode, memory, isolation, model, effort) is designed lever by lever and proven live, and the user grills the design before it is built.
- **Built-in agents:** Explore, Plan and general-purpose stay.
- **Merging:** each PR merges once reviewed (the pre-merge-review skill), so later sessions run on the installed global layer.

## Guards and GitHub protection (decided 2026-11-29)

- **What guards promise.** Two review rounds on claude-setup#80 found new ways around the text-reading guard hooks. The user settled what a guard promises: it catches honest mistakes and plausible wrong commands, including the obvious workaround after a refusal. It is not a security boundary.
- **The hard barrier.** GitHub branch protection on each project's main: pull requests only, 0 required approvals (one person), no force-push, no deletion, admins included.
- **Marshell, checked 2026-11-30:** `gh api repos/Doofess/marshell/rulesets` shows the ruleset `protect-main` active on the default branch, with no bypass actors. Its rules: no deletion, no force-push, a pull request with 0 approvals, and the required check `build-test (windows-latest)`. That already covers the hard barrier, and the repo is public.
- **Rollout.** claude-setup's main has been protected since 2026-11-29. Do the same for marshell, omnichannel-platform and Inwire in their sessions. A private repo on GitHub's free plan may not get branch protection; check, and record what applies.
