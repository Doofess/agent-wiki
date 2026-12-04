# 2026-12-04: designer implement-spec run (spec #182), handoff

The implement-spec run of Doofess/claude-setup#182 (the designer), started on 2026-12-04 in a claude-setup lead session (claude-opus-5-5) and handed to a fresh session the same day. Background: [designer agent](2026-12-04-designer-agent.md).

## Set-up (2026-12-04)
- Tickets #190 to #201 and #203, all sub-issues of #182 with native `blocked_by` edges. #203 was added during the run (below), and it blocks #201.
- Integration branch `spec-182-designer`, cut from main at 8a61fb5. Glossary terms: Doofess/claude-setup@07c2dd9.
- Draft PR #204 closes #182, #190 to #201 and #203. Before the pre-merge review, set its closing lines to match the live checks (`docs/agents/issue-tracker.md`, "How work closes").
- The advisor is on (opus) for claude-setup (`advisor-switch`). Switch it off when the run ends.
- Step check, 2026-12-04: skill-writer, installer-dev and docs-writer each have the base check and the tip merge.

## Platform facts
platform-scout's notes are `shared/notes/windows/2026-12-04-designer-local-tools-install.md`, read-only with no installs:
- ImageMagick and Inkscape are machine-scope only, so they need elevation.
- resvg (`linebender.resvg`) and pastel (`sharkdp.pastel`) are winget portables. pastel gets no link, so find it by glob.
- svgo installs through npm.
- vtracer has no winget package. Its `visioncortex/vtracer` 1.0.0 release zip is unproven against the probe's trace.
- Python 3.13 by default prepends PATH. Detect it with `py -3.13`.
- rembg: `rembg[cpu,cli]`.
- Playwright's browser cache is `%LOCALAPPDATA%\ms-playwright`.

## The user's decisions during the run (2026-12-04)
- On Python 3.13, decided by the lead from the spec's "Node and Python are already the setup's": install it without prepending PATH (`PrependPath=0`), so `python` stays the setup's, and reach it through `py -3.13`.
- The user approved a line for the global rules' Scope section: "A session started as a named agent (`claude --agent`, such as the designer) is not the lead: its agent definition holds its job." It is ticket #203, for skill-writer. Without it, a designer session would read itself as the team lead.
- `tests/test_designer.py`, the text-pin seam, is the one the user agreed in the spec's seams. #190's builder added it to skill-writer's standing seams.

## Done
- #190 (skill-writer): the designer and design-critic agents in a root `agents/` folder, which the installer will copy like `skills/` and stays outside `.claude/agents` so it isn't the roster; the `designer-loop` skill; `tests/test_designer.py`. The builder also deleted the `tests/test_install.py` line that pinned no root `agents/` folder. Builder head 039196c, merged as 5f364b1, 1224 OK.
- #198 (installer-dev): Python 3.13 (override `/quiet InstallAllUsers=0 PrependPath=0`), rembg, and Playwright with Chromium, with `-Check` rows. Builder head 6b295b1, merged as Doofess/claude-setup@6813dfc, 1243 OK. It needs a live check after install on a PC without Python 3.13: does the override install silently and give a working `py -3.13`?
- #200 has a comment: README line 3 and the manual line 6 still say there are no agents at user level, so fix them there.

- #197 (installer-dev): resvg, ImageMagick 7, Inkscape, svgo and pastel by winget or npm. vtracer comes from its 1.0.0 zip, checked by SHA-256, into `%LOCALAPPDATA%\designer-tools\bin`, which is added to the user Path. `-Check` rows for each tool, and one for the Photoshop ProgID (Photoshop missing reads `kept`, not FAIL). Builder head 92b7761, merged as Doofess/claude-setup@bdd6eae, 1273 OK. It needs a live check after install on a fresh PC: the UAC prompts for ImageMagick and Inkscape, and vtracer's real download. Its catch, that `designer-loop` runs `inkscape.com` by bare name though Inkscape leaves it off PATH, is a comment on #191.

