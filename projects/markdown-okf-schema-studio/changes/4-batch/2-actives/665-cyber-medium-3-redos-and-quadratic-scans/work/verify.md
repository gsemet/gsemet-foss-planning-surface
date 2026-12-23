# CR-665 verification: VERIFIED

Head: 2435df0cb75957a77be96a1573ee816584a7316e
Base: 5bd8b3518e17bdd1167cad34053a2bf31a81fbf4 (CR-663's head; PR #782)
open: none
note: one time input (200,000 `<target>` lines) takes the base 4.2 to 5.0 times its limit here; the spec asks 5. The test still fails on the base.

Repeat pass after the rebase. Claims 1 to 5 are carried (claim 0 says why), 6 and 7 are judged again. `<V>` = `work/verifier`. `<W>` = the CR worktree. Builds of the carried runs: `git archive <sha> src` compiled with the worktree's `tsc` into `<W>/out/verifier-665/{base,head}` (base b25bc32, head e9e3641). Scripts ran as `node --import file:///<W>/scripts/register-myst-patches.mjs <V>/<script> <W>/out/verifier-665`, Node v24.22.2, AMD 7800X3D, machine shared with other work. The PR's description is not judged in this pass.

## 0. The rebase and CR-663 change nothing this CR claims: proven (at 2435df0)

- Files of this CR: `git diff --name-only 5bd8b35 2435df0 -- src test requirements/tiers/swrs | xargs git diff --stat e9e3641 2435df0 --` prints nothing: each is byte identical to e9e3641.
- Patch of this CR: `git patch-id --stable` of `git diff b25bc32 e9e3641 -- src test requirements/tiers/swrs` and of `git diff 5bd8b35 2435df0 -- ...` (same paths) both give `6cde53f6e6aa49aff6f95a5eb6ec994bccd8a1e3`.
- New code below this CR, `git diff --stat e9e3641 2435df0`: in `src/` only `core/mapping/rawCopyTree.ts`, `page/modules/commentCompose.ts`, `page/modules/commentPlanMemory.ts`; also CR-663's tests and requirements, `CHANGELOG.md`, the log, and `package-lock.json` (main's es-toolkit update). None is a file of this CR.
- Where they could meet: `git grep -nE "rawCopyTree|commentCompose|commentPlanMemory|selectionBetween|commentPlacements" -- src/core src/host-api src/node-services src/session src/host-memory src/host-vscode` finds nothing (exit 1). CR-663's three modules are used by the page only, so the render, the thread reading and every caller measured in claims 1 to 5 do not reach them. `rawCopyTree` does not import a file of this CR (`git grep` of its imports).
- Conflicts: `git diff 5bd8b35 2435df0 -- CHANGELOG.md requirements/tiers/log.md` only adds lines (1 and 10, no line removed), so CR-663's entries stand; no conflict marker in either file.
- `git range-diff b25bc32..e9e3641 5bd8b35..2435df0`: commit 2 is `=`; commits 1 and 3 differ only by context and placement in `CHANGELOG.md` and the log; commit 4 is new, one blank line in the log.
- `git ls-remote`: the branch and `refs/pull/782/head` are 2435df0; CR-663's branch is 5bd8b35.

## 1. Same output, hostile inputs no longer slow: proven

carried from e9e3641: the CR's code, and all it runs through, is unchanged (claim 0).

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

carried from e9e3641: same reason as claim 1.

`callers-diff.cjs <builds> 20000 <seed>`, seeds 11 and 2026, base against head on random documents with valid and overlapping threads and all line endings. Logs `<V>/evidence/callers-diff-{11,2026}.log`, each ends `differences: 0` over 20,000 documents (about 5,500 with overlapping comments, 11,000 anchored threads).

Compared: `findThreadComments`, `readThreads`, `readThreadSource`, `blankRuns`, `quoteBlankRuns`, `shownBlankLines`, `markerLines`, `planMarkerRepair`, `planFindReplace`, `planNewThread`, `planJsonMove`, the delete, resolve and reply plans, `classifyThreadChange`, `sealThreadDrafts`, `parseThreadBody`, `threadReplyEdit`, `sanitizeSvg`, rendered HTML (the random `okf-svg` token of each render replaced first).

