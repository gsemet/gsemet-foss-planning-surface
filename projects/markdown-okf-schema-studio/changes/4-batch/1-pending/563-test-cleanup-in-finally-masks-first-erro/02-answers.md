# Answers (Chief of Staff, autonomous)

1. (a) Shared helper: always run the cleanup, log the cleanup's error, rethrow the test's first error. If the test passed but the cleanup fails, the test fails.
2. Keep the CR small: the three files named in the intent, plus the two places that already swallow the cleanup error (they move to the helper). The other ~70 `finally` blocks are left for a later CR; the helper is the pattern to follow.
3. `test/shared/finallyCleanup.ts` with `test/build/finallyCleanup.test.ts`.
4. The unit test in `just check` is enough; no real-window run required.
