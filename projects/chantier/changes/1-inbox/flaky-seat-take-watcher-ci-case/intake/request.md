# A flaky CI case: another session's `seat take` ends A's watcher

Reported by CR-576's Driver (batch-33), relayed by the Foreman on 2026-12-04.

The case "another session's `seat take` ends A's watcher with the seat line" failed once in CI
(run 47238733412) and passed on rerun.

Wanted: find why it can fail, and make it stable. The cause is not known yet.

Seen again on 2026-12-04: the same case ("seat take ends A's watcher with the seat line") failed in a
local Windows `scenario` run at head 716d79d (394 of 395 passed), during batch-33's restack.
