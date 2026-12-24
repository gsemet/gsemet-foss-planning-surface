# CR-673, before and after

Before: `771f1f60` (parent of the first commit of this change). After: `462e7ae` (pushed head).
Nothing visual: command outputs only, no screenshot.

Reproduce, from the CR worktree, with `V` = `<work folder>/verifier`: `node V/probe_setup.mjs` (extracts and
compiles the base, the head and a mutant, the head with the base's editable-paragraph pattern, under `out/verifier/`),
then the commands below. `out/verifier/` was removed after the pass.

## Pair 1: the corpus on the shipped files (`node V/probe_corpus.cjs`)

| Document | Before `771f1f60` | After `462e7ae` |
| --- | --- | --- |
| `docs/how-we-test.md` | 9 edits, 9 change the text; head's check passes | 9 edits, 9 change the text; passes |
| `docs/user/review-comments.md` | 9 edits, 0 change the text; head's check fails: `the edit "replace a word (first)" leaves the text unchanged` | 9 edits, 9 change the text; passes |

## Pair 2: the test file without a browser (`node --test out/test/page/editEqualitySharding.test.js`)

| Previous pattern (mutant) | Head |
| --- | --- |
| 7 tests, 6 pass, 1 fails: `docs/user/review-comments.md: the edit equality tests find no paragraph to edit` | 7 tests, 7 pass |

## Pair 3: the document in CI (`python -I V/junit_compare.py <before> <after>`)

| | CI run 51473419657 (`cc2e3a2`, base without this change) | CI run 51508501862 (`462e7ae`) |
| --- | --- | --- |
| cases | 326 | 335 |
| Studio cases of `review-comments.md` | 0 | 9, to-dos |
| equality jobs, shards 1 to 4 | 413, 379, 356, 402 s | 439, 360, 446, 448 s |
