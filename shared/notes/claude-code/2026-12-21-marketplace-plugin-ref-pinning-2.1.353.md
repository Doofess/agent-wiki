# Pinning a marketplace plugin to a git tag (Claude Code 2.1.353, 2026-12-21)

Question: can the better-tui marketplace entry pin the plugin to a release tag, so `main` holds unreleased changes and users get only tagged releases?

Answer: yes. A `git-subdir` entry (or `github`/`url`) with `ref` can point at the marketplace's own repo. The catalog is read from the repo's default branch; the plugin is fetched at the tag. Only the `path` folder is copied. Users move when the entry's `ref` changes AND the computed version changes.

## 1. Source forms that take a ref (read: docs; observed: validate --strict and install)
Docs (code.claude.com/docs/en/plugins/marketplace-reference.md, "Plugin sources" table):

| Type | Fields |
|---|---|
| relative path | the string; must start `./` (or a bare name under `metadata.pluginRoot`); NO ref, no sha |
| `github` | `repo` (`owner/repo`), `ref`, `sha` |
| `url` | `url` (https, http, file://, git@; no owner/repo shorthand), `ref`, `sha` |
| `git-subdir` | `url` (full URL or `owner/repo`), `path`, `ref`, `sha` |

`ref` = branch or tag (default: the repo's default branch). `sha` = full 40-char lowercase commit; with both set, the sha is checked out.
Observed: `claude plugin validate --strict` accepts `github`+`ref`, `github`+`ref`+`sha`, `url`+`ref`+`sha`, `git-subdir`+`ref` (passed). Rejected: `ref: 1` (`plugins.0.source: Invalid input`), `sha: "v1.0.0"` (`Too small: expected string to have exactly 40 characters` and `Must be a full 40-character lowercase git commit SHA`). A relative source such as `./plugins/x#v1.0.0` validates, but it is only a path, not a ref.

## 2. Own-repo entry at a tag, install and update (observed)
Setup: scratch `CLAUDE_CONFIG_DIR`, a scratch git repo as the "remote" (tags v1.0.0 ... v1.3.0), the marketplace repo cloned by the engine from `file:///C:/...` (declared in the scratch settings as `extraKnownMarketplaces` source `git`; it cloned with `CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1 claude --setting-sources user -p /usage`). `claude plugin marketplace add file:///...` is REFUSED (`Invalid marketplace source format. Try: owner/repo, https://..., or ./path`), so the add command could not be probed with a local remote; the github/`owner/repo` add itself is not probed.
Entry used: `{"name":"tag","source":{"source":"git-subdir","url":"file:///.../repo","path":"plugins/tag","ref":"v1.0.0"}}`, with `main` carrying later commits.

| Step | Change | `marketplace update` then `plugin update` result |
|---|---|---|
| A | main commit bumps plugin.json to 1.1.0 and edits the skill; entry ref still v1.0.0 | pinned `tag`: "already at the latest version (1.0.0)", cache still v1 content. A relative-source plugin in the same marketplace moved 1.0.0 -> 1.1.0 (it follows the catalog's branch) |
| B | tag v1.1.0 made; main commit sets entry ref `v1.1.0` | `tag` 1.0.0 -> 1.1.0, new content |
| C | tag v1.2.0 with changed content, plugin.json version still 1.1.0; entry ref -> v1.2.0 | "already at the latest version (1.1.0)": the ref change alone does NOT update; cache keeps the 1.1.0 content |
| D | tag v1.3.0 whose plugin.json has no `version`; entry ref -> v1.3.0 | updated to `2cf0aa26a8a6-d8db7740` (12-char commit sha + hash of the subdir path) |
| E | entry gains `"version":"2.0.0"`, ref unchanged, plugin.json has no version | updated to 2.0.0 (entry version used when the manifest has none) |

So: an update happens when the computed version differs (manifest `version`, then entry `version`, then source commit sha); `ref` decides only which commit is looked at. Ref change with an unchanged manifest version (step C) stays put. Keep plugin.json `version` raised at each tag, or omit versions everywhere so the tag's commit sha is the version.
`claude plugin update` alone did NOT see the new entry: it printed "already at the latest" until `claude plugin marketplace update probe-mkt` refreshed the catalog (observed in step B, run both ways). Docs: auto-update refreshes marketplaces with auto-update on (off by default for a third-party marketplace; a user turns it on in `/plugin` Marketplaces), after a random delay of up to ten minutes after the first message. Auto-update was not probed (interactive-only); the docs say it recomputes the version the same way as `claude plugin update`.
Docs (host-marketplace.md, "Release a new version"): "Don't set `version` in both plugin.json and the marketplace entry"; plugin.json wins silently; validate warns for relative-path entries only.

## 3. validate --strict on the marketplace (observed)
The marketplace repo above (relative entry, git-subdir+ref entry, url+ref entry whose repo root is also a plugin) passed: `✔ Validation passed`, exit 0, once the marketplace had a `description` and each relative plugin an `author` (--strict turns those warnings into failures; unrelated to ref). The "plugin directory checks" (README, LICENSE, icon) print problems but do not change the result without `--profile directory`. validate reads only the relative-path plugins' manifests; it does not fetch git-subdir/url entries.

## 4. Relative `./plugins/x` in a subfolder (observed)
Install copies only that folder: cache `probe-mkt/rel/1.0.0/` held `.claude-plugin/` and `skills/` and not `tests/`, `docs/`, `.github/`. Same for the `git-subdir` entry (only `plugins/tag`). Contrast: a `url`+`ref` entry whose repo root is the plugin (`rootplug`) copied the whole repo: `.github/`, `docs/`, `tests/`, `plugins/`, `skills/`. Docs agree: "Files outside the plugin directory aren't copied". A relative entry follows the marketplace's branch, so it cannot be pinned; use `git-subdir` with `ref` at the same repo for a tag pin. Version for a relative plugin in a git marketplace with no version set: the commit sha of the installed directory.

## 5. gate.py release with a github/ref source (read, plus a run of the function; no file changed)
`C:\dev\claude-setup\plugins\lead\skills\pre-merge-review\gate.py`, `listed(rev)` (lines 853-868): an entry joins the map only when `source` is a string starting `./`, or a string with `metadata.pluginRoot` set. Any object source (github, url, git-subdir, with or without ref) falls through both branches and is skipped. `release_findings` iterates `listed(...)`, so such a plugin is never checked: no bump required, no finding. Observed by loading gate.py and calling `listed` with a stubbed `json_at` on a marketplace with github+ref, git-subdir+ref, `./plugins/c` and bare `dd` under `pluginRoot: ./plugins`: result held only `c` and `d`. Side effect worth knowing: a marketplace repo that lists better-tui only by `git-subdir`+ref gets no release check from this rule, even though main's changes to `plugins/...` would not ship until the ref moves.

## Not probed
- `claude plugin marketplace add` with a local git remote (refused); a real GitHub `github` source, an HTTPS/SSH clone, and `sha`-pinned installs (validated only).
- Auto-update timing (interactive only).
- A tag moved after install, and branch refs.
- Probe leftovers: scratch config and repos under the scratchpad `tagpin` folder (removed); the real `~/.claude` was not used.
