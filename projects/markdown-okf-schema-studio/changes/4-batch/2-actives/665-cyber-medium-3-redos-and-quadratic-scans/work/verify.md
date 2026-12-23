# CR-665 verification: VERIFIED

Head: 35c5321b9c91ab7728c771d824b70476bdd9db50
Base: 171635fc898bc93ad0f36a8fe37198883a602761 (CR-666's head; PR #782)
open: none

Repeat pass after the restack. The CR's code patch is unchanged, but CR-666 (render scans) is now underneath and CR-663 is now above, so claims 1 to 5 were run again, not carried. `<V>` = `work/verifier`. `<W>` = the CR worktree. Builds: `git archive <sha> src` compiled with the worktree's `tsc` (exit 0 both) into `<W>/out/verifier-665r/{base,head}` (base 171635f, head 35c5321). Scripts ran as `node --import file:///<W>/scripts/register-myst-patches.mjs <V>/<script> <W>/out/verifier-665r`, Node v24.22.2, AMD 7800X3D, machine shared with other work. The PR's description is not judged in this pass.

## 0. What the move changes: the CR's patch is the same (at 35c5321)

- `git diff <base> <head> -- src test requirements/tiers/swrs | git patch-id --stable` gives `6cde53f6e6aa49aff6f95a5eb6ec994bccd8a1e3` for 5bd8b35..2435df0 and for 171635f..35c5321.
- Under the CR now: CR-661 and CR-666, not CR-663 (`git merge-base --is-ancestor 5bd8b35 171635f` exits 1; PR #781's base is this CR's branch).
- Shared file: `src/core/comments/inFileSource.ts`. `git diff 2435df0 35c5321 --` on it shows only CR-666's `detailsClose` -> `detailsCloses`, which is in both builds below. Nothing else in `src/core/comments`, `src/core/security`, `src/core/edits` or `blankRuns.ts` differs.
- No new importer of a changed module arrived underneath: `git diff -G'from ".*(comments/|blankRuns|svgSanitizer|findReplace|trimEnds)' --stat 5bd8b35 171635f -- src` prints nothing.
- `git ls-remote`: the branch and `refs/pull/782/head` are 35c5321; CR-666's branch is 171635f.

## 1. Same output, hostile inputs no longer slow: proven (at 35c5321)

`render-compare.cjs` (`renderPreviewDocument` and `readThreadSource`, one process per build and case; digest of HTML, comments and threads). Log `<V>/evidence/render-compare-35c5321.log`.

| case | chars | base ms | head ms | same digest |
| --- | --- | --- | --- | --- |
| 1ef4 fence | 200,129 | 25589 | 14 | yes |
| 1ef4 raw svg, CRLF | 260,127 | 2087 | 15 | yes |
| 500a spaces and blank lines, CRLF | 180,065 | 5215 | 74 | yes |
| 500a blank lines | 150,055 | 16197 | 128 | yes |
| 4769 openings | 63,004 | 544 | 29 | yes |
| 4769 openings and `<target>`, CR | 90,004 | 7455 | 73 | yes |
| 4769 openings and `<comment>`, CRLF | 255,005 | 14257 | 158 | yes |
| 4769 openings and markers | 129,004 | 3205 | 72 | yes |
| 4769 40,000 openings | 840,004 | out of memory | 263 | base gave none |
| 186a line of spaces, CRLF | 200,033 | 36349 | 9 | yes |
| 186a no closing tag | 270,027 | 367 | 94 | yes |
| 186a no closing tag, CR | 496,027 | 100 | 71 | yes |
| mixed valid and overlapping: LF, CRLF, CR, mixed endings | 2,690 to 2,904 | 355 to 967 | 335 to 425 | yes, all 4 |
| mixed large, CRLF (850 comments, 844 threads) | 78,031 | 733 | 416 | yes |

## 2. Callers of the changed functions give the same result: proven (at 35c5321)

`callers-diff.cjs <builds> 20000 <seed>`, seeds 11 and 2026, on random documents with valid and overlapping threads and all line endings. Logs `<V>/evidence/callers-diff-{11,2026}-35c5321.log`, each ends `differences: 0` over 20,000 documents (seed 11: 5,454 with overlapping comments, 10,959 anchored threads).

Compared: `findThreadComments`, `readThreads`, `readThreadSource`, `blankRuns`, `quoteBlankRuns`, `shownBlankLines`, `markerLines`, `planMarkerRepair`, `planFindReplace`, `planNewThread`, `planJsonMove`, the delete, resolve and reply plans, `classifyThreadChange`, `sealThreadDrafts`, `parseThreadBody`, `threadReplyEdit`, `sanitizeSvg`, rendered HTML (the random `okf-svg` token of each render replaced first).

## 3. A comment list result cannot be changed by one caller for the next: proven (at 35c5321)

Same runs, `cacheCheck` in `callers-diff.cjs`, head: two reads of one text share no object and are deeply equal, shared references inside a result included; after every object of both is changed, a third read equals the first. `cache checked: 20000` per seed (347,562 and 347,317 objects; 10,462 and 10,586 results with a shared reference), no fault (a fault counts in `differences`).

## 4. Each new time test would fail on the base: proven (at 35c5321)

`time-tests-on-base.cjs` runs the input and the measured call of each of the 11 new time tests (12 inputs) on both builds. Log `<V>/evidence/time-tests-on-base-35c5321.log`. Every input is over its limit on the base and far under it on the head, with the same result.

| input | limit ms | base ms | head ms |
| --- | --- | --- | --- |
| DIAG-024 style value | 2000 | 28231 | 7 |
| REVIEW-029 message line | 3000 | 31833 | 0 |
| REVIEW-029 blank lines | 3000 | 27069 | 22 |
| REVIEW-031 last line and reply | 3000 | 64172 | 1 |
| 60,000 openings | 3000 | 22560 | 60 |
| 40,000 openings, two reads | 10000 | out of memory | 667 |
| 6,000 `<target>` openings | 2000 | 26228 | 19 |
| 4,000 `<comment>` openings | 2000 | 18908 | 19 |
| 200,000 `<target>` lines | 3000 | 15769 | 52 |
| block line of spaces | 3000 | 34375 | 1 |
| typed message | 3000 | 34345 | 0 |
| 30,000 openings, blank lines | 2000 | 25084 | 37 |

The smallest ratio is 5.3 (200,000 `<target>` lines), at or over the 5 of the spec's "Evidence, Time".

## 5. Ordinary documents are not slower: proven (at 35c5321)

`ordinary.cjs`: a source of its own for every run, so no cache hit. Medians. Log `<V>/evidence/ordinary-35c5321.log`.

| case | `readThreadSource` base / head ms | render base / head ms |
| --- | --- | --- |
| 3 threads | 1.1 / 1.1 | 1.6 / 1.5 |
| 3 threads, CRLF | 1.2 / 1.3 | 1.5 / 1.7 |
| 30 threads | 17.5 / 18.0 | 1.9 / 2.0 |
| 300 threads | 2330 / 1975 | 27 / 19 |

1,000 openings over one oversized image target: read 4493 / 14 ms.

## 6. Requirement rows, markers, changelog line: proven (at 35c5321)

- `git diff 171635f 35c5321 -- CHANGELOG.md`: one line added under `## Unreleased`, "... no longer freezes the Studio or runs it out of memory; every document reads as before (CR-665 ..., PR #782)".
- Same command on `requirements/tiers/log.md`: one dated CR-665 entry, with a blank line before and after, naming DIAG-024 S5, REVIEW-029 S4, REVIEW-031 S4, REVIEW-045 S3 and S6, EDIT-049 S7. No line removed.
- `git grep -nE "CR-663|CR-665|^<<<<<<<|^>>>>>>>|^=======" 35c5321 -- requirements/tiers/log.md CHANGELOG.md`: only the two CR-665 lines. No conflict marker, no CR-663 entry left.
- Requirement rows and `@implements_req` / `@tests_req` markers: carried from 2435df0, same patch (claim 0). In CI's `static` at 35c5321: `check-requirement-ids: passed (0 ids added, 14 refs compared)`, `check: requirements-lint passed`, `check: check-markers passed`.
- The expressions the spec removes stay gone: carried from 2435df0, same patch (claim 0). The only `[ \t]+$` left in code is `LEADING_MARK` in `inFileThreads.ts`, anchored at `^`, in a file the move did not change.

## 7. Checks at the head: green (at 35c5321)

`gh pr checks 782`: pass `checks`, `embed`, `report`, `security`, `static`, `static-windows`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope`; no failure, none pending; skipped: the jobs that run on `main` only and `pages`, `release`, `tag-release`. Run 51295985091.

`static` log (`work/scratch/static-35c5321.log`): merge ref 4c9acb2a, whose tree `3ca6388c` equals the head's tree; `check: unit passed (272.9 s)` (the new time tests are in it), `check: release-tests passed`, `check: security passed`, `check: passed`.

No long gate is set for this project (`handoff CR-665`: none in `chantier.yaml`). No suite, gate or `just check` run by the Verifier.

## Seen, not the CR's and not judged

carried from e9e3641: not looked at again.

- An SVG written on the line after a marker comment renders as a comment chip holding the internal placeholder `okf-svg:<token>:0`, on the base and on the head alike (seen in the differential).
- Coder r2's open point: placing a comment in a document with 40,000 overlapping openings repeats work in `sameOtherThreads` (a write, not in the spec's caller table).
