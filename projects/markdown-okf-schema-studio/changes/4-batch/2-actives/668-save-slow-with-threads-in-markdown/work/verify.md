# CR-668 verification

Result: NOT VERIFIED. The code meets the specification; the CHANGELOG figures do not hold on this base.
Head: b003be35e168b862bc674106358aab8924ad9167
Base: cba22efd426f9b84cb2c3964da29ed681ade2448 (origin/main)
Failed: claim 5, CHANGELOG figures (fix is one line)

## Claim 1: the cost tests fail on the base and pass at the head. PASS

Judged: b003be35, base cba22efd. Command in both worktrees, after `npm run compile` (the test file copied into the base):
`node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/core/comments/inFileReadCost.test.js`

- Base: `pass 1, fail 2`. Read test: actual `{scans: 40, listings: 41}`, expected `{scans: 2, listings: 3}`. Repair test: actual `{scans: 1, listings: 40}`, expected `{scans: 1, listings: 2}`. The third test (equal results) passes on the base, as it should. `tsc` reports one error there (TS2554, the test passes a third argument to `textBetween`) and still emits.
- Head: `pass 3, fail 0`.
- Own count over ten placements (`verifier/evidence/counts.js`, 2 against 40 threads): at the head one read makes 1 scan and 1 listing for both counts in nine placements, 0 and 1 for code blocks; at the base 40 scans and 41 listings for 40 threads.

## Claim 2: same results on base and head. PASS

Judged: b003be35 against cba22efd, both compiled, loaded as two module sets in one process.
`node --import ./scripts/register-myst-patches.mjs verifier/evidence/same-results.js . <base> 6000`

Output: `hand + random: {"docs":6312,"threads":14221,"repaired":882,"edits":1950,...,"textBetween":8884,"defined":4216,"errors":0}` and `differences: 0`.

- Compared deep-equal: `readThreadSource`, `planMarkerRepair`, and per thread `textBetween` and `resolveStart`, with and without the shared scan and list.
- Hand corpus (312 documents): LF, CRLF, CR, with and without front matter; paragraph, heading, list item, table cell, footnote, titled container, whole block, code block, picture, SVG, quote, card, `<details>`; lost, reversed, doubled and unreadable threads; overlapping and nested threads; old-form start markers (120 documents got repair edits, 504 edits); markers at heading starts.
- Random documents: 6000, fixed seed; `retarget` of all four kinds and six thread reasons met.

## Claim 3: existing comment tests pass, unmodified. PASS

Judged: b003be35.

- `git diff --name-status cba22efd HEAD -- test tests`: `A test/core/comments/inFileReadCost.test.ts`, nothing else.
- CI run 51311825651 (`headSha` b003be35), artifacts `reports-static-attempt-1` and `reports-static-windows-attempt-1`, `unit/tests-unit.xml`: every literal test title of `inFileStart`, `inFileThreads`, `inFileTextMove`, `inFileTextMoveStart`, `inFileRepair`, `retargetPlan`, `placementMatrix`, `consecutiveThreads`, `textRetargetComments` and `inFileReadCost` is in the report, none failed or skipped, on Linux and Windows.
- The one `failure` element of each report is a declared `todo` of `placementCheckCost` (CR 617); the `unit` step passed.

## Claim 4: code and requirements as specified. PASS

Judged: b003be35, `git diff cba22efd..HEAD`.

- `findRetargetable` makes the scan at the first thread that needs it (`scanned ??=`) and takes the list from `candidates`; the order of its tests and of `parseThreadSource` is unchanged.
- `textBetween` and `resolveStart` take the optional scan and list; `planTextMove` still calls them without.
- `planMarkerRepair` lists once and passes scan and list to `repairThread`; the check of an edited text does not use them. No cache added.
- `SwRS-MDOKFSTUDIO-REVIEW-045` S9 added, the test carries `#S9`, the repair test `REVIEW-055#S2`, a dated log entry. CI `requirements-lint` passed.
- Limit, stated in the REVIEW-055 verification note and confirmed: the repair count still grows for markers in place at a heading start, after a footnote mark or after a task box (81 scans and listings for 40 threads against 5 for 2; base: 1601 scans for the heading start). The specification's "all markers already in place" is proven for three places only. The pull request should say so.

## Claim 5: the CHANGELOG states the measured figures of this change. FAIL

Judged: b003be35. The line says `Save to highlight median 1894 ms, was 7061 ms`. Command of the specification (Evidence 4), before and after in turn, three Saves per run, two runs per side; all figures and the load in `verifier/evidence/before-after.md`.

| | Run 1 median | Run 2 median | Six Saves |
| --- | --- | --- | --- |
| base cba22efd | 5058 ms | 5030 ms | 5046 ms |
| head b003be35 | 1531 ms | 1530 ms | 1531 ms |

Neither figure holds on this base: before is 5.0 s, not 7.1 s; after is 1.5 s, not 1.9 s. The gain is about 3.5 s here, the line reads as 5.2 s. The line's figures were measured on base 35c5321b, which does not hold f2fe0bfd (`git merge-base --is-ancestor`: exit 1; on cba22efd: exit 0), the "comment box and Save faster" change listed in the same `Unreleased` section.

Replacement for the parenthesis: `(2 MB, 400 threads: Save to highlight median 1531 ms, was 5046 ms, measured in a replica of the page and the host, not in a VS Code window)`.

## Claim 6: CI at the head. PASS

Judged: b003be35. `gh pr checks 786` (head `b003be35e168...`): `static`, `static-windows`, `security`, `embed`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope`, `checks`, `report` pass. `integration`, `acceptance`, `perf`, `stress` are skipped on a pull request. `just preflight` in full was not asked and not run.

The pull request's description was not judged.
