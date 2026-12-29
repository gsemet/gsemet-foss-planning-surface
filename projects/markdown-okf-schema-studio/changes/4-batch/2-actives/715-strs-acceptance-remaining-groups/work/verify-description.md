# CR-715 description check

Result: VERIFIED. The sentence that failed is fixed on the posted body of PR 882.
Head: 992655bb7a71e504e7cb918c378375fed528d9ac
open: none

## PR-BODY

PR-BODY PASS, judged at 992655bb7a71e504e7cb918c378375fed528d9ac.

Posted (`gh pr view 882`: `headRefOid` 992655bb, draft, open; text equal to `pr-body.md`):
"The runner was slower: security, which this change does not touch, took 86 s and 144 s. Release tests (82 s and 126 s) also run the 28 new tests. The added trace takes about 6 s."

- `git diff 191779a8..992655bb -- justfile`: changes `requirements-lint` and `release-tests` (adds `test_check_scenario_coverage.py`); the security recipe is unchanged.
- `scratch/verifier/base-static.log` and `static.log`: security "passed (85.5 s)" and "(144.4 s)"; release-tests "passed (81.8 s)" and "(126.2 s)".
- `release-tests.log`: "1038 passed" on the base, "1066 passed" at the head, 28 more.

Nothing else changed: the GraphQL `userContentEdits` of the body show that the edit of 2026-12-29T05:02:50Z differs from the one of 04:21:24Z, checked in `verify.md`, by this sentence only. The other facts, the images (same two URLs) and the render are carried from 992655b: same head, same text.

`gh pr checks 882` today: no check failing or pending; 10 skipped, as on any pull request.
