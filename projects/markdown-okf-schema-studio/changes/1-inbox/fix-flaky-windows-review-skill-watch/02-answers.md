# Answers

Settled by the Chief of Staff (routine gaps, 2026-12-15); the owner gave the factory mode:
- Proof of the cause first: reproduce the failure (loop the test on Windows) and name the cause before changing it.
- The fix makes the test deterministic (wait on a condition, not on a delay; normalise paths and line endings); the test stays in the Windows job and is not skipped or retried to hide it.
- Done when the test passes many times in a row on Windows (the spec states the number) and in CI.

Destination: running batch batch-15.
Grilled enough: yes (owner's factory mode, 2026-12-15).
Spec critic: no, a small test fix.
