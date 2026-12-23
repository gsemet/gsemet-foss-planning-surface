# CR-668 verification

Result: VERIFIED (delta pass after the CHANGELOG figures changed).
Head: d01ef9314e0552379b0850cefd3cf16953242557
Base: cba22efd426f9b84cb2c3964da29ed681ade2448 (origin/main)
open: none

## Claim 1: the cost tests fail on the base and pass at the head. PASS

Judged: b003be35, base cba22efd. Carried from b003be3: the delta changes `CHANGELOG.md` only (claim 5, first bullet).
Command in both worktrees, after `npm run compile` (the test file copied into the base):
`node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/core/comments/inFileReadCost.test.js`

- Base: `pass 1, fail 2`. Read test: actual `{scans: 40, listings: 41}`, expected `{scans: 2, listings: 3}`. Repair test: actual `{scans: 1, listings: 40}`, expected `{scans: 1, listings: 2}`. The third test (equal results) passes on the base, as it should. `tsc` reports one error there (TS2554, the test passes a third argument to `textBetween`) and still emits.
- Head: `pass 3, fail 0`.
- Own count over ten placements (`verifier/evidence/counts.js`, 2 against 40 threads): at the head one read makes 1 scan and 1 listing for both counts in nine placements, 0 and 1 for code blocks; at the base 40 scans and 41 listings for 40 threads.

## Claim 2: same results on base and head. PASS

Judged: b003be35 against cba22efd. Carried from b003be3: no source file moved.
Both compiled, loaded as two module sets in one process:
`node --import ./scripts/register-myst-patches.mjs verifier/evidence/same-results.js . <base> 6000`

Output: `hand + random: {"docs":6312,"threads":14221,"repaired":882,"edits":1950,...,"textBetween":8884,"defined":4216,"errors":0}` and `differences: 0`.

- Compared deep-equal: `readThreadSource`, `planMarkerRepair`, and per thread `textBetween` and `resolveStart`, with and without the shared scan and list.
- Hand corpus (312 documents): LF, CRLF, CR, with and without front matter; paragraph, heading, list item, table cell, footnote, titled container, whole block, code block, picture, SVG, quote, card, `<details>`; lost, reversed, doubled and unreadable threads; overlapping and nested threads; old-form start markers (120 documents got repair edits, 504 edits); markers at heading starts.
- Random documents: 6000, fixed seed; `retarget` of all four kinds and six thread reasons met.

## Claim 3: existing comment tests pass, unmodified. PASS

Judged: b003be35. Carried from b003be3: no test or source file moved; CI passed again at d01ef93 (claim 6).

- `git diff --name-status cba22efd HEAD -- test tests`: `A test/core/comments/inFileReadCost.test.ts`, nothing else.
- CI run 51311825651 (`headSha` b003be35), artifacts `reports-static-attempt-1` and `reports-static-windows-attempt-1`, `unit/tests-unit.xml`: every literal test title of `inFileStart`, `inFileThreads`, `inFileTextMove`, `inFileTextMoveStart`, `inFileRepair`, `retargetPlan`, `placementMatrix`, `consecutiveThreads`, `textRetargetComments` and `inFileReadCost` is in the report, none failed or skipped, on Linux and Windows.
- The one `failure` element of each report is a declared `todo` of `placementCheckCost` (CR 617); the `unit` step passed.

## Claim 4: code and requirements as specified. PASS

Judged: b003be35, `git diff cba22efd..HEAD`. Carried from b003be3: no source or requirement file moved.

- `findRetargetable` makes the scan at the first thread that needs it (`scanned ??=`) and takes the list from `candidates`; the order of its tests and of `parseThreadSource` is unchanged.
- `textBetween` and `resolveStart` take the optional scan and list; `planTextMove` still calls them without.
- `planMarkerRepair` lists once and passes scan and list to `repairThread`; the check of an edited text does not use them. No cache added.
- `SwRS-MDOKFSTUDIO-REVIEW-045` S9 added, the test carries `#S9`, the repair test `REVIEW-055#S2`, a dated log entry. CI `requirements-lint` passed.
- Limit, stated in the REVIEW-055 verification note and confirmed: the repair count still grows for markers in place at a heading start, after a footnote mark or after a task box (81 scans and listings for 40 threads against 5 for 2; base: 1601 scans for the heading start). The specification's "all markers already in place" is proven for three places only. The pull request should say so.

## Claim 5: the CHANGELOG states the measured figures of this change. PASS

Judged: d01ef93.

- `git diff --stat b003be35 d01ef931`: `CHANGELOG.md | 2 +-`, `1 file changed, 1 insertion(+), 1 deletion(-)`. One commit on b003be35.
- `git diff --word-diff`, same range: `median [-1894-]{+1531+} ms, was [-7061-]{+5046+} ms`, nothing else on the line.
- Both figures are those of the b003be35 pass on base cba22efd (six Saves each side: 5046 ms before, 1531 ms after; `verifier/evidence/before-after.md`). Not measured again: no source file moved.
- The rest of the parenthesis holds: 2 MB, 400 threads, replica of the page and the host, not a VS Code window.
- `git grep -nE "1894|7061" d01ef931 -- CHANGELOG.md docs requirements README.md`: only digits inside two image hashes and one uuid.

## Claim 6: CI at the head. PASS

Judged: d01ef93. After `git fetch`, the branch on origin is `d01ef9314e05...`; `git merge-base --is-ancestor origin/main d01ef931`: exit 0 (origin/main cba22efd).

- `gh pr view 786`: `headRefOid` d01ef9314e05..., base `main`, `MERGEABLE`, draft.
- `gh run view 51317811642`: `headSha` d01ef9314e05..., attempt 1, `completed`, `success`.
- Check list: `static`, `static-windows`, `security`, `embed`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope`, `checks`, `report` succeeded. `integration`, `acceptance`, `perf`, `stress`, `toc-loop`, `gallery`, `release-check`, `tag-release`, `release`, `pages` skipped.
- No long gate pass is recorded (`handoff CR-668`: box unchecked; none in `chantier.yaml`). `just preflight` in full was not asked and not run.

The pull request's description was not judged.
