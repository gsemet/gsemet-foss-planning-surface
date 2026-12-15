# Answers

Settled by the Chief of Staff (routine gaps, 2026-12-15); the owner gave the factory mode:
- Proof of the cause first: reproduce the failure (loop the test on Windows) and name the cause before changing it.
- The fix makes the test deterministic (wait on a condition, not on a delay; normalise paths and line endings); the test stays in the Windows job and is not skipped or retried to hide it.
- Done when the test passes many times in a row on Windows (the spec states the number) and in CI.

Destination: running batch batch-15.
Grilled enough: yes (owner's factory mode, 2026-12-15).
Spec critic: no, a small test fix.

Decided by the Chief of Staff (2026-12-15), the open question of the first specification:
- The change also fixes the watcher `skills/review/scripts/watch.py` if the proof shows the same gap hits a real user (a save landing as the watcher starts goes unreported). It adds a failing test first, updates SwRS-MDOKFSTUDIO-REVIEW-232 and adds a `fix` line to the CHANGELOG. If the proof shows the watcher is right and only the test is wrong, the watcher stays untouched.
- The 200 consecutive passes (alone and under load) and two green `static-windows` runs are accepted.
