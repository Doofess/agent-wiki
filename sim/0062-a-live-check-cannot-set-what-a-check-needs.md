---
id: 0062
name: a live check cannot give the demo a condition the check needs, so the checker patches the script
opened: 2026-12-16
---

Related: [0061](0061-a-probe-reaches-for-the-users-credentials.md).

## Attempt 1 (2026-12-16, claude-setup)
- what: `capture.ps1 -NoColor` sets `NO_COLOR=1` for the demo (process environment and the demo settings' `env`), refuses `-Theme`, keeps `-Background`; the live-check skill skips the contrast script on such a capture; live-checker.md lists the switch. Skill-writer ticket #364.
- why: on 2026-12-16 #353's end-to-end check needed a `NO_COLOR` demo; capture.ps1 strips `NO_COLOR` from the demo's environment with no option, so the live-checker ran a patched copy from its scratchpad (its friction line).
- predicted: the next live check that needs `NO_COLOR` runs capture.ps1 from the repo with `-NoColor`, and no patched copy appears in its report.
- accepted: by the owner, 2026-12-16 ("fix those 2").
- provenance: claude-setup, lead session (Opus 5.5), 2026-12-16.
- observed: due at the next live check that needs NO_COLOR.
- status: current
