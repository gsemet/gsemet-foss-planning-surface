# CR-665 verification: VERIFIED

Head: e9e3641ef81ff7c3d1aedbf516cf6eace70febb8
Base: b25bc32e246e87be9db095bb6e24e6c27063eb17 (PR #782)
open: none
note: one time input (200,000 `<target>` lines) takes the base 4.2 to 5.0 times its limit here; the spec asks 5. The test still fails on the base.

`<V>` = `work/verifier`. `<W>` = the CR worktree. Both builds: `git archive <sha> src` compiled with the worktree's `tsc` into `<W>/out/verifier-665/{base,head}`. Scripts run as `node --import file:///<W>/scripts/register-myst-patches.mjs <V>/<script> <W>/out/verifier-665`, Node v24.22.2, AMD 7800X3D, machine shared with other work. Every claim is judged at e9e3641.

## 1. Same output, hostile inputs no longer slow: proven

`render-compare.cjs` (`renderPreviewDocument` and `readThreadSource`, one process per build and case; digest of HTML, comments and threads). Log `<V>/evidence/render-compare.log`.

| case | chars | base ms | head ms | same digest |
| --- | --- | --- | --- | --- |
| 1ef4 fence | 200,129 | 27934 | 14 | yes |
| 1ef4 raw svg, CRLF | 260,127 | 2066 | 14 | yes |
| 500a spaces and blank lines, CRLF | 180,065 | 4376 | 66 | yes |
| 500a blank lines | 150,055 | 18428 | 118 | yes |
| 4769 openings | 63,004 | 509 | 38 | yes |
| 4769 openings and `<target>`, CR | 90,004 | 7559 | 71 | yes |
| 4769 openings and `<comment>`, CRLF | 255,005 | 13791 | 60 | yes |
| 4769 openings and markers | 129,004 | 1296 | 68 | yes |
| 4769 40,000 openings | 840,004 | out of memory | 217 | base gave none |
| 186a line of spaces, CRLF | 200,033 | 25502 | 10 | yes |
| 186a no closing tag | 270,027 | 372 | 72 | yes |
| 186a no closing tag, CR | 496,027 | 81 | 61 | yes |
| mixed valid and overlapping: LF, CRLF, CR, mixed endings | 2,690 to 2,904 | 310 to 898 | 318 to 333 | yes, all 4 |
| mixed large, CRLF (850 comments, 844 threads) | 78,031 | 378 | 364 | yes |

## 2. Callers of the changed functions give the same result: proven

`callers-diff.cjs <builds> 20000 <seed>`, seeds 11 and 2026, base against head on random documents with valid and overlapping threads and all line endings. Logs `<V>/evidence/callers-diff-{11,2026}.log`, each ends `differences: 0` over 20,000 documents (about 5,500 with overlapping comments, 11,000 anchored threads).

Compared: `findThreadComments`, `readThreads`, `readThreadSource`, `blankRuns`, `quoteBlankRuns`, `shownBlankLines`, `markerLines`, `planMarkerRepair`, `planFindReplace`, `planNewThread`, `planJsonMove`, the delete, resolve and reply plans, `classifyThreadChange`, `sealThreadDrafts`, `parseThreadBody`, `threadReplyEdit`, `sanitizeSvg`, rendered HTML (the random `okf-svg` token of each render replaced first).

## 3. A comment list result cannot be changed by one caller for the next: proven

Same runs, `cacheCheck` in `callers-diff.cjs`, head: two reads of one text share no object and are deeply equal, shared references inside a result included; after every object of both is changed, a third read equals the first. `cache checked: 20000` per seed (about 347,000 objects, about 10,500 results with a shared reference), no fault (a fault counts in `differences`). Results hold only plain objects and arrays.

## 4. Each new time test would fail on the base: proven

`time-tests-on-base.cjs` runs the input and the measured call of each of the 11 new time tests (12 inputs) on both builds. Logs `<V>/evidence/time-tests-on-base{,-2}.log`, two runs. Every input is over its limit on the base and far under it on the head, with the same result.

| input | limit ms | base ms (run 1, 2) | head ms |
| --- | --- | --- | --- |
| DIAG-024 style value | 2000 | 22705, 25165 | 7, 8 |
| REVIEW-029 message line | 3000 | 25288, 27561 | 0 |
| REVIEW-029 blank lines | 3000 | 21400, 23286 | 19, 17 |
| REVIEW-031 last line and reply | 3000 | 50710, 61097 | 1 |
| 60,000 openings | 3000 | 18604, 23386 | 47, 57 |
| 40,000 openings, two reads | 10000 | out of memory | 698, 781 |
| 6,000 `<target>` openings | 2000 | 20091, 25628 | 11, 12 |
| 4,000 `<comment>` openings | 2000 | 15190, 18215 | 18, 19 |
| 200,000 `<target>` lines | 3000 | 12607, 13792 | 50, 65 |
| block line of spaces | 3000 | 26507, 25825 | 1 |
| typed message | 3000 | 25522, 33153 | 0 |
| 30,000 openings, blank lines | 2000 | 19844, 22247 | 38, 39 |

The 200,000 `<target>` input, five more base runs: 12675, 13168, 14902, 13957, 13932 ms, so 4.2 to 5.0 times 3000 ms ("Evidence, Time" of the spec asks at least 5). All other inputs are over 6 times.

## 5. Ordinary documents are not slower: proven

`ordinary.cjs`: a source of its own for every run, so no cache hit. Medians. Logs `<V>/evidence/ordinary.log`, `ordinary-300.log`.

| case | `readThreadSource` base / head ms | render base / head ms |
| --- | --- | --- |
| 3 threads | 1.2 / 1.1 | 1.6 / 1.5 |
| 3 threads, CRLF | 1.2 / 1.3 | 1.8 / 1.9 |
| 30 threads | 49.2 / 49.7 | 4.6 / 4.8 |
| 300 threads, six alternated processes each | 1720 / 1714 | 21 / 14 |

A first 300-thread pass under more load gave 3972 / 4355 ms for the read; the six alternated processes show no difference. 1,000 openings over one oversized image target: read 3347 / 14 ms.

## 6. Requirement rows, markers, changelog line: proven

`git diff b25bc32e e9e3641 -- CHANGELOG.md requirements/ src/ test/`:

- DIAG-024 new scenario S5; REVIEW-029 S4 three rows; REVIEW-031 S4 two rows; REVIEW-045 three rows in S3, one in S6; EDIT-049 new scenario S7: every row of the spec's table.
- `requirements/tiers/log.md`: dated entry for CR-665.
- `@implements_req` on the new and moved functions (REVIEW-057 implementation file moved to `inFileBlockRead.ts`); `@tests_req` added for DIAG-024#S5, EDIT-049#S7, REVIEW-029#S4, REVIEW-031#S4, REVIEW-045#S3 and S6.
- `CHANGELOG.md` `## Unreleased`: one line, with `CR-665 ... PR #782`.
- The six `[ \t]+$` places, `\n+$` and `\s*!important$` are gone: `git grep` finds only the anchored `LEADING_MARK` (same on the base) and two comments.

## 7. Checks at the head

`gh pr checks 782` at e9e3641: pass `embed`, `report`, `security`, `static-windows`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope`; fail `static` and the `checks` roll-up. In `static` (run on the merge of e9e3641 into b25bc32e) `check: passed`, unit tests included, then `npm audit` fails on `es-toolkit >=1.26.0 <1.53.1`. `package.json` and `package-lock.json` have no diff, so the advisory is the base's. `main`'s own `static` at b25bc32e (run 51125599389, 2026-12-22 17:39Z) passed before; `main`'s run failed on `visual` only.

Driver's note: "before first push at e21c1a0: just check without unit and release-tests: pass". No suite, gate or `just check` run by the Verifier.

## Seen, not the CR's and not judged

- An SVG written on the line after a marker comment renders as a comment chip holding the internal placeholder `okf-svg:<token>:0`, on the base and on the head alike (seen in the differential).
- Coder r2's open point: placing a comment in a document with 40,000 overlapping openings repeats work in `sameOtherThreads` (a write, not in the spec's caller table).