## State at the handoff
- `spec-182-designer` is at bdd6eae on origin, and the lead's checkout is on it, clean. No agent was running at the handoff.
- Frontier:
  - #191, #192, #193 and #203 (skill-writer);
  - #196 (installer-dev);
  - #199, after #194;
  - #200, after #196.
- Keep the builder worktrees `agent-a66f4361f18bddbe3` (#190), `agent-afe5c43cb93770404` (#198) and `agent-a40afb4475b90d91c` (#197) until PR #204 merges, for review fixes (`## Flow`).
- Then: `/code-review` on the integration branch, one builder per area for its fixes, the pre-merge review, the merge, `install.ps1`, the live checks (#198's Python override, #197's UAC and vtracer download, and #201's `designer` session), and the advisor off.

## Second session (2026-12-04)
- Resumed from the handoff with `spec-182-designer` at Doofess/claude-setup@bdd6eae. The step check still held for skill-writer and installer-dev.
- Four builders were dispatched at once, each in a fresh worktree: skill-writer on #191 (it also takes #191's `inkscape.com` comment), #192 and #193, and installer-dev on #196. #203 is queued for the next free slot.
- #192 (skill-writer): the `designer-brief` skill and its text pins. Builder head b5163b7, merged as Doofess/claude-setup@e76b4f5, 1277 OK. Its `SKILL.md` names designer-loop's scripts only in general terms, and #191's builder was told to name them.
- #193 (skill-writer): the `designer-taste` skill, with taste notes at `<OneDrive>\Claude\designer\taste.md`. The lead gave #196's builder that folder on 2026-12-04, following the spec. Builder head f815339, merged as Doofess/claude-setup@bc811c3, 1281 OK. The README and manual skill lists went to #200 as a comment.
- #203 (skill-writer) was dispatched once #192 finished.
- #203 (skill-writer): the Scope line in `global/CLAUDE.md`, word for word, pinned in `tests/test_global_rules.py`, with the same exception in `docs/manual.md:143`. Builder head ea7ace9, merged as Doofess/claude-setup@8cc8e17, 1282 OK.
- #191 (skill-writer): designer-loop's scripts `render.py`, `sheet.py`, `capture.js` and `contrast.py`, and the script test seam `tests/test_designer_scripts.py`. A missing tool makes a script exit 3 naming the tool, and its test skips. Inkscape is called by its full path. `designer-brief` now names the scripts. Builder head 079d2a4, merged as Doofess/claude-setup@3fc6a8e, 1298 OK. It needs a live check on a fresh PC: finding resvg through winget's links folder.
- On 2026-12-04 the user decided that #195's Photoshop tests are opt-in by an environment variable, so the suite never starts Photoshop. The builder must not run them itself; the lead arranges that run with the user.
- #194 and #195 (skill-writer) were dispatched once #191 merged.
- #196 (installer-dev): the `designer` command in `%LOCALAPPDATA%\designer-tools\bin`, which runs `claude --agent designer --settings ~/.claude/designer-settings.json`, plus the agent-file copy, the taste-notes folder `<OneDrive>\Claude\designer` (found through `Get-SyncFolder`) and 8 `-Check` rows. It also fixed README line 3 and the manual's line 6. Builder head 73af3d1, merged as Doofess/claude-setup@e2790ae, 1323 OK. It needs a live check after install: `designer` in each shell starts a real designer session at high effort. For #200: a terminal opened before the install won't find `designer`.
- #205 was added by the lead on 2026-12-04 (skill-writer: `setup-check` names the designer's `-Check` rows, a gap #196's builder found). It is blocked by #196 and blocks #201. Add it to PR #204's closing lines.
- #200 (docs-writer) and #205 (skill-writer) were dispatched once #196 merged.
- #200 (docs-writer): the manual's `### The designer` section and the designer skills in the skill lists. Builder head cfb831e, merged as Doofess/claude-setup@dd41780, 1323 OK. Lines it wrote ahead of the code went to their tickets as comments on 2026-12-04: #194, #195, #199 (`app-icon` in the Tool policy list) and #201 (the plugins, and the manual's "no plugins" lines).
- #205 (skill-writer): `setup-check` names all 18 designer `-Check` rows, pinned by `SetupCheckDesignerRowsTest`. Step 7 now allows the repo's `agents/*.md` in `~/.claude/agents`. Builder head ff1f1c1, merged as Doofess/claude-setup@e660cd7, 1324 OK.
- An open question for the review and the live check, from #205's builder reading `install.ps1:4252-4256` at ff1f1c1: `-Check` starts each shell with the process's old PATH, so the `designer in <shell>` rows may read `not found` until Claude Code restarts after an install or repair. If the live check confirms it, it goes to installer-dev: re-read the user Path for those probes.
- #195 (skill-writer): `designer-photoshop`, with the opt-in Photoshop tests (`DESIGNER_PHOTOSHOP_TESTS=1`). Builder head c3c76b4, 1334 OK, 7 skipped. The user approved the opt-in run on 2026-12-04, and the builder was resumed to run it before the merge. No probe proved three of its parts: a `../../../` include, dialogs switched off once in `lib.jsxinc`, and the PNG alpha from Save for Web.
- Process note: #205's builder ran two git calls in one shell call (friction it reported itself, with no harm done).
- #194 (skill-writer): `designer-app-icons`, with one reference per platform, `compose.py`, `export.py` (`--small`, taken from `app-icon`) and `check.py`. Builder head 653c265, merged as Doofess/claude-setup@fffdb97, 1342 OK on the merger's rerun. It needs live checks for what `tauri icon` writes, whether NSIS accepts the `.ico`, and Icon Composer (once there's a Mac). For #199: no repo file reads the user-level `app-icon`. The mentions left are `settings.json:33`, `tests/test_template.py:19` and `docs/manual.md:791`.

## agy text-to-image (2026-12-04)
During the run the user asked that the designer also use the Antigravity CLI (`agy`, 1.5.20 on this PC) on their Google AI Plus subscription for text-to-image. They decided:
- It goes in a follow-up issue after #182 merges, built once a single-image probe proves agy can do it headlessly.
- It is the default for raster images (photos, illustrations, textures, mockup backgrounds). Recraft stays first for vectors, icons and logos. The designer says which it used and why.
- An agy image is not a paid step, but it is capped: the designer asks before going over a set number of agy images per job, and stops and says so when the quota runs out.
- Permissions are the narrowest setup that works: a scratch workspace and per-run `--settings`. If nothing narrower than `--dangerously-skip-permissions` exists, the lead goes back to the user.
- `agy --help` (1.5.20) lists no image subcommand, so images would come from the agent inside an `agy -p` turn. A read-only research agent was dispatched; its findings go to a page here.
- #195, follow-up: the opt-in Photoshop run (user-approved, 2026-12-04) passed all 4 tests on the second rerun. The fix d3ed911 runs each COM call in a child `pwsh` that the wrapper starts and ends at the timeout, because `Stop-Job` waits for a blocked call. Builder head efae658, merged as Doofess/claude-setup@086e0ec, 1353 OK, 7 skipped.
- #199 (installer-dev) was dispatched once #194 merged.
- Also on 2026-12-04, the user approved one image probe and, if the probe worked, installing agy with a `-Check` row (`kept` when missing or not signed in). The probe failed with HTTP 500 (Plus bug, issue #1202). Findings: [agy image generation](../shared/agy-image-generation.md).
- #199 (installer-dev): the `app-icon` override was dropped from the template. `Remove-RetiredSkills` deletes `~/.claude/skills/app-icon` after a backup on every install, and `-Check` has a `Retired skills` row that reads FAIL while the folder is there. The lead accepted both choices as the defaults (the user can still object). The skill count went from 11 to 10 in the README, the manual and CLAUDE.md. Builder head 3d1b142, merged as Doofess/claude-setup@2ed5d44, 1361 OK. The real deletion needs a live check after the install. Check that #205's row test covers `Retired skills`.
- The agy idea is parked as Doofess/claude-setup#206 (`needs-info`, the user's choice on 2026-12-04).
- #201 (installer-dev) was dispatched once #199 merged.
- #201 (installer-dev): the designer plugins (logo-design, frontend-design, a user-scope record of mattpocock-skills), installed and disabled at user scope, with a `Designer plugins` row. Claude Code 2.1.336 can't pin a marketplace to a commit (that needs a feature flag), so the installer keeps its own checkout of `logo-design-skill` at e9eaddc and adds it as a local marketplace (`install.ps1:2424` at 2611a26). Whether that installs cleanly is unproven, so it needs a live check. The 2026-11-30 pin "nothing enables, disables or updates a plugin" is narrowed to everything except `Install-DesignerPlugins`. Builder head 2611a26, 1382 OK, with the merge in progress. For the live check: in `designer`, the skills of logo-design, frontend-design and mattpocock-skills (`grilling`) are listed, and a plain session in another folder lists none.
- #201 was merged as Doofess/claude-setup@47619a2, so every ticket is in. Matt's `code-review` (Standards and Spec axes) was started on `spec-182-designer` against 8a61fb5.

## Code review (2026-12-04, Matt's `code-review` on `spec-182-designer` against 8a61fb5)
- Standards: two hard findings. #201's commit edited skill-writer's `skills/setup-check/SKILL.md`; the lead accepted the content and kept it as a process note. Some text tests pin Method wording: `tests/test_designer.py:208-213` (#192), `275-294` (#190) and `430-435` (#194). There were also about 15 smells, most of them duplication in `install.ps1`.
- Spec: the installed rembg, vtracer, svgo and pastel are wired into no skill; `birefnet-general` is never named; story 52 (token cost measured) has no ticket; ImageMagick is never upgraded in place. Three additions were kept as harmless: `photoshop.ps1 run`, the taste conflict-copy merge, and the `Retired skills` and `Python 3.13` rows.
- The user decided: story 52 is measured in the post-install live check (`/context` in a fresh designer session, recorded here); the `install.ps1` duplication is deferred to Doofess/claude-setup#207; the JSX boilerplate moves into `lib.jsxinc`, with one more opt-in Photoshop run.
- The lead skipped Standards finding 4 (the price rule stated twice), because #195's ticket asked for the rule in that skill.
- Fixes routed: #191's builder was resumed (tool wiring, `birefnet-general`, skill-writer's seam line), as were #194's (tests, `PARTS`, hidden coupling, two duplications) and #195's (JSX into `lib.jsxinc`, `Get-PsProperty`). #197's builder couldn't be resumed (a previous session), so a fresh installer-dev builds on its branch (the ImageMagick upgrade). Still queued: #190's critic "reviewer" term and test pins, and #192's test pins.
- Fixes back, all green on 47619a2. #194 at 555bde9 (1382 OK): the Apple wording pin is now a script-seam test, `render.py` gained one `tool()` finder, and `check.File` is the shared source. #191 at 894f9c3 (1389 OK): new `trace.py` (vtracer, with a `viewBox`), `cutout.py` (rembg through `py -3.13`, always `-m birefnet-general`, pinned as a hard rule; the test skips unless the 928 MB model is present) and `optimize.py` (svgo, with every id kept). Its live check: `trace.py` against vtracer 1.0.0, because this PC has 0.6.5. #197's ImageMagick fix at 87d3ed6 (1388 OK, a fresh installer-dev): an existing ImageMagick 7 goes through `winget upgrade`. Its live check: a real upgrade, the UAC prompt, and whether the old folder is removed. #195 at c23bc53 (1383 OK): `lib.jsxinc` gained `withPixels`, `withSource`, `withDuplicate` and `stem`, and the user approved a second opt-in run.
- One merger was dispatched for #194's, #191's and #197's fixes. #192's builder was resumed for its pins. A fresh skill-writer builds on #190's branch for the critic term and #190's pins.
- Friction: #195's builder reported that the worktree isolation check refused a shell loop with no git call in it (a syntax check), so it ran the loop as a Python script instead. Check this at the retro.
- Merged on 2026-12-04. #194's, #191's and #197's fixes as Doofess/claude-setup@f8b37d2, 0dcd3d4 and 5469a6a (1395 OK). #195's fix as 7de53e1 (1396 OK); its second opt-in Photoshop run passed all 4 tests the first time (179 s). #192's fix (66fb5da) and #190's fix (267e547, a fresh skill-writer, moving three craft promises into designer-loop's Hard rules) went to a merger together. #191's builder was resumed once more for the wording pin at `tests/test_designer.py:276` that its own review fix added.
- Friction, seen twice (#190's fixer and #195's merger): a foreground `python tests/run.py` was killed with exit 137, and a background rerun passed. The suite now runs past the shell's default 2-minute timeout. This is a SIM candidate: the agent files should say to run the suite with a long timeout or in the background.

## Third session (2026-12-04)
- Resumed with `spec-182-designer` at Doofess/claude-setup@173aa0a in the lead's checkout, 6 commits ahead of origin: #192's fix (1b13447) and #190's fix (173aa0a) were merged, but not pushed.
- #191's builder had committed its wording-pin fix (9983934: the local-tools promises move into designer-loop's Hard rules, replacing the pin at `tests/test_designer.py:276`). It never reported, and it left its worktree mid-merge of the integration tip, with conflicts in `skills/designer-loop/SKILL.md` and `tests/test_designer.py` against #190's fix, which had also moved craft promises into Hard rules. The lead aborted that merge and sent one merger to merge 9983934 directly, with a resolution that keeps both sides' rules, then to push.
- #191's fix merged as Doofess/claude-setup@813b123 (1391 OK, 7 skipped; mod 93/93) and pushed. With it, every code-review fix is in. The merger also dropped `test_the_rubric_holds_the_logo_ui_icon_and_windows_icon_rules`, as #190's fix fa84535 had done on purpose. It left one nit: two blank lines between methods in `tests/test_designer.py`.
- PR #204's closing lines were set on 2026-12-04. Closes: #190, #192, #193, #195, #200, #203 and #205. Refs, waiting on the live checks after the install: #182, #191, #194, #196, #197, #198, #199 and #201.
- The exit-137 friction (above) matches [sim 0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md): the agent files already say "Bash timeout 600000", so the cause is still unknown. The lead offered to diagnose it before any rule changes.
- The cause of the exit 137 was settled on 2026-12-04: the user killed those two suite runs themselves. It is no setup friction, so there is no SIM attempt and [sim 0008](../sim/0008-whole-suite-too-slow-for-ticket-loop.md) is unchanged.
- Pre-merge review, round 1, at 813b123: 8 findings (2 important: `withSource` in `lib.jsxinc` can close the user's unsaved document; `Add-UserPathEntry` doesn't broadcast WM_SETTINGCHANGE). Two read-only verifiers were sent: Photoshop (2) and installer (6).
- Round 1's findings were verified on 2026-12-04, and all 8 hold. Two are narrower than the review said: new Windows Terminal tabs reload the environment since WT 1.18, so only shells Explorer starts stay stale; and the plugin-errors finding matters mostly for deprecation warnings. One is more serious than a nit: untracked files in the pinned `logo-design-skill` checkout reach the installed plugin, because 2.1.336 copies the folder whole. Four fresh builders were sent at once, each in its own worktree from 813b123: installer-dev ×3 (the Path broadcast and `%VAR%` entries; the Photoshop row's exe check and the version-number folder sort; the pinned checkout's untracked files and plugin errors) and skill-writer (`withSource` never closing a document it didn't open, the export's temp-name collision, and `export.py`'s ImageMagick sort). `withSource`'s opt-in Photoshop test needs the user's approval to run.
- On 2026-12-04 the user decided: (1) run `withSource`'s opt-in Photoshop test once the P-A fix lands; (2) #194 closes once the `tauri icon` and NSIS checks pass, and the Icon Composer check becomes its own issue, for when there is a Mac.
