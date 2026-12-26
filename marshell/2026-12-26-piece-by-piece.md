# Marshell, 2026-12-26: the owner takes it piece by piece

Follows [the current-directory slice's page](2026-12-25-current-directory-implement-spec-11.md), whose last section has the morning of this day. Work branch: `simplify-app`, local only as of this writing, from `Doofess/marshell@b3e00e84`.

## The change of direction

- **The owner stopped the spec run of #685 on 2026-12-26** and said: "i want to change stuff piece by piece", "i want to remove alot of features and really change some", "i want to have complete control on what we are working on". They pick each piece and say go; they look at it in the dev app, then pick the next.
- **They are Marshell's only user** (their words, the same day): no migrations or carry-overs for other people.

## Rulings of the day

- **#238, modes and approval cards:** every permission mode leaves the app, the launcher's included; a harness starts with its own settings, in an administrator tab too. A small hook that only reports "waiting for you" may stay. #691, #692 and #694 closed as pointless. Not started.
- **#392, session history:** saved recordings and bookmarks go; existing recordings are deleted. Wanted later: resume and fork from any point, for Claude Code alone; Codex CLI and Antigravity show conversations and resume at the end.
- **#395:** programs that aren't harnesses lose their own icons and colours.
- **#594, terminal font:** no "Match my terminal" and no text field; a searchable list of the installed fonts. After trying it they asked for an Apply button (#708).
- **#710:** the "Contrast protection" option goes entirely. The lead kept the lift for dim text under High contrast and told them.
- **#675:** a harness version newer than the recorded ones keeps full status while its events can be read.

## Built, on `simplify-app`

- **Shown to the owner in the dev app:** #395; #392's recordings and bookmarks (#697 to #702); the font list (#706, #707), "it works now"; its Apply button (#708).
- **Finished on `simplify-app-next` at `Doofess/marshell@52450175`, waiting for their dev app to be closed:** #710, #686, #687, #688, #690, #689. Each of the four status parts that change shared state was read by `marshell-reviewer`; three went back once with real findings.
- **Last full `marshell-core` run**, on #689's head `0c669b18`: 4390 passed, 1 failed (the flake #191, which passes alone).
- **Open:** the live check of #696 on the real Codex CLI (0.180.0 on the PC) and Antigravity (1.6.4).

## Found on the way

- **A nested harness took over a tab's Resume** (`claude -p` or `codex exec` run inside a conversation): "Copy resume command", Resume and Restart named the inner one. Older than this work, fixed with #689.
- **Claude Code 2.1.358 has an `Interrupt` hook** by its own text (read in the program, not tried): a lead for #695, a row that stays on "Thinking" after Esc.
- **DirectWrite gives a Nerd Font two names** (`JetBrainsMono NF`, `JetBrainsMono Nerd Font`); 29 of the PC's 266 families are fixed-width.

## Friction

- **A merge restarted the owner's open dev app** and interrupted its tabs (#701, 17:00). From then on the lead checks port 1420 and asks first, and collects finished pieces on a side branch meanwhile.
- **Advice passed on unchecked:** another session's "choose Match my terminal" was relayed as a fix for the owner's font and didn't help.
- **Memory:** Claude Code stopped a full core run for low memory. rust-analyzer held 3.4 GB and tsserver 1.6 GB beside the builds.
