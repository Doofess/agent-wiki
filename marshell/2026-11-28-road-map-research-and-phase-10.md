# 2026-11-28 marshell road map, herdr research and phase 10

The user's 2026-11-28 road-map answers, the herdr studies and picks that fed slice 6aa, and the phase 10 (accounts) redesign. Source: auto-memory notes `dogfood-switch`, `herdr-research`, `herdr-picks`, `phase-10-redesign`, moved here on 2026-11-30 by spec #250 (ticket #255). **The herdr name stays out of Marshell's repo and GitHub** (the user's rule of 2026-11-28): nothing from this page is copied into a repo file, commit, branch, PR, issue or comment; decisions drawn from the studies are written there to stand on their own.

## The road map to the switch (the user, 2026-11-28)

The user said: "i want finish implementing all the existing slices and then i want to move to use Marshell myself and continue development from there". Their answers that day:

1. Before the switch: 6aa-1 to 6aa-4 (with 6aa-2b), then phase 8's 8b to 8h. The rest of phase 9 (signing, MSI, updater, arm64, macOS, Linux) and phase 10 would be built from inside Marshell.
2. #221 (the dev build and the installed app share `dev.marshell.app`, so `pnpm tauri dev` from a Marshell tab hands off and quits) is the last slice before the switch. Its check: run a dev build from an installed Marshell's tab with a scratch home, and both windows stay up.
3. The terminal copy, paste and links pick (below) is the first slice after the switch.

**Superseded on 2026-11-30:** the switch moved earlier, to after 6aa-2 to 6aa-4 and #221, with phase 8 built from inside Marshell (rollout page, "Grilling round 1" and "Grilling round 3 and the road map"). The road map is on GitHub: pinned #236 with #237 "6aa-2" onward, #241 "Switch to Marshell", #242 "Terminal copy, paste and links". The 2026-11-28 rules that stand: leftover issues are not on the road map and are raised only when they block a slice or the user asks; at the switch the lead asks how new builds arrive (an alpha tag per slice, or a local `pnpm tauri build`; there is no updater until phase 9).

## The herdr studies (2026-11-10 and 2026-11-28)

- **2026-11-10:** the user studied `herdrdev/herdr-app` and said they liked its horizontal and vertical shell splits. Splits come back only if the user asks (6q-1 removed them by the user's decision, 2026-11-07). The first study was docs PR #114, removed from the repo by PR #226.
- **2026-11-28:** a restudy corrected the first (Marshell lacks done-unseen, has a CLI, and herdr 2 has no per-CLI resume) and ranked 11 ideas. Sixteen Sonnet agents read all of herdr's own code (not the vendored GPUI, taffy and QuickJS) into part files; a merged map goes to `C:\dev\marshell-notes\research\`. Files: `C:\dev\marshell-notes\research\2026-11-10-herdr-app.md`, `2026-11-28-herdr-app-restudy.md`; part files `C:\tmp\herdr-map-1128\01..16-*.md`; clones (herdr-app 4c14b47, herdr-core c0a21b9) and an issue export in `C:\tmp\herdr-study-1128` (remove only after asking the user). The restudy led to slice 6aa and the phase 10 redesign. Check every "Marshell has/lacks" line against the code before relying on it.

## Pick 1 (2026-11-28): terminal copy, paste and links

What herdr does (source read, not run): copy on select, on by default; Ctrl+Shift+C and Ctrl+Insert copy; plain Ctrl+C goes to the program; Ctrl+V pastes text in a local Windows terminal (an image-only clipboard is pasted as an image); Ctrl+Shift+V and Shift+Insert paste; right-click opens its pane menu; middle-click pastes on Windows; links open on Ctrl+click and underline only on Ctrl+hover, in the text's colour. The blue the user saw likely comes from the CLIs, since herdr-core sets `TERM_PROGRAM=ghostty` (unverified).

Marshell on 2026-11-28: `src/features/terminal/urlLinks.ts` and `pathLinks.ts` underline on hover and open on Ctrl+click; Ctrl+V reaches the CLI as ^V by decision (`docs/PLAN.md:871`, so Codex attaches clipboard images); Ctrl+Shift+V pastes; right-click shows WebView2's own menu; no copy on select; the core sets `COLORTERM` but no `TERM_PROGRAM`, and strips `WT_SESSION`.

**Open calls for pick 1:** Ctrl+V against PLAN.md:871; whether Ctrl+C with a selection copies; the right-click menu's items; Marshell colouring links itself or a `TERM_PROGRAM` value; the copy-on-select default and its setting. When it is planned (#242), check each Marshell line against the code and what Claude Code, Codex, Copilot, agy and Qwen do with Ctrl+V on Windows, then ask the open calls. A later pick that fits the same slice joins it.

## Phase 10 redesign (the user, 2026-11-28)

PLAN §9 phase 10, docs PR #226. The account has three jobs: remember the GitHub login; sync settings (appearance, notifications and status, the editor, diff and browser options); reach terminals on the person's other PCs, by watching and typing, across long distances. The user's reason: an account should be the easy path to other machines, unlike herdr's SSH addresses: "the whole idea is that users would be able to connect through long distances".

- Sign-in is Better Auth on Cloudflare at `marshell.bookandry.com`, a subdomain of the user's own domain; methods passkey, Google, GitHub, and email with a password. A new PC is approved from an existing PC. GitHub takes one browser hop per PC; the token stays in the PC's keychain and reaches `gh` through `GH_TOKEN`. Terminals connect PC to PC over iroh with a relay as fallback and no SSH; a per-PC switch, off by default. Built after phase 8. No phone app; handoffs parked. The 2026-10-22 decisions (first design, PR #48) are superseded.
- The research is `docs/research/2026-11-28-accounts-redesign.md`; the user's question about an always-on home Ubuntu desktop is answered in its section 5 (it can host their own iroh relay).
- **Rulings the user had not judged:** an OAuth App, not a GitHub App; per-field newest-wins sync; no recovery phrase; "Not mine" stays; remote names follow 6aa ("desktop · billing · claude"); the spike settles the relay.
- When phase 10 starts, plan its slices fresh (decision 11), starting with a spike: iroh on Windows across NATs and through a self-hosted relay, plus a Better Auth passkey with loopback sign-in and D1.
