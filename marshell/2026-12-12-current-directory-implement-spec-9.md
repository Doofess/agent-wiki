# 2026-12-12 current directory: #400 session 9

Continues [session 8](2026-12-11-current-directory-implement-spec-8.md), from the handoff on #400 (8 → 9). The lead's worktree is `current-directory-400`, draft PR #419.

## Merged (2026-12-12)
- `f2c82a88`: `main` merged in, bringing #493's merger clean step (SIM 0030 attempt 2). It had never reached this branch.
- #503 `fb1713b2`, after four review rounds. Cold start: a WSL `gitdir:` keeps its checkout; restore never waits for WSL; a test seam `files::fake_wsl`.
- #516 `55ec2a71`: keys a harness read itself don't count as typing. ADR 0007 names three known windows (`4813e029`, the lead's one-line doc fix).
- #510 `dd393838`: the hold check and the write are one step under the holds lock (`Holds::unless_held`).

## #410 (Resume), still open at the time of writing
Five review rounds, each finding new Important holes. Rulings 15–23 and 32–48 are on #410. Ruling 48 makes the sixth round the last. Any further spelling hole goes to #514's checked-path type and the release's known holes, as ruling 11 did for #505. The final round runs as a fresh core-builder from `worktree-agent-a7f07a8e0062430b8` at `b97c8398`.

## Owner's rulings, session 9 (all as recommended unless noted)
- **#410:** 15–23, 32–38 (2026-12-12 issuecomments -7648058131, -7648255980, -7649067087, -7650093666), 41–43 (-7652238656), 44–46 (-7653129212), 47–48 (-7656972433).
- **#516:** 39 (three typing windows accepted as known limits in ADR 0007) and 40 (non-interactive harness runs count as in front).
- **#520 (the Files tree never loads, dogfood):**
  - 30: #521 fixes the hidden failure inside #400.
  - 31: #520's repro joins #400's live check.
- **SIM 0059 (rulings 24–29):** the SessionStart note compares HEAD with `origin/main` on setup paths, and marshell-ship fetches `main` after a merge. Not built yet: its `.mjs` setup-writer waits for a TypeScript slot.

## Filed
- #518, the launched_harness and PowerShell load flakes.
- #519, launched tabs with no recorded conversation.
- #520 and #521, the Files tree.
- #522, the version shown nowhere.
- #523, after #400.
- claude-setup#284, the user-scope plugin leak.

## Disk and memory
- 2026-12-12: drive C fell to 32 GB free, and low memory stopped builders' test runs (WoW was running).
- With the owner's OK, the lead deleted the `target` folders of 29 idle worktrees by literal path, which left 850 GB free.
- After #493 reached the branch, each merge's clean removed 32–40 GiB (SIM 0030).

## Lessons
- **A setup fix merged to `main` doesn't reach a running spec** until `main` is merged into its integration branch. SIM 0059.
- **#410's bar and click see different facts**, the bar quietly and the click by checking. Each round found a new case where the click refuses and the next bar shows the same plan. The general rule that closed the loop: remember what a click finds that the bar couldn't check (ruling 41). Write that kind of rule first.
- **#410 round 5 hit #505's root cause again:** a check judged recorded text, and the code opened a converted spelling. Until #514's checked-path type exists, a path check must judge the converted path that is actually opened.
- **Briefs and reviewer findings go on the ticket.** #503's round 1 findings weren't on the issue, so the next reviewer couldn't check them.

## Update, 2026-12-13 (end of session 9)
- **More merges:** #414 `bdc805da`, #511 `8124f00b`, #521 `f59b8cbc`, #424 `757c8bfa`, #412 `da151498` (3 review rounds), #524 `7aa686e6` (5 rounds; a fresh builder took over after round 3), #440 `d74b0391`.
- **More rulings:**
  - 49: SIM 0059's new-session line fires for `CLAUDE.md`, `AGENTS.md` or `SCOPE.md`, not hooks; Claude Code reloads hooks.
  - 50 and 58: #443 adds three capability entries.
  - 51 and 52: #413's Mode ▸ and close prompt.
  - 53 and 54: the shell panel never starts a distro; cmd never starts in a share.
  - 55–57: own agents in History split into #526 and #527; the importer never reads a WSL share; History's copy command follows ruling 1 of #437.
  - 59: zsh and fish (#450 stages 3–4) move out to #528, to save build time.
- **Handoff:** issuecomment on #400 ("Handoff, session 9 → 10"). It lists the in-flight branches #443, #526, #413 and SIM 0059 with their heads.
- **Lessons:**
  - **Fix rounds opened their own holes in three tickets** (#412, #524, #443): a mapped-drive gate judged too early, an unbounded lookup per move, a panic that skipped the notice. A reviewer brief that says "grade by what a person hits; theoretical races are Minor" ended #524's loop at round 5.
  - **One parser for share spellings:** `files::after_two_separators` / `wsl_distro`, added in #412. `wsl::share_distro` disagrees with it, and that's listed on #514.
  - **A builder misreported a full green** after cutting the output with `head`. Briefs now ask for each run to be logged to a file and for cargo's own exit status to be quoted.
  - **Long builder runs** (#443's took about 7 h) were mostly cargo-lock waits while two other Rust agents ran.
