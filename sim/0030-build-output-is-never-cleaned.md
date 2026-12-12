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
- observed: 2026-12-07, held (found by the 2026-12-08 sweep). PR Doofess/marshell#367 (spec #353) merged as 9cb10a36. The lead ran `cargo clean --profile dev --manifest-path C:/dev/Airport/Cargo.toml`, which printed "Removed 2186 files, 3.0GiB total" (transcript `C--dev-Airport--claude-worktrees-harnesses-353/303955e4-….jsonl`). On 2026-12-08, `C:\dev\Airport\target` holds 7.0 GB. Since efa0fab1, `marshell-ship` offers the clean for the owner's OK instead of running it unasked.
- status: current

## Attempt 2 (2026-12-11, marshell)
- what: the `merger` agent file (`.claude/agents/merger.md`) gains a step. After a ticket's branch merges and the integration branch is pushed, it runs `cargo clean --manifest-path <that builder's worktree>/Cargo.toml` and quotes cargo's "Removed ... total" line. The worktree itself stays until the PR merges, as `CLAUDE.md` (Flow) says. Built by `setup-writer` on a `fix-` branch from `main`. Matched to this record: the root cause is the same, build output that nothing cleans, but in a place attempt 1 doesn't reach.
- why: on 2026-12-11, during #400 session 8, drive C filled to 0 bytes and stopped two builders mid-run. Each agent worktree kept its own `target` (a shared target breaks tests), at 30–85 GB each, across 33 worktrees. The lead's `cargo clean` in 31 idle worktrees and the main checkout freed about 950 GB. Attempt 1 cleans only the main checkout, and only after a spec merges, while a long spec makes dozens of worktrees first.
- predicted: during the next spec, `C:` never falls below 200 GB free, and each merger report quotes a "Removed ... total" line for the merged branch's worktree.
- accepted: yes, by the user, 2026-12-11 ("recommended on all").
- provenance: marshell, lead, claude-opus-5-5, Doofess/marshell@02cc0990.
- observed: 2026-12-12, missed, never took effect. PR Doofess/marshell#493 merged it to `main` as `a964308f` on 2026-12-11, but spec #400's integration branch `current-directory-400` (tip `dfee854b`) never merged `main`. The lead session runs in that worktree, so every merger loaded the old `merger.md`, which has no clean step. On 2026-12-12 (#400 session 9) drive C fell to 32 GB free, and two builders' test runs were stopped for low memory. The lead deleted the `target` folders of 29 idle worktrees by literal path, which left 850 GB free. The prediction was neither confirmed nor refuted, because the step never ran. The lead then had `main` merged into `current-directory-400`.
- observed (after main reached the branch): 2026-12-12, held for the merges. Once `f2c82a88` brought #493's step to `current-directory-400`, the first three ticket merges each quoted the clean: #503 (`fb1713b2`) "Removed 30393 files, 40.1GiB total", #516 (`55ec2a71`) "Removed 21687 files, 31.9GiB total", #510 (`dd393838`) "Removed 21992 files, 32.2GiB total". Whether C: stays above 200 GB for the rest of the spec is still to see.
- status: current
