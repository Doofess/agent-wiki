# The DevOps manifest's file format

On 2026-12-10 the owner decided that one format pick serves both claude-setup and marshell#436 ([claude-setup's manifest decision](../claude-setup/2026-12-09-devops-manifest-rule.md)). The rule the format must carry is `## DevOps manifest` in `Doofess/claude-setup@8dd9ede:global/CLAUDE.md` and `skills/chief-of-staff/devops-manifest.md` at that commit.

## Research, 2026-12-10

A research subagent of the claude-setup lead read the primary sources listed below on 2026-12-10. Its findings:

- **No recognised standard** exists for a per-repo file that lists features with a lifecycle. The standards on offer are a container (TOML 1.0, YAML) and a schema language (JSON Schema 2020-12). Field names can be borrowed from Backstage, Kubernetes KEPs, MADR and OpenTelemetry.
- **Recommended:** `devops-manifest.toml` at the repo root, one `[feature.<id>]` table per feature, ids in sorted order, one line per key, a blank line between entries, checked by `devops-manifest.schema.json` (JSON Schema 2020-12) beside it. Keys: `name`, `status`, `spec` (`#N`, absent when none), `area`, `does`, `needs` (list), `decided`, `replaced_by`. Statuses are the rule's own five words.
  - TOML refuses a table defined twice, so two branches adding the same id cannot merge into a silent duplicate. TOML has no null: "no pointer" is a missing key.
  - Edits to different entries should not conflict, because the blank line and the next header separate them; edits to the same entry conflict, which suits "one spec per entry". Inferred from git's hunk behaviour, not tested.
  - Git's `merge=union` driver is unsuitable: the gitattributes docs warn it leaves added lines in random order.
  - Python reads it with the built-in `tomllib` (3.11+); claude-setup's suite imports only the standard library, and `install.ps1` installs neither PyYAML nor `jsonschema`, so a test there would carry a small validator for the schema keywords used. Marshell's crates already include `toml` 1.1 and `toml_edit` 0.25.
  - Taplo validates a TOML file against the `#:schema` directive in its first line.
- **Status mapping** (the subagent's reading): Unleash's five stages (Define, Develop, Production, Cleanup, Archived) match the rule's five one to one. Backstage `spec.lifecycle` is a free string with experimental, production and deprecated as its examples.
- **Ranked runners-up:** the same shape in YAML (PyYAML is YAML 1.1 and not built in; `serde_yaml` is archived since 2024-03-25); Backstage `catalog-info.yaml` with a custom `kind: Feature` (the only cross-organisation descriptor with lifecycle and owner, but no Feature kind, four wrapper keys per entry, and a name that collides with a real Backstage's discovery); a Markdown table (no schema). Rejected: KEP `kep.yaml` (one file per proposal), OpenTelemetry gate metadata, Unleash and LaunchDarkly (server-side only), OpenFeature `flags.json` (work in progress, no lifecycle), ADR and changelogs (logs, not a register), OpenSLO and OAM (other domains).

The owner's pick, 2026-12-10: the recommendation, at the repo root; a removed feature always carries `replaced_by` (`"nothing"` allowed); claude-setup's test validates with the standard library only; marshell#436 takes the same format. Recorded on Doofess/claude-setup#250 (comment of 2026-12-10).

## Sources (read 2026-12-10)

- Backstage: https://backstage.io/docs/features/software-catalog/descriptor-format, https://raw.githubusercontent.com/backstage/backstage/master/packages/catalog-model/src/schema/kinds/Component.v1alpha1.schema.json, https://backstage.io/docs/features/software-catalog/extending-the-model
- Unleash: https://docs.getunleash.io/reference/feature-toggles
- OpenFeature: https://raw.githubusercontent.com/open-feature/cli/main/schema/v0/flag-manifest.json
- KEP: https://github.com/kubernetes/enhancements/blob/master/keps/NNNN-kep-template/kep.yaml
- OpenTelemetry: https://github.com/open-telemetry/opentelemetry-collector/blob/main/featuregate/README.md
- MCP: https://modelcontextprotocol.io/community/feature-lifecycle
- TOML: https://toml.io/en/v1.0.0, https://docs.python.org/3/library/tomllib.html, https://taplo.tamasfe.dev/configuration/directives.html
- JSON Schema: https://json-schema.org/specification
- YAML: https://pyyaml.org/wiki/PyYAMLDocumentation, https://github.com/dtolnay/serde-yaml
- Git: https://git-scm.com/docs/gitattributes

2026-12-23: better-tui dropped `needs` too and cut each `does` to one sentence, checked by its manifest test (Doofess/better-tui#13), as claude-setup had at `Doofess/claude-setup@a80fa6e`. The file went from 96 KB to 28 KB with its 70 entries kept; the longer text is at `Doofess/better-tui@7cea9ed:devops-manifest.toml`.
