# Fix two flaky integration tests

# Fix two timing-dependent integration tests

After 1.19.0. On main at f14a3f469 (CI run 52957190884) both failed once and passed on a re-run of the failed jobs.

1. `integration (1)`, `comment-anchors`: "Timed out waiting for the undo to restore the buffer."
2. `integration (2)`, `real-input`: "Timed out waiting for the preview to show second.md."
