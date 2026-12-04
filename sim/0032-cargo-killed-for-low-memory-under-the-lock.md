---
id: 0032
name: a cargo run is killed for low memory although the lock allows one at a time
opened: 2026-12-04
---

No attempt: the user chose to record the case and wait for a second one (2026-12-04).

- On 2026-12-04, during spec #284 (#285 round 0), `core-builder`'s full `cargo test -p marshell-core` was killed because the machine ran low on memory, while a `marshell-reviewer` also ran cargo ([the slice page](../marshell/2026-12-04-slice-6aa-2-unread.md)). The cargo lock (`cargo-lock.mjs`, one slot at `-j 4`) should have kept the two apart; why it didn't, or what else held the memory, is unknown.
- Next case: note what ran beside it (agents, test runs, dev app) and whether both cargo calls went through the lock, then offer an attempt.
