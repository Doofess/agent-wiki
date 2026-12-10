# 2026-12-10 current directory: #400 session 6, the Project's research and a grilling

Continues [session 5](2026-12-10-current-directory-implement-spec-5.md). The handoff is on #400 (comment of 2026-12-10, 15:40). Integration tip `Doofess/marshell@dab44b00` at the end.

## Before the usage reset (2026-12-10, until 15:00)
- The last 2% of usage ran CI's checks on `current-directory-400` at `d6e611df` with a Haiku test-runner: Rust, `pnpm test` (8,966) and `pnpm build` all green.
- The owner fed the claude.ai Project nine research questions. Its answers (files in the owner's `OneDrive\Projects\Marshell`, dated 2026-12-10) and the owner's rulings went onto the issues: #429 (no Antigravity end hook up to 1.5.28; process-handle wait on Windows), #432 (foreground program in WSL through `/proc` over the 9P share; WSL 1 unsupported), #421 (Wispr Flow dictation lost because Ctrl+V reaches the program as ^V and native Claude Code binds nothing to it: Ctrl+V becomes the terminal's paste), #449 (GitHub OAuth App, web flow with loopback and PKCE, secret built in at release), #433 (command-finished banner at 30 s), #451 (mapped drives refused), #457 (Keybindings screen, 16 decisions), #455 (Linux build), #428 (recognised harnesses copy instead of typing).
- Found on the way: the fish script printed the nonce as text (#458) and PowerShell reported stale exit codes (#459), both on #400's branch; Grok Build on native Windows can take typed digits as a permission answer, which #400's branch already allowed (#464 to #466).
- Dogfood issues: #460 (row phrases), #461 (Changes file bars), #462 (brightness), #463 (Changes top bar, needs a spec).
- The owner pastes Project messages by hand, so they may be long (auto-memory).

## The grilling (2026-12-10, after 15:00)
- Three read-only cross-checks compared the queued tickets with PLAN.md, the glossary and the ADRs. Their findings for later slices sit on each slice's issue.
- The owner's decisions are on #421, #460, #461, #462, #464, #465, #466, #467, #238 and #429. New issues: #468 (#460's frontend half), #469 (Ctrl+C copies a selection), #470 (colour-blind themes, a future plan).
- Notable rulings: Title Case for titles, buttons and row phrases (sentences stay sentence case), replacing PLAN's copy rule; a region's Add copies in every tab; `marshell send` stays open to recognised harnesses, with a Grok-only guard still to be designed; Antigravity's fail-open hooks need no fix because #238 removes the approval cards.
- Glossary, committed `dab44b00`: Session tab, Command, Unread tab.
- A guard blocks running Antigravity outside the read-only agy-ask script, so #429's probes go to the live checker.

## Lessons
- A Project note can name the owner: strip names before a note reaches the repo (the #455 note does).
- The research notes' agents and the cross-checks found real defects on the integration branch before any builder started; the grilling caught a wrong fix design in #459 (comparing an exit code's value).
