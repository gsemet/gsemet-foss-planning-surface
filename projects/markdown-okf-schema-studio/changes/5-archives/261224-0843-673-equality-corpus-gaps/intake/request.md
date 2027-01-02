# Equality tests: a document tests nothing, and doc changes skip them

Found while specifying `normal-cr-in-40-minutes-to-green-ci`; the owner chose a separate change request (cycle-40-Q8, 2026-12-23). Both gaps exist at `ea6babe6`.

1. A document that tests nothing. `docs/user/review-comments.md`, a shipped document of the edit equality corpus (`test/page/editEqualityCorpus.ts`), has no paragraph the test can edit any more. Its nine page cases compare a page with itself or remove nothing, and its Studio test runs no case (88 ms). A document with no editable paragraph should fail the test instead of passing.
2. A change that does not run its test. A pull request that changes only a shipped document of that corpus (`docs/user/review-comments.md`, `docs/how-we-test.md`) does not run the equality tests: `scripts/visual-scope-paths.txt` is proved for the screenshots and the breakout tests only, and `test/build/visualScope.test.ts:245-250` expects `docs/how-we-test.md` outside it.

These facts come from the specification's writer and critic, by reading the code; no test was run for this item.
