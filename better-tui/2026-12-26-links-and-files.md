# Links and files that stand out (from 2026-12-26)

History of the owner's request of 2026-12-26: "Can we highlight URLs in a more intuitive way? and not just URLs, but files that you can open." Dated as it happened. Nothing was built when this page was started.

## The owner's answers (2026-12-26)

- **Q126**: links and files don't stand out, and one can't tell which open.
- **Q127**: Claude's replies and the tool rows. **Q128**: "Only files that exist and that you can actually open should be marked like that." **Q129**: long links shortened on screen. **Q130**: a release of its own after [1.2.7](2026-12-25-release-1.2.7.md).
- His screenshot from Marshell: a link labelled `#55` drawn as `#55 (https://github.com/…/issues/55)`.

## Facts (2.1.358, 2026-12-26)

The scout's note: [links and paths, how they are drawn](../shared/notes/claude-code/2026-12-26-links-and-paths-drawing-2.1.358.md). In short:

- Claude Code did not detect hyperlink support in Marshell's environment, which is what his screenshot shows; with `FORCE_HYPERLINK=1` the label alone is drawn, blue, as a link. It detected it under `WT_SESSION`. A plugin's own links go through the same check.
- A bare or backticked file path in a reply was drawn as no link in any run. The docs say such a path is underlined; the difference is unexplained.
- better-tui 1.2.6's `Edited` and `Wrote` rows drop the file link Claude Code's own rows have where links are supported.
- As read in Marshell's code: its handler ignores `file:` links, and its own matcher opens an existing path on Ctrl+click when the visible text is the path alone.

## His colours on the dark grey (2026-12-26)

- **His report**: with Marshell's background changed to a dark grey, "it also made the text that the model redrew dimmer. I would like it to still pop like it did on the true black background."
- **Measured** with `palette` as of `Doofess/better-tui@4996655`, on `#0c0c0c` against `#242424`: the coloured roles lose about 7 to 15% of their contrast, white 21% (19.6 to 15.5). Colour correction caps a colour's contrast at its reference one and does not hold it there.
- Put to him with a picture as **Q131** (A, the same contrast as on black, recommended; B, 20% more; C, the exact colours from black) and **Q132** (a small release of its own right after 1.2.7, recommended).

## His yes, and Marshell's side (2026-12-26, afternoon)

- **Asked besides Q131 and Q132**: **Q133**, Marshell tells Claude Code that it supports links; **Q134**, one blue for links and files with a small icon (`↗` web, `▤` file), file paths kept whole; **Q135**, `BETTER_TUI_NERD_FONT=1` in his Claude settings; **Q136**, Marshell tells programs its font.
- **His answer**: "yes to all and you can also talk to the marshell session that is now open". The lead read it as yes to Q131 (A) to Q136, each as recommended, and told him so.
- **Filed**: Doofess/better-tui#59 (the colours, the release after 1.2.7), Doofess/marshell#703 (the font), Doofess/marshell#704 (links); he schedules the Marshell ones. The setting of Q135 went into `~/.claude/settings.json` that day.
- **Why his icons were the plain ones in Marshell**: better-tui as of `Doofess/better-tui@1d87826` reads only Windows Terminal's and VS Code's font settings. Besides that, his Marshell font was saved as `JetBrains Mono Nerd`, which is not installed (`JetBrainsMono Nerd Font` is).
- **Marshell's lead answered**, from its code at `Doofess/marshell@f5ee61db`, nothing run:
  - The font: a CSS font-family list fits, to be read whole, as Windows Terminal's font comes last in it and the browser falls back glyph by glyph. The name `TERMINAL_FONT` is the owner's to decide.
  - A Ctrl+click Claude Code and Marshell may both act on: not known, Doofess/marshell#369 undiagnosed. To be tried in the real app before `FORCE_HYPERLINK` is set.
  - A file's link text must stay its visible path: Marshell opens no `file:` link, and its path matcher opens only an existing file **in the tab's project**. By Q128 a file outside it is not to be marked there.
- **Not confirmed yet**: the whole links design. It goes back to him before anything is built.
