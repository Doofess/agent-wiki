# Does trusting a folder cover its subfolders? (claude-setup#224)

Engine 2.1.337 (`claude --version`), binary `C:\Users\Home Office\.local\bin\claude.exe`, 2026-12-05. All **read** (binary text and docs); no probe run, no trust state touched.

## Answer
Yes, outside a git repo: the start-up check walks up the ancestors, so a session in `<trusted>\sub` shows no prompt. Inside a git repo the trust is keyed on the repo root and the walk stops there.

## 1. Where it is stored and how it is looked up (read)
- Store: `~/.claude.json` -> `projects["<key>"].hasTrustDialogAccepted === true` (binary: `H6(e){...return ji().projects?.[e]?.hasTrustDialogAccepted===!0}`).
- Start-up check `TK()` (bound to the session's trust `xi()`):
  `function TK(){if(r.CLAUDE_CODE_SANDBOXED)return!0;if(TTe())return!0;let e=ji();if(e.projects?.[qA()]?.hasTrustDialogAccepted)return!0;return VA(e,we())!==null}`
- The ancestor walk:
  `function YA(e,o,s){let _=_J(o);while(!0){if(!(s===null||_===s||_.startsWith(s.endsWith("/")?s:s+"/")))return null;if(e.projects?.[_]?.hasTrustDialogAccepted)return _;if(_===s)return null;let h=_J(dt(_,".."));if(h===_)return null;_=h}}`
  `VA` calls it with `s` = the git repo root (`wVn` -> `Lr(o)`), or `null` when cwd is in no git repo. `s===null`: walk every ancestor up to the filesystem root. `s` set: walk from cwd up to that root and no further (the root itself is checked, nothing above).
- Key written on accept: `soe()` = git root (`uq(o)` / `Lr`) else the cwd; `ipr().save` writes `projects[key]`. Worktrees use the main checkout's root or a `worktrees:<root>` key.
- Docs (code.claude.com/docs/en/permissions.md, fetched today): "In a repository, Claude Code keys the trust on the git repository root, so the trust covers the whole repository apart from any git repository nested inside it, such as a submodule." / "Outside a repository, Claude Code keys the trust on the directory you started it from, and the trust covers any subdirectory of that directory apart from a git repository nested inside it, such as a clone."
- Binary string agrees: "run claude in it and accept the trust dialog, which trusts everything under it".
- Git repo root: changes the key (root, not cwd) and bounds the walk. A trusted folder that is not in a repo does not cover a nested clone: that clone's root bounds the walk, so it prompts.
- Home folder: trust is session-only, never written (`X$e`: if realpath(cwd) == homedir then `mK(!0),m7t(!0)` and no save). Docs, security.md: "When you start Claude Code directly in your home directory, trust acceptance is held for the current session only ... There is no setting to persist it." So a scratch folder must not be the home folder; a saved ancestor entry for a normal folder above it (e.g. `C:\dev`) does cover it.

## 2. Modes and `--agent` (read)
- The gate step: `function j(){if(Wbe())return"skip";return xi()&&!lQt()?"trusted":"ask"}`; `Wbe()` is true only for a flag, `IS_DEMO` or an internal env var. No permission-mode or `--agent` test appears there or in the dialog step (`if(O=xi(),O&&!lQt())return null; ... TrustDialog`). So bypass and dontAsk interactive sessions show the dialog like any other when the folder is untrusted. I did not find `lQt` in this gate resolved (the name collides with an unrelated function); unverified what it adds.
- `-p` / non-TTY stdout skips it: help text "The workspace trust dialog is skipped when Claude is run in non-interactive mode (via -p, or when stdout is not a TTY...)". Docs: "A `-p` session shows neither prompt." But `-p` in an untrusted folder still drops project-scoped settings ("Dropped N project-scoped ... workspace not yet trusted").
- `--agent <name>`: no dialog logic of its own. Untrusted folder: the agent definition from a project folder is refused ("Agent '...' was not started: its folder ... is not trusted"; `jss`: "Ignoring the agent setting from projectSettings: its folder is not trusted"). Same trust walk applies (`M(e)`/`KDt`).

## 3. Other things that still prompt, or silently reduce a subfolder's trust (read)
- Nested git repo inside the trusted folder (walk bounded at its root).
- `CLAUDE_CODE_IGNORE_PERSISTED_TRUST` or `--ignore-persisted-trust`: no saved record counts (`Pve`).
- Session cwd in the home folder (above).
- Exact-key checks are separate: `H6`/`GDt`/`Ly` look up only the cwd's own key (git root or cwd), no walk. Docs (permissions.md): `permissions.allow` and `additionalDirectories` in a project's `.claude/settings.json` apply after you accept the dialog "for that folder", and "Trusting a parent folder doesn't count for these rules." So `<trusted>\sub\.claude\settings.json` allow rules may be held back although no prompt shows. I did not confirm which binary gate carries this; **unverified**, a probe (a `sub\.claude\settings.json` allow rule, debug log) would settle it. Docs also say parent trust counts for repo-resident helper/git checks ("a parent directory whose trust extends to it").
- Case/path normalisation of the key on Windows (`_J(sn(dt(...)))`) not examined: write the scratch path the way the session reports it.

## Confidence
1 walk up, no prompt in sub (outside a repo): high. Git root bound / nested repo: high. Home session-only: high. 2 modes and --agent not skipping: medium-high (no condition found; no probe). 3 allow-rules caveat: medium (docs only).

Not done: no live probe (would need a trusted scratch folder entry in `~/.claude.json`, which this task forbids editing).