## 3. A comment list result cannot be changed by one caller for the next: proven

carried from e9e3641: same reason as claim 1.

Same runs, `cacheCheck` in `callers-diff.cjs`, head: two reads of one text share no object and are deeply equal, shared references inside a result included; after every object of both is changed, a third read equals the first. `cache checked: 20000` per seed (about 347,000 objects, about 10,500 results with a shared reference), no fault (a fault counts in `differences`). Results hold only plain objects and arrays.

## 4. Each new time test would fail on the base: proven

carried from e9e3641: the tests and the code are unchanged; the base they are compared with (no fix in `src/core/comments` or `src/core/security`) is the same code at 5bd8b35 (claim 0).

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

carried from e9e3641: same reason as claim 1.

`ordinary.cjs`: a source of its own for every run, so no cache hit. Medians. Logs `<V>/evidence/ordinary.log`, `ordinary-300.log`.

| case | `readThreadSource` base / head ms | render base / head ms |
| --- | --- | --- |
| 3 threads | 1.2 / 1.1 | 1.6 / 1.5 |
| 3 threads, CRLF | 1.2 / 1.3 | 1.8 / 1.9 |
| 30 threads | 49.2 / 49.7 | 4.6 / 4.8 |
| 300 threads, six alternated processes each | 1720 / 1714 | 21 / 14 |

A first 300-thread pass under more load gave 3972 / 4355 ms for the read; the six alternated processes show no difference. 1,000 openings over one oversized image target: read 3347 / 14 ms.

## 6. Requirement rows, markers, changelog line: proven (at 2435df0)

- `git diff 5bd8b35 2435df0 -- CHANGELOG.md`: one line added under `## Unreleased`, "... no longer freezes the Studio or runs it out of memory; every document reads as before (CR-665 ..., PR #782)", above CR-663's line.
- Same command on `requirements/tiers/log.md`: one dated CR-665 entry under `## 2026-12-22`, with a blank line before and after, naming DIAG-024 S5, REVIEW-029 S4, REVIEW-031 S4, REVIEW-045 S3 and S6, EDIT-049 S7.
- The requirement rows and the `@implements_req` and `@tests_req` markers: carried from e9e3641, the files are identical (claim 0). CR-663 changes EDIT-059, REVIEW-014 and REVIEW-044 only, none of this CR's six.
- In CI's `static` at 2435df0: `check-requirement-ids: passed (0 ids added, 15 refs compared)`, `check: requirements-lint passed`.
- The six `[ \t]+$` places, `\n+$` and `\s*!important$` gone: carried from e9e3641 (no file of `src/core/comments` or `src/core/security` changed since).

## 7. Checks at the head: green (at 2435df0)

`gh pr checks 782`: pass `checks`, `embed`, `report`, `security`, `static`, `static-windows`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope`; no failure; skipped: the jobs that run on `main` only and `pages`, `release`, `tag-release`. Run 51277838393.

`static` log (`work/scratch/static-2435df0.log`): `Merge 2435df0... into 99fb2d83...`, `check: unit passed (410.1 s)` (the new time tests are in it), `check: release-tests passed`, `check: passed`. The `es-toolkit` advisory that made `static` red at e9e3641 is gone (`found 0 vulnerabilities`).

No long gate is set for this project (`handoff CR-665`: none in `chantier.yaml`). No suite, gate or `just check` run by the Verifier.

## Seen, not the CR's and not judged

carried from e9e3641.

- An SVG written on the line after a marker comment renders as a comment chip holding the internal placeholder `okf-svg:<token>:0`, on the base and on the head alike (seen in the differential).
- Coder r2's open point: placing a comment in a document with 40,000 overlapping openings repeats work in `sameOtherThreads` (a write, not in the spec's caller table).
