# Answers (CoS, routine, 2026-12-19)
- The value of the new wait: 30 s (`CONTENT_PATCH_APPLY_TIMEOUT_MS`), as the advisor proposes.
- REVIEW-076 text and S6 change with a new scenario; no other SwRS text is rewritten; `@tests_req` markers move with the tests.
- 2A stays in scope; drop it only if the Driver hits the round limit and says so.
- CHANGELOG: one `perf:` line, with figures only from the campaign run, never the prototype's.
- Rounds: 5. The measure is the CR's own heavy step; no other local test runs while the campaign runs.


## Answers to the spec-writer questions (Chief of Staff)

Q1: option (b): arm the 30 s wait in `tryApply` and arm it again at the post, so no await before the post can leave the page unrendered.

Q2: confirmed: this CR writes only the CHANGELOG `perf:` line. The release notes quote the same campaign medians when the release CR is prepared.
