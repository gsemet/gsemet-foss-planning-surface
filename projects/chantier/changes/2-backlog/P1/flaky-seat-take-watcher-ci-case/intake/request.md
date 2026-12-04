# A flaky CI case: another session's `seat take` ends A's watcher

Reported by CR-576's Driver (batch-33), relayed by the Foreman on 2026-12-04.

The case "another session's `seat take` ends A's watcher with the seat line" failed once in CI
(run 47238733412) and passed on rerun.

Wanted: find why it can fail, and make it stable. The cause is not known yet.

Seen again on 2026-12-04: the same case ("seat take ends A's watcher with the seat line") failed in a
local Windows `scenario` run at head 716d79d (394 of 395 passed), during batch-33's restack.

Cause found on 2026-12-04 by CR-579's debugger: a net request refused by the stopped board prints
before the seat line (`hub/watch.py`, `lines(SEAT)`). A timing flake, not caused by batch-33's stack.
Proof: CR-579's `evidence/debugger-surface-board-flakes.md` and `work/debugger/`.

## Evidence from the batch-33 retro (2026-12-04)

Also kept by the retro: 2 red local gates (CR-561) on an extra `forge check not made ... connection refused` line, in code the CR did not change. The check, or the watcher, should handle a stopped board.
