# CR-706 verification (description pass 3, short)

Result: NOT VERIFIED
Head: 4d441ba4a920a920e339268518a737bbd2968981
Failed: D1 (the CI bullet claims the acceptance time limits, which this diff no longer changes).
open: D1
Judged: the lines changed since `scratch/pr-body.checked-2.md`, and what round 4 and the rebase make the text owe.
Wording: 2, at the end.

## Failed, at 4d441ba

D1 FAILED, at 4d441ba. Posted: "CI: `table-editing` joins the acceptance matrix, and the acceptance job limits are set from a measured run (5 minutes for the job, 3 for the test step)."
`git show 1b846272:.github/workflows/ci.yml` -> job `acceptance` already has `timeout-minutes: 5`, step `timeout-minutes: 3` (ce3cc480, on `main`). `git diff 1b846272..HEAD -- .github/workflows/ci.yml` -> only the comment above the limit and the matrix line change. The second half of the bullet is true of `main`, not of this change (the rebase made it stale).
Replacement: "- CI: `table-editing` joins the acceptance matrix, and the comment on the acceptance time limits (unchanged: 5 minutes for the job, 3 for the test step) now records its measures."

## Verified

D2 VERIFIED, at 4d441ba. Posted = `pr-body.md` (`gh pr view 846 --json body`, one trailing newline apart), head 4d441ba, draft. `body_html`: 10 h2, 6 folds, 7 tables, no image, no user mention; no user name, home folder or STALE mark; no `issue:` line in the CR.

D3 VERIFIED, at 4d441ba. Three layout walks and two corrected rows, each with a test: `git diff 8791dabc..4d441ba4`; behaviour in `verify.md` R1, R2. Four renamed tests: `git diff -U0 1b846272..HEAD -- test` (click outside, T35 pipes, cell arrow, Escape or Done). Bench `documentChanges()` in `git diff -- test/walks/bench.ts`.

D4 VERIFIED, at 4d441ba. `just check`: `gates/just-check-r4.log` ends "check: passed" (tree committed as 4d441ba, `coder/r4.md`). Walks 45 of 45: `verify.md` C3. Review: `log CR-706`, "r4 approved at 8791dabc..., committed as 4d441ba...". CI: `gh pr checks 846` all pass; run 52175023034 (`gh run view`) conclusion success, attempt 2; the first attempt's red step: `verify.md` C7.

D5 VERIFIED, at 4d441ba. `gh run view 52175023034 --json jobs`: acceptance 54, 105, 108, 87 s; integration 588, 527, 272 s; stress 480, 589 s; visual-3 318 s; PR visual-3 347 s (`verify.md` C12).
`main` runs before the workspace walks (52134027670 to 52114800444): visual-3 310, 270, 303, 263, 294, 295 s.

D6 VERIFIED, at 4d441ba. 15 walk times against `gh api .../jobs/161350017299/logs` (`scratch/verifier-desc3-visual3.log`): all match, rounded; 45 pass, 0 fail.

D7 VERIFIED, at 4d441ba. "Each walk ... shown to fail": the 12 in the table (`verify.md` C4), the long-cell wrap walk (`coder/r3.md`); for the other two layout walks no break was recorded, so: `python -I verifier/desc3-breaks.py`, one temporary break each in built files of `out/` (restored byte for byte, `git status --short` empty, no tracked file touched):
narrow column not widened -> "the column grows to 300 px or the room: 135.375 then 135.375"; arrows leave the cell from any line -> "ArrowDown on a middle line stays in the cell" (`verifier/desc3-break-*.log`).
The layout walks pass on Windows and Linux (other fonts): `verify.md` R2, C3.

D8 VERIFIED, at 4d441ba. No shortcut: the posted search over tables.test.ts, tableCellLayout.test.ts, table-editing.acceptance.ts and the files with `@accepts_req StRS-MDOKFSTUDIO-TABLE` -> no match.

D9 VERIFIED, at 4d441ba. Known gaps: the two dropped rows are corrected (R1, R2); no `UNVERIFIED` claim. Human decisions: the owner's standing rule of 2026-12-27, recorded in `710-strs-walks-myst/02-answers.md` ("Toujours l'exigence"), and `02-answers.md` of this CR for the compact cell.

## Wording

Wording: Human decisions: "When a requirement row contradicts the product and the behaviour is reasonable, the behaviour is kept and the row corrected." -> "When a requirement row contradicts the product, the behaviour is kept and the row corrected." (the recorded rule has no condition).
Wording: Test plan: "so each walk was instead shown to fail when its path is broken, table below" -> "so each walk was instead shown to fail when its path is broken; the use-case walks are in the table below".
