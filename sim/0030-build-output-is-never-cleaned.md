---
id: 0030
name: build output is never cleaned, so the main checkout's target folder grows without bound
opened: 2026-12-04
---

## Attempt 1 (2026-12-04, marshell)
- what: `marshell-ship` step 7, "After the merge", gains a step: once the worktrees are removed, run `cargo clean --profile dev` in the main checkout. It deletes `target/debug` and keeps `target/release`. Built by `setup-writer` on a `fix-` branch.
- why: on 2026-12-04, after slice 6aa-2 merged, the owner asked why `C:\dev` took 108 GB. The lead measured it: `C:\dev\Airport\target` held 103 GB, `debug/deps` 57 GB and `debug/incremental` 37 GB. Cargo never deletes old artifacts, and each code change leaves a new set of hashed test binaries. Worktrees weren't the cause (64 MB left after the clean-up). `cargo clean --profile dev` removed 69,810 files (100.5 GiB) and left the folder at 7.0 GB. No step anywhere in the setup ever cleaned it.
- predicted: after the next spec merges, the main checkout's `target` stays in the low tens of GB, and the lead's after-merge report quotes the `cargo clean` "Removed ... total" line.
- accepted: yes, by the user, 2026-12-04 (the lead offered "a periodic clean-up step, for example after each spec merges"; the user answered "yes").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@da52e96a.
- observed: due at the next marshell spec's merge.
- status: current
