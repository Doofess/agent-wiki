# Several lead sessions at once (grilling, 2026-12-16)

The owner asked (2026-12-16) for two lead sessions to run a spec each, "in touch with each other and not interfering". Facts: `shared/claude-code-engine-facts.md` "Two sessions on one PC" (2.1.348); the repo map of 14 one-lead assumptions came from an Explore agent's report the same day (not filed; its points are in the decisions below).

## Decisions, round 1 (the owner: "yes to all")
- Q200: global (the lead launcher and chief-of-staff serve every project with a lead agent); claude-setup's own parts (merger, live check) adopt it first.
- Q201: every lead session starts in the main checkout, which stays on main and clean; each spec's integration branch lives in its own integration worktree, where its merger works; the launcher keeps its worktree refusal (C17); agents run main's setup.
- Q202: any number of lead sessions.
- Q203: lead settings set `crossSessionInbound: "accept"`; `lead <name>` passes `--name lead-<name>`.
- Q204: a lead messages every other running lead at fixed moments: spec start (spec, integration worktree, areas), before a merge to main and before install.ps1, before a live check that edits Terminal settings, before an advisor switch, at spec end.
- Q205: a new spec touching a builder area another running spec touches goes to the owner before it starts.
- Q206: a live-check scratch subfolder per lead session, `C:\dev\livecheck-scratch\<lead name>`; empty_scratch.py empties only that, literal paths only.
- Q207: the advisor goes off only when no other lead runs large work.
- Q208: wiki: stage by name (SIM 0011's #214 folded in); a SIM number is claimed by pushing the record at once, a rejected push takes the next; each lead files only its own scouts' notes.
- Q209: only the merging lead runs install.ps1, from the main checkout after a pull, telling the others first.
- Q210: never detach the shared main checkout for a review; a temporary worktree.
- Q211: glossary terms Lead session and Integration worktree (written on branch `multi-lead`).

## Decisions, round 2 (the owner: "yes to all")
- Q212: a bare `lead` names its session `lead-<4 random hex>`, `lead 353` names it `lead-353`; a lead messages every session whose name starts `lead-`.
- Q213: the lead creates the integration worktree at implement-spec's step 3, `.claude/worktrees/spec-<n>` on branch `spec-<n>`, and removes it with its branch once the PR merges or closes; running specs keep their names.
- Q214: a lead never commits in the main checkout; its git writes there are `git pull` on main and `git worktree add`/`remove`.
- Q215: another lead may answer an announced merge or install with "hold" while mid-merge or mid-install; the announcer waits for its "done", at most 10 minutes, then goes ahead and tells the owner; no reply within a minute: go ahead.
- Q216: a lead's messages are information to the other; only "hold"/"done" pause; a decision is relayed to the owner by the lead that receives it.
- Q217: one wiki history page per spec; each lead writes its own spec's page and shared pages, by name.
- Q218: one spec per lead session at a time (grilling and filing alongside are fine; implement-spec waits).
- Q219: ADR 0005, written on branch `multi-lead`.
- Q220: the spec's end-to-end check is two real lead sessions with a dummy spec each; parts tested at their seams (launcher, empty_scratch, roster) first.
