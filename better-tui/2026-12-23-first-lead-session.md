# The first lead session, and the bundled font grilled again (2026-12-23)

Lead `better-tui-lead-eefa`, the first session of `Doofess/better-tui`'s own lead, at `Doofess/better-tui@a34c2b5`, Claude Code 2.1.357.

## The plan the owner agreed ("recommended on all")
- In parallel: #12 (the writing Project's README, `CONTRIBUTING.md`, the new description, 1.2.3) on branch `i12-readme`; #8, #9 and #10 on `setup-8-9-10`; engine-scout on what changed from 2.1.353 to 2.1.357 and on hiding agent rows (#6); a live check of #4. Then two pull requests, then #13.
- #13: the manifest drops `needs` and cuts each `does` to one sentence, as claude-setup did.
- #7 closed as overtaken: claude-setup's installer has set up nothing for better-tui since 2026-12-19. The owner was asked whether terminals had frozen since and did not say; the cause of the 2026-12-04 freeze was never found.
- Found: README.md, the manual and the new README's brief said the plan meters show what is left; they show what is used (GLOSSARY.md).

## The bundled font, grilled (it continues [the 2026-12-18 page](2026-12-18-better-tui-bundled-font.md))
Round 1, the owner, 2026-12-23:
- Q1: the whole look: JetBrains Mono Nerd Font becomes the terminal's font, not an icons-only font behind the user's own (the lead's recommendation, not taken). It revives what was dropped on 2026-12-19.
- Q2: ADR 0006's rule stands: nothing is installed or edited until the user says so.
- Q3: the cards get Symbol icons where there is no Nerd Font, as a ticket of its own, the symbols approved from pictures first.
- The owner's goal, in his words: "have that font installed with the mod, telling the users that the mod does this before and after the install when it will ask users to restart their terminal".
