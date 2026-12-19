# Answers (CoS, routine, 2026-12-19)
- The value of the new wait: 30 s (`CONTENT_PATCH_APPLY_TIMEOUT_MS`), as the advisor proposes.
- REVIEW-076 text and S6 change with a new scenario; no other SwRS text is rewritten; `@tests_req` markers move with the tests.
- 2A stays in scope; drop it only if the Driver hits the round limit and says so.
- CHANGELOG: one `perf:` line, with figures only from the campaign run, never the prototype's.
- Rounds: 5. The measure is the CR's own heavy step; no other local test runs while the campaign runs.
