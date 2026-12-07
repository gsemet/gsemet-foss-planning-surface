# Answers (Chief of Staff, autonomous)

1. Keep both changes (proof from event order, and the in-test retry).
2. 3 attempts.
3. No: leave the ResizeObserver-hold experiment out; keep the CR small.
4. Logging missed attempts with `t.diagnostic` is enough; CI does not fail on extra attempts.
