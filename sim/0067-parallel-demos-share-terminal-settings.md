---
id: 0067
name: live-check demos that edit Windows Terminal's settings interfere with each other
opened: 2026-12-20
---

## Attempt 1 (2026-12-20, claude-setup)
- what: `capture.ps1`'s Terminal-settings edit (the temporary profile and scheme that `-Font`, `-FontSize` and `-Background` add) holds up under demos started at once: one record per temporary entry (#440's restructure), and a test that starts two such demos together. The live-check skill also says how to capture the theme hint (it shows only in a session's first 15 seconds: `-Wait 15`). Skill-writer, #440.
- why: on 2026-12-20 spec #409's end-to-end live check lost three `-Font` runs to "window not found" and discarded a whole batch of demos started in parallel as contaminated; its theme hint showed only with `-Wait 15` ([page](../claude-setup/2026-12-18-better-tui-bundled-font.md)). From the owner's retro of #419.
- predicted: the next live check that starts two or more `-Font`, `-FontSize` or `-Background` demos reports no "window not found" and no batch discarded.
- correction, 2026-12-20 (#440's builder, measured): the theme hint shows from about 2 s to 15 s of a session, so `-Wait 15` (in what and why above) lands after it; PR #465 lets `-Wait` start at 5 and holds the demo to 15 s before its stop.
- accepted: by the owner, 2026-12-20 (retro of #419, "I'll go with you").
- provenance: claude-setup, lead session `claude-setup-lead-c22a` (Opus 5.5), 2026-12-20.
- observed: due at the next live check with two or more such demos once #440 lands.
- status: current
