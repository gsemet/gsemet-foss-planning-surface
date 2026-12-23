# CR-665 description pass 2: VERIFIED

Head: e9e3641ef81ff7c3d1aedbf516cf6eace70febb8
Judged: the body of PR #782 as posted (`gh pr view 782`, draft, base `main`), failed items and changes only; equal to `work/pr-body.md` but for the final blank line.
open: none
Images: none in the body, so no look was due; no username or home folder in the text.
No test or gate run; nothing changed on the forge.

`<F>` = the CR folder's `work/`. Changes judged: `diff <F>/scratch/pr-body.checked-1.md <F>/pr-body.md` (five lines). The rest is carried from e9e3641: same head, same text.

## Former failed 1: size of the ordinary document: proven

Posted "198 kB, 1,720 ms, 1,714 ms". `<F>/verifier/evidence/ordinary-300.log`: `"chars":197710` in all twelve processes.

## Former failed 2: identical results: proven

Posted "For the seven hostile documents, the results of both were identical wherever the base finished." The table has seven hostile rows and the ordinary one. `<F>/verifier/evidence/render-compare.log` gives the same digest for each of the seven, the base out of memory for the 40,000 openings (`verify.md` section 1).

## Other changes: proven

- Summary, "does almost all of that work only once (see Known gaps)": the times of `verify.md` sections 1 and 4, and the repeated work left is listed under Known gaps.
- Changes, callers: `git grep` at e9e3641 finds the helpers of `overlappingComments.ts` in `blankRuns.ts`, `findReplace.ts`, `inFileRepair.ts`, `inFileMove.ts`, `inFilePlacement.ts`, `inFileCatalogue.ts` (`markerLines`), `threadOnlyChange.ts` and `inFileSource.ts`.
- Deliverables, the two thread forms: `inlineThread.ts` writes `<!-- THREAD`; `inFileFormat.ts` `HEADER_LINE` and `BLOCK_BODY` read `COMMENT:<id>:thread` after `<!--`, with or without a space.

## Checks at the head

`git rev-parse HEAD` and `headRefOid`: e9e3641ef81ff7c3d1aedbf516cf6eace70febb8. `gh pr checks 782`: only `static` and `checks` fail, the other jobs that ran pass, as the unchecked "CI green" box states.

## Wording (does not change the verdict)

Wording: Deliverables: "`<!--COMMENT:…:thread` comment" -> "`<!-- COMMENT:…:thread` comment" (the form Studio writes, `inFileFormat.ts` line 101; the reader accepts both)
