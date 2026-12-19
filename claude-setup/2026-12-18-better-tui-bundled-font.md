# better-tui with a bundled font (question, 2026-12-18)

On 2026-12-18 the owner asked whether better-tui can bundle its font, so that installing the plugin applies it for users who never run install.ps1. Facts are in `shared/claude-code-engine-facts.md`, "A plugin and the terminal font". In short: the plugin can carry the font, nothing runs at install, and applying it takes a session-start hook or a command the user runs. Windows Terminal is reached only by editing the user's settings.json or by adding a profile of its own. As of `Doofess/claude-setup@b152f1d`, install.ps1 installs JetBrains Mono Nerd Font through winget and sets it as Terminal's default, and better-tui falls back to words when no Nerd Font is found.

The lead's recommendation went to the owner: an opt-in `/better-tui:font` command, not a silent change at session start. The decisions are below.

## Decisions (2026-12-18, the owner: "this way is better UX", then "yes to the rest")
The owner chose automatic over the lead's opt-in recommendation: better-tui installs the font itself at the first session start.
- Q1: at the first session start, install JetBrains Mono Nerd Font for the current user and set it as Windows Terminal's default font, backing up settings.json first as install.ps1 does.
- Q2: do nothing where the terminal already uses a Nerd Font (the owner's PCs after install.ps1), and do it only once per PC (a marker file); a font the user later switches back stays.
- Q3: one line in that first session: what it installed, that Terminal may need a restart, and how to undo it.
- Q4: `/better-tui:font off` restores the backup and removes the font; `BETTER_TUI_NO_FONT=1` opts out; install.ps1's `-KeepFont` and `-SkipFont` set it.
- Q5: Windows Terminal only; VS Code, Marshell, macOS and Linux get the one-line hint.
- Q6: the builder first proves live that the mod can run PowerShell and write outside the config folder, and whether Terminal picks up the font without a restart.
- Q7: it goes through a spec (better-tui plus installer tickets): the owner types `/mattpocock-skills:grill-with-docs` next.
Beside it, the same day: black agent names on the agent-row chips (revising Q158), filed as #395 for better-tui 1.1.5 after #393.

## Beside it: the light-terminal greys (2026-12-18)
- #393's builder measured the cause of the owner's faint greys: the session was in the built-in `dark` theme (`~/.claude/settings.json` theme "dark") on a light terminal, where `inactive` #a8a8a8 reads at 2.18:1. better-tui-light already draws it at 8.13:1, and no faint attribute was involved. #393 was closed, and its change was dropped (its shimmer gap would fall below #385's 0.07).
- The owner: "make it as seamless as possible for the best UX we can achieve". So #396: each session takes `custom:better-tui-<kind>` from its own terminal background when the user's theme is `dark`, `light`, `auto` or a better-tui one, never writing the settings file. This revises "better-tui never changes the setting". mod-dev is building it on `light-greys` beside #395, both for 1.1.5. The probe of the settings route comes first.
- On the same day the owner asked about the official marketplace. From Anthropic's pre-submission checklist: better-tui lacks a plugin-level LICENSE or a `license` field (blocks), and a silent font install would meet the security scan's "undisclosed behaviour" rule. Put to the owner.
- 2026-12-18: the owner found the light orange "a tiny touch too vivid", then asked to match Anthropic's orange. Anthropic's brand-guidelines skill (anthropics/skills) names #d97757; Claude Code's dark `claude` is #d77757. On #f6f5f3, #d97757 reads at about 2.9:1. The owner chose (recommended on all): on light, #d97757's hue and chroma darkened to 4.5:1 for words, the shimmer step kept at 0.07 or more, dark unchanged, in 1.1.5 after #395. This revises #385's vivid rule. Filed as #397.
- 2026-12-18: #395 built (`worktree-agent-a3b32d2a68deefc38`, b6153a5, 1.1.5; 1683 OK, mod 340). It draws black names on the conversation chips' fills: red #f04747, blue #6a9bcc, green #16a34a, yellow #ca8a04, purple #857fbd, orange #d97757, pink #c7668a, cyan #0891b2, each 5.70 to 7.17:1 with black, so none needed lightening. Each colour's mapping comes from the 2.1.348/349 drawn probes. It waits for its live check behind #388's. The builder found five dark reference values (diffAdded and four more) missing from the 2.1.352 binary, so engine-scout is re-measuring the table. The `docs/images/session-cards*.png` pictures still show white names and need new pictures once 1.1.5 lands. #397 is building on #395's branch.

## Paused (2026-12-18, the owner: "stop for now")
The owner paused all work. I stopped the running agents and stopped three demo windows they left, through stop-demo.ps1 with their tokens. Terminal's settings hold no live-check profile. `~/.claude/themes/better-tui-light.json` was last written at 16:03 by a stopped demo. Installed better-tui 1.1.4 rewrites it at its next light session if the text differs.
State, to resume:
- `light-greys` (better-tui 1.1.5, not pushed) at f1a3bfc holds #395 (black chip names, live-checked) and #397 (Anthropic orange #b35536 on light, live-checked).
- #396 (per-session theme) is built on `worktree-agent-a4f1e8df2489ae6ac` (ced6325, 1683 OK, mod 348). Its settings.read route was proven in a `-p` probe. Its live check of two windows at once was stopped before any result. Open: the theme does not follow a mid-session background change, because the engine does not re-merge settings; an engine-scout question was stopped. Owner questions are pending: accept its glossary and ADR 0004 revision (recommended yes); accept its test-only reader plugin as the seam (yes); one line in the live-check skill that the mod overrides `-Theme dark/light/auto` (yes).
- #398 (five 2.1.352 dark colours) has a builder stopped on `worktree-agent-a89647bec87f17cdf` (17f947c). It was mid-report: its tip merge was a no-op. Read its branch before resuming.
- #388 burst capture: PR #399 (burst-capture at daccf82), with one review round done at daccf82: built-in 1 important (a burst could report a turn running that never started), Standards judgement calls, and Spec notes. All six fixes are on `worktree-agent-acb9b3412bcb7a2e8` (a81bd12, 1692 OK), not yet merged into burst-capture and not yet recorded. The live check after the fixes passed the turn-coverage and contrast checks (all 20 frames running, no row under 4.5:1) but caught no shimmer in 2.86 s. A 12 s retry was stopped. The review worktree `%TEMP%\pre-merge-doofess.claude-setup-399` is kept. Owner questions pending: keep fix 4 (untestable reorder; yes), add "Burst" to the glossary (yes).
- Pending with the owner: the licence for better-tui (MIT `license` in plugin.json, recommended), whether the official marketplace matters (decides the font spec's automatic install), and the font spec's `/mattpocock-skills:grill-with-docs`.
- 2026-12-18, resumed. The owner: "no hand checks since i'm going out, defer them until i say", then "recommended on all" to every pending question. Accepted: #396's glossary and ADR 0004 revision, its test-only reader plugin as the seam, the skill line (filed as #401, blocked by #396), #388's fix 4 kept, "Burst" in the glossary (106537e), the licence (filed as #400, MIT `license` in plugin.json, 1.1.5), and for the font spec, automatic install disclosed plainly in a first-session message and the README, so the plugin stays listable in the official directory. The lead reads "hand checks" as checks that need the owner at the PC; the live-checker's demo captures go on. Running: merger #398 into light-greys; merger #388's fixes into burst-capture; mod-dev #400; live-checker #396; engine-scout on mid-session settings re-merge.
- 2026-12-18: #396 failed live, so it does not go in 1.1.5. A mod cannot set the drawn theme (see the engine facts page, "The drawn theme"). Options for the owner: (1) a launcher (install.ps1) passing `--settings` with `custom:better-tui-<kind>` from the window's background, which covers only install.ps1's PCs, and `lead` already passes a `--settings` (two do not merge); (2) the user's theme `auto` (built-in light and dark per window, proven); (3) config.set, refused for custom themes. The branch `worktree-agent-a4f1e8df2489ae6ac` (ced6325) is kept unmerged.
- 2026-12-18: PR #402 (better-tui 1.1.5: #395, #397, #398, #400) opened at fc9e4e2, its review round running. The built-in review found that generated themes still correct the eight `*_FOR_SUBAGENTS_ONLY` keys, so with a better-tui theme the conversation's chips no longer match the rows and black reads under 4.5:1. PR #399 (the burst) had its second round at fb59e42 after the gate refused the first round's record: the merger had pushed the fixes before the lead recorded. Three important findings (any user row counted as the -Then, a failed Read-Turns counting as "not ended", fallback transcript offsets) went back to the builder.
- 2026-12-18: PR #399 (#388, the burst capture) merged as `Doofess/claude-setup@9f1cfe2`. It took two review rounds: the gate refused round 1's record because the merger had pushed the fixes first. Round 2 found three important turn-detection gaps, all fixed with tests. The final live check at d32070c found the -Then's own user row in a real transcript: the turn ran through all 30 frames, the shimmer showed in 6 of them, and no row was under 4.5:1. No install was needed: the project plugin loads from the checkout. Friction for a SIM offer: a lead that briefs a merger to push a PR branch carrying review fixes before it records the reviewed head forces a second review round. Pushes of review fixes wait for the record.
- 2026-12-18: PR #402, better-tui 1.1.5 (#395, #397, #398, #400), merged as `Doofess/claude-setup@fdeee72`. One review round at fc9e4e2 found six points, all fixed:
  - the generated themes had kept correcting the eight `*_FOR_SUBAGENTS_ONLY` chip keys, so under a better-tui theme the conversation's chips moved off the rows' fills;
  - a duplicated lab-to-LCh line, an untested lightening search, duplicated test constants and the `orange()` name;
  - a false manifest line.
  The record was taken before the fixes were pushed this time. Final live checks under both generated themes passed: chips #d97757 in both places with black names at 6.73:1, orange #b35536 on light and #d77757 on dark, 0 rows under 4.5:1. The diff-colour check found the light theme's changed-word shading under 4.5:1 for its #333333 text (3.14:1 on #2f9130, 3.73:1 on #d86975; 1.1.4 had 1.85:1 and 2.74:1). That is left to #403. The session-cards docs picture still shows white names and needs a refresh from the installed 1.1.5.
- 2026-12-18: better-tui 1.1.5 was installed on the dev PC (install.ps1 exit 0). The 1.1.6 integration branch `diff-words` (tip acab539, not pushed) holds:
  - #404, the three manual pictures retaken from the installed 1.1.5, with their alt text;
  - #403: on light, each changed-word fill is lightened by lightness alone to the darkest at which #333333 reads 4.5:1. On #f6f5f3 that gives added #4eae4d and removed #e97884; dark is unchanged.
  Its live check passed. The removed word stands 0.066 (OKLab) from its line #f1949c, a subtle step; on greyer light backgrounds the word and line fills meet or invert. Both points went to the owner on 2026-12-18 (recommended: lighten the removed line to 0.07; the greyer backgrounds to a follow-up). The 1.1.6 review and merge wait for the answer. A finding of the builder's: the diff text #333333 is the light base's code colour, not the theme's `text` key, which is #000000.

## Icons on any font, colours without a custom theme (2026-12-19)
- The owner, 2026-12-19: "Then we look for a way to achieve icons on any font and we also look for a way to achieve the same results without the need of a custom theme". The automatic Font setup (Q1–Q7 above) is on hold for this. Research went to a Windows scout (notes `shared/notes/windows/2026-12-19-icons-without-nerd-font.md`), a Claude Code scout (`shared/notes/claude-code/2026-12-19-colours-without-custom-theme.md`), and, at the owner's request, a Fable agent.
- The Windows scout, 2026-12-19, Windows Terminal 1.25.3131.0 (proven on the dev PC): no route draws Nerd Font icons without a Nerd Font, and Terminal's built-in glyphs don't cover U+E0A0. Plain Unicode works: Cascadia Mono itself holds ◷ ◴ ▦ ◉ ⬢ ◆ ☻ ≡.
- The owner, 2026-12-19: "if no icon for git then the fallback is 'Repo :'". Where no fitting Unicode glyph exists for the repo piece, the any-font set draws the label `Repo :`.
- Open with the owner: Q1 (drop Font setup if icons work on any font), Q2 (the Unicode look rules), Q3 (Nerd Font icons kept where present), Q4 (priority order when no route keeps everything without a custom theme), and Q5 (fold #405 into 1.1.6: the built-in review found that 1.1.6 regresses greyer light backgrounds against 1.1.5).
- The owner, 2026-12-19: a Fable agent's row in one constant red, more saturated than high effort's, with no neon pulse. Filed as #407, for better-tui 1.1.7.
- The owner, 2026-12-19, "yes to all" to the lead's Q1–Q5:
  - Q1: if icons work on any font, Font setup is dropped entirely and ADR 0004's rule stands. This supersedes Q1–Q7 of 2026-12-18 above, unless the research finds no way.
  - Q2: the any-font icons are one-colour Unicode in the bar's colours, one cell each, never colour emoji. The three repo logos become one plain repo symbol, or `Repo :`.
  - Q3: Nerd Font icons stay where a Nerd Font is recognised, the Unicode set everywhere else, and plain words only where the Unicode set can't draw.
  - Q4: when no route keeps all of the custom theme's results, the order is readability (4.5:1) everywhere, then the agent chips matching, then Anthropic's orange, then exact per-background correction. The custom themes stay as an option.
  - Q5: #405 is folded into 1.1.6 (PR #406): on every light background, the word fill is the darker of its pair, at least 0.07 from its line, and the text reads at 4.5:1 on all four diff fills.
- The owner, 2026-12-19, on the Fable agent's any-font set (`notes`: the Fable report of 2026-12-19, pictures in the lead's scratchpad):
  - approved the model ✻, effort ↯, context ≡, 5h ◷, 7d ▦ and time ◴; rejected ├ for the branch, which gets a word label instead;
  - Q8: one space after each icon;
  - Q9: the `BETTER_TUI_ICONS=words` override and the Mac, Linux and VS Code checks come later;
  - Q10: the repo's icon is the branch graph from git's logo (as in the Git Bash icon: a line with a side branch and nodes, no diamond, no colours), in the text colour; the Fable agent is finding a one-cell glyph;
  - Q11: labels change from ` : ` to an arrow everywhere, for example `Branch -> main`;
  - Q12: the glossary takes **Symbol icons** (any font), **Nerd Font icons** and **word labels**.
- The Claude Code scout, 2026-12-19, on 2.1.353 (notes `shared/notes/claude-code/2026-12-19-colours-without-custom-theme.md`): there is no route to the generated themes' colours without a custom theme. A theme's `base:"auto"` reads as dark and per-mode overrides are ignored; plugin settings drop `theme`; no hook reaches colours beyond `ui.render`. Plugin-shipped themes (`custom:<plugin>:<slug>`) work once selected. The dark #666666 rows are the terminal foreground drawn faint (SGR 2), which no theme can move. The 2.1.353 dark table is unchanged. On dark, built-in `auto` loses nothing; on light it stays readable for text but changes the look. Q13–Q16 (auto as the default, chips from the theme's chip keys, a mismatch hint, closing #396) went to the owner.
- better-tui 1.1.6 (PR #406, `Doofess/claude-setup@a12ceb8`) was merged and installed on 2026-12-19, closing #403, #404 and #405.
- The owner, 2026-12-19:
  - Q13: "first show me how it looks in dark and light", so a live checker is taking `auto` vs better-tui theme comparisons;
  - Q14: "why am i able to let the mod draw something without needing to change a setting but colors require the theme ... we can somehow build the color correction part without needing this", so the Fable agent is designing colour correction through `ui.render` alone;
  - Q15: yes, a one-line hint when the theme's kind doesn't match the terminal;
  - Q16: "i want to achieve my goals without needing to mess with the set theme", so #396 and #401 are closed not planned and #396's branch is removed;
  - Q17: the single arrow `→`;
  - Q18: arrows only in the status bar's word labels (`Time →`, `Branch →`, `Repo →`), so the subagent rows keep ` : `;
  - Q19: ⚷ (U+26B7) is the repo's Symbol icon.
- #407 built (4d5a092): the Fable red is #ff0b00 on #0C0C0C, #e20800 on #f6f5f3. It needs the owner's OK to aim Fable's light word at 4.5:1 instead of Q74's 7:1, since at 7:1 no red stays 0.07 from `error`. On mid-greys (#636363–#808080) it stands only 0.012–0.023 from `error`, which no colour at 4.5:1 can beat.
- The owner, 2026-12-19 (with a screenshot of a `Running Agent :` row): the Subagent wording and the arrow apply to the subagent rows too. Q18's "status bar only" is revised: `Running Subagent →`, `Ran Subagent →`, `Subagent →`, added to #408.
- The owner, 2026-12-19, Q20: yes. Fable's light word aims at 4.5:1, not Q74's 7:1, and the mid-grey shortfall is accepted (#407).
- The Fable agent, 2026-12-19, on colour correction with no theme (2.1.353; probe mod in the lead's scratchpad `fable\redrawprobe`, picture `fable\redraw-02.png`):
  - Why only drawing works: the engine asks the mod whether to draw 30 components, while every other colour is a theme-table lookup with no hook.
  - Proven by redrawing in the mod's own colours: the Edit/Write diff (`ToolResult` carries `structuredPatch`), the Spinner, Welcome, and assistant markdown (`AssistantMessage.text` is the source). Once the mod draws the assistant block, `CodeBlock` is not raised and fences show raw.
  - Unreachable: the input box, dialogs, thinking, system and error rows, toasts and engine syntax colours.
  - Proposed order: the diff, then the Spinner and Welcome orange, then other tool results and notices; markdown not now. The chips need nothing new, since the mod draws them.
  - Readable under any theme that matches the terminal's kind; a mismatched theme leaves the unreachable parts unreadable, which only the Q15 hint can address.
- The comparison pictures for Q13 (`compare-dark.png`, `compare-light.png`, 2026-12-19, installed 1.1.6): on dark, `auto` and better-tui-dark differ only in diff shading; on light, `auto`'s diff shading is pale, its greys are #5f5f5f against #4a4a4a, and its logo orange reads 2.89:1. The status bar orange and the chip match.
- #407 passed its live check (8 burst frames #ff0b00 at 4.94:1 with no flicker; light #e20800 at 4.52:1, 0.133 from high's letters) and is merging into `fable-red`.
- The owner, 2026-12-19:
  - Q13: "Auto theme looks good. almost no difference", so built-in `auto` is the recommended theme.
  - "yes to all" for Q21–Q26: redraw the diff first, then the Spinner and Welcome in the orange, then other tool results and notices; markdown not now; the generated themes stay optional until a later comparison; one spec, "better-tui with no setup".
  - Q27: "i would like to use the plugin like anyone else. no install.ps1 for me", so `install.ps1` does not set his theme.
  - Q28: yes, ADR 0006 "Colour correction through redraws, not the theme", and the glossary terms of Q12.
  - The goal statement: "i want this to be offical plugin so i can't change settings sliently but i can encourge users to change them. but in the end i want this to be really good out of the box, no settings changed."
  - Q29: "we don't need install.ps1 at all" (scope being confirmed).
  - Q30: at narrow widths, after the activity, the gap before the time goes to one space, then the agent's name is cut with `…` (#408).
- The owner, 2026-12-19, Q29: "I'm talking about the bettr-tui mod only". So `install.ps1` does nothing for better-tui: no plugin install, no theme move, no Nerd Font and no Windows Terminal font, and `-Check` drops its better-tui and font rows. The owner installs better-tui with `claude plugin install`, as any user does. `install.ps1`'s other jobs stay. The grilling's frontier is empty, and `/mattpocock-skills:to-spec` is next ("better-tui with no setup").
- 2026-12-19: the spec "better-tui with no setup" is #409 (lead `claude-setup-lead-f202`). Its manifest-only PR #410 merged as `Doofess/claude-setup@85f73fd` after one review round. The round's fixes: the cards' no-Nerd-Font fallback stays shipped, and the owner's Q32 keeps the installer's cleanups of what older installs left (clone plugin dirs, `SESSION_CARDS_NO_NERD_FONT` and `clear.json`, the VS Code Campbell take-back) as their own shipped entries. Q31 (the same day): on a subagent row too wide at narrow widths, the token count drops last and the name takes back the freed cells (#408).
- 2026-12-19: `implement-spec` started for #409 (lead `claude-setup-lead-f202`), integration branch `spec-409` in `.claude/worktrees/spec-409`, cut from `Doofess/claude-setup@c8f7c87` (better-tui 1.1.7). Tickets #413 (docs-writer), #414–#417 and #419 (mod-dev) and #418 (installer-dev); #419 is blocked by the other six. No other lead session was running.

## Handoff to a fresh lead session (2026-12-19)

The owner asked for a fresh session after this one was compacted several times. The state as of `Doofess/claude-setup@6252766` (main):

**Shipped on main today:**
- better-tui 1.1.7 (#412: Fable red #407, `Subagent →` #408), installed;
- better-tui 1.1.8 (#423: the pill in corrected cyan #420), installed;
- the live-check TaskStop recipe (#422, #411);
- the spec's manifest PR (#410).

The owner still has a hand check of 1.1.8: an idle background-shell pill should be cyan with no white fill (Q35).

**Spec #409 (`implement-spec` running, advisor on Opus):**
- **Integration branch:** `spec-409` in `.claude/worktrees/spec-409`, local tip `5630d3c`, 30 commits ahead of `origin/spec-409` (pushed at 0f96c96).
- **Draft PR:** #421, closing #409, #413–#419 and #425.
- **Merged, each live-checked where a window shows it:** #413 ADR 0006 and glossary; #414 Symbol icons, `Branch →` and the width fix (Q40), 1.2.0; #415 the theme hint as a status-bar row (two toast attempts failed on contrast); #416 the diff redraw with no fold; #417 the welcome redraw, `--agent` too (Q43; the spinner stays Claude Code's, as its props lack time, tokens and effort); #418 the installer leaves better-tui alone; #425 setup-check's repair passes no flags.
- **Open:** #419, the last ticket. Builder worktree `.claude/worktrees/agent-ab5a860b6c1405028`, running when this session ended. It covers the recolours, the glossary edits Q37/Q41/Q42 from #419's comments, ADR 0006's spinner line, the spinner manifest entry's name, and the slice's manifest end.
- **Builder worktrees kept until #421 merges** (per CLAUDE.md `## Flow`): agent-a14f47dca48a9c3fc (#416), agent-a583d729d3b454bad (#414), agent-a899e66cb0c266af2 (#415), agent-a8b892a054d35db6c (#417), agent-aa67b5417261046ec (#425), agent-ad7a77ead4eef0fb6 (#418). #413's was removed early by mistake; a fix there goes to a fresh docs-writer from `spec-409`.
- **Next steps:**
  1. #419: report, live check on its worktree, merge.
  2. Merge `main` into `spec-409`, as main moved to 1.1.8 and #422 after the cut (the version stays 1.2.0).
  3. Push, then run the review round on the integration tip through `lead:pre-merge-review`, recording `--pending` before any fix is pushed.
  4. Mark #421 ready and merge it.
  5. Install, then the end-to-end live check (#419's criteria) and a `machine-checker` `-Check` for #418.
  6. Retake the docs pictures (the old branch icon, `Ran Agent :`).

**#424** (a TaskStop-ended subagent shows `(stopped)`, the owner's Q38, better-tui 1.1.9):
- integration branch `taskstop-stopped`, cut from 6252766;
- builder worktree `.claude/worktrees/agent-a490f31b1a743c8f7`, running when this session ended;
- needs a live check with the TaskStop recipe at 60 columns.

**Open with the owner:**
- Twice a live-check demo's prompt showed keystrokes no agent sent (`DD`, then `d`; 2026-12-19). Ask whether they were the owner's. If not, a demo window may be taking keyboard focus, and that's a scout question.
- #426: a flaky runner test, needs-triage.

**SIM and friction offers not yet made:**
- live-checker shells writing stray files into the main checkout (twice);
- the merger pushing fixes before the record;
- `capture.ps1` gaps: no #d0d0d0 scheme, `-Theme` refuses plugin themes, no background shell for a pill check, and a window capped at about 68 rows.
- Handoff update, 2026-12-19: #424's builder reported. It is done at `c3d199c` on `worktree-agent-a490f31b1a743c8f7`: 1699 Python OK (one flaky capture test passed on rerun), 377 mod pass, validate OK, version 1.1.9. Next comes its live check on that worktree with the TaskStop recipe at 60 columns, dark and light. The transcript row should read `Ran Subagent → chipp… · Haiku ⚡ medium (stopped) 1m 0s` with the tokens dropped; the task list is the same with the tokens kept. Then merge into `taskstop-stopped`, open the PR and run the review round. Builder notes:
  - an aborted run now also reads stopped (a trigger the ticket didn't name), so an interrupted foreground agent reads stopped in the task list too;
  - TaskStop's `task_id` equalling the agent's id is unconfirmed (an engine-scout question);
  - the live-check skill's `SKILL.md:59` still says the row draws as finished, so a skill-writer line goes with the PR.
- Handoff update, 2026-12-19: #419's builder reported. It is done at `e95b9f9` on `worktree-agent-ab5a860b6c1405028`, having merged `origin/main` (the version kept at 1.2.0) and the `spec-409` tip `5630d3c`: 1643 Python OK, 455 mod pass, validate OK.
  - **Built:** short Bash and PowerShell results, the `Read N files` line and notices, redrawn in `hooks/results.tsx`. The README, manual, ADR 0006 and glossary edits (Q37, Q42) are in, and the manifest's slice end is done.
  - **Next:**
    1. A live check on that worktree: the recolours on dark and light, the `⎿` indent, the 3-line limit, and the notice's ` · ` and command colour.
    2. A merger takes it into `spec-409`. It already holds main, so step 2 of the next steps above is done.
    3. Push, then the review round.
  - **Review note:** `mods/better-tui/README.md:85` and `:92` repeat the generated-themes paragraph.
- 2026-12-19: resumed by the fresh lead `claude-setup-lead-f522`; no other claude-setup lead was running. The dead lead's wiki worktree (clean, pushed) and its four live-check scratch folders were removed. Running: `live-checker` on #419's worktree (e95b9f9); two engine-scouts, one on whether TaskStop's `task_id` is the agent's id (#424), one mapping the tool-result shapes #419 leaves to Claude Code. #419's commits (f5f9392, e95b9f9) redraw only short Bash and PowerShell results, the folded `Read N files` line and notices, "only the shapes the mod has evidence for"; single Read, Grep, Glob, longer output, stderr, errors and other tools stay Claude Code's. The ticket asked for "the other tool results (Bash, Read, Grep and the like)", so the scope goes to the owner with the scout's map.
- 2026-12-19: the owner paused ("pause for now"). The lead stopped the three agents before any result and stopped the one demo window the live checker had started (`stop-demo.ps1`, its token). To resume: rerun the #419 live check and both scouts as briefed above, then put Q1–Q5 to the owner again (Q1 #419's narrowed scope, recommended: extend it to every shape the scout shows redrawable before merging; Q2 the 1.1.8 pill hand check; Q3 the `DD`/`d` keystrokes; Q4 #426 to `ready-for-agent`, skill-writer; Q5 SIM offers: a merger pushes a PR branch only after the lead's record, new record; `capture.ps1`'s missing options under 0062; stray files in the main checkout recorded with details next time, under 0011).
- 2026-12-19, engine-scout on 2.1.353 (note `shared/notes/claude-code/2026-12-19-taskstop-task-id-is-agent-id-2.1.353.md`): TaskStop's `task_id` is the subagent's `agentId`, the id the mod API and the transcript file carry (probed twice). An aborted foreground agent ends through `turn.complete` with `isAborted` (d.ts, not probed), so #424's builder's handling of it stands. TaskStop by agent name was not probed.
- 2026-12-19, #419's live check on its worktree (e95b9f9, 2.1.353, built-in `auto`, pictures in the lead's scratchpad `results\`): the folded `Read 3 files` is redrawn with its count bold, 8.23:1 dark, 8.13:1 light (1.1.8 left it faint). `Searched for 1 pattern, read 1 file`, left to Claude Code, stays faint at 2.18:1 on light. Shell results and the notice were not shown: a `-Tools` demo denies Bash and PowerShell, and a demo cannot raise a notice. A finding against #417's welcome redraw: Claude Code's logo draws `<cwd> · /rc` (Remote Control on), the redraw drops `· /rc`, and Claude Code then draws `/rc` on a line of its own, green, 2.26:1 on light. A fresh mod-dev took it from `spec-409`'s tip (#417's builder could not be resumed). #424's live check started on its worktree.
- 2026-12-19, engine-scout (note `shared/notes/claude-code/2026-12-19-tool-result-draw-shapes-2.1.353.md`): of the shapes #419 leaves to Claude Code, only the `ToolGroup` lines have a drawn picture (`Read N files`, `Searched for N pattern(s), read N file(s)`, both two cells in, #a8a8a8 on dark, count bold) and the async Agent line. Bash, Glob, WebFetch/WebSearch, errors and TodoWrite have no picture of Claude Code's own drawing, so #419's short-Bash redraw rests on inference. The blocker is the same as the live check's: a `-Tools` demo denies Bash and the web tools. The #417 `/rc` finding: a mod cannot place `/rc` on the redrawn folder line, as `Welcome`'s props lack the Remote Control state (d.ts 15771–15799) and Claude Code draws it on a dim line of its own by design (d.ts 15755–15758); the builder stopped before building, its empty worktree removed. A scout is checking whether that line can be recoloured.
- 2026-12-19, engine-scout on 2.1.353 (note `shared/notes/claude-code/2026-12-19-welcome-rc-line.md`, probe observed): the `/rc` line under a redrawn logo is drawn by Claude Code itself and raised to no `ui.render`; no API, state or event gives a mod the Remote Control state. So a mod can neither recolour nor move it: the owner's choice is keeping the logo redraw with `/rc` on its own line, or Claude Code's whole logo.
