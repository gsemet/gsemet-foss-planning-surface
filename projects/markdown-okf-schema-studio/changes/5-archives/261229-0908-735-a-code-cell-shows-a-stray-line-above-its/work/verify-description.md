# CR-735 description check (PR 886), second pass

Result: VERIFIED
Head: a6d27496b52f9b1380337b7b43ebd389a57db8b6
Checked: the failed items of the first pass, in the body as posted (`gh pr view 886`; it equals `pr-body.md`,
`diff --strip-trailing-cr -B`: SAME). No test or build run.
open: none

## Changes, last bullet: matches the diff

Posted: "Tests for a code cell at the root, in a note, a quote, a list item, an alert and context tags, after a `+++` line
and in an included document, and one more row in the requirement for `+++` lines."
`git diff c83b8613..a6d27496 -- test requirements`: `blockBreakInContainer.test.ts` has a case for each of root, note,
quote, list item, GitHub alert, context tags (two) and after a root `+++` line; `mystScenarios.test.ts` has the included
document; SwRS-MDOKFSTUDIO-MYST-030 S1 gains one row. No place is claimed without a test.

## Test plan, first line: proven

Posted: "(on c83b861, 11 of the 12 new tests fail; the twelfth checks that a written `+++` line stays text and passes there
too)". The diff adds 12 tests. `verifier/base-tests.log`: `tests 39`, `pass 28`, `fail 11`, all 11 failures are new tests;
the one new test that passes is "a written +++ line that names the kind of a code cell still renders as text".

## The rest of the body

`diff` of `scratch/pr-body.checked-1.md` against `pr-body.md`: the two lines above, and the Autonomous decisions section,
which the first pass already judged: it matches `02-answers.md` ("Code cells only. A `+++` line the author writes inside a
note, quote, list item or alert stays shown as text"). Everything else carried from the first pass at a6d2749: the head
has not moved.
