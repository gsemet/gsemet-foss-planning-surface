# CR-706 verification (delta pass after the rebase and round 4)

Result: VERIFIED
Head: 4d441ba4a920a920e339268518a737bbd2968981
open: none
To act on: heavy run 52175023034 at this head is red in `integration (1)` only, step stock-coexistence, an earlier known flake this CR does not touch (see C7). Not re-run by this pass.
Both acceptance matrix entries live together; TABLE-014 S3 and TABLE-003 S2 match the product (R1, R2).
The PR's description is not judged.

## Notes on the run

- Judged head 4d441ba4a920a920e339268518a737bbd2968981, base 1b846272f3541fd998c7fa98ca5a767a62d4823f. Previous pass: 451b8963f0f17778fc2f895f6353d834396d202a, base 5f1d5c26 (kept in `verifier/verify-451b896.md`).
- `git range-diff` of the two: the two earlier commits change only `.github/workflows/ci.yml`, `docs/how-we-test.md` and `project.guidelines.md` (conflicts and comment); one new commit 4d441ba (2 SwRS, log, markdownTable.test.ts, tableCellLayout.test.ts). No `src/`.
- Way out used: `just dev` (exit 0, `verifier/just-dev-r4.log`), then compile, bundle and `npm run test:walks`, as the order asks. No unit test, lint, type check, gate or acceptance run by me. `git status --short` empty afterwards. No background task started.
- Paths are relative to this work folder, unless they start with `test/`, `src/`, `requirements/`, `docs/` or `.github/`.

## Claims

C1 VERIFIED, at 4d441ba. `python -I verifier/counts.py <worktree> HEAD` and `... 1b846272` (`verifier/evidence-counts-head-r4.txt`, `verifier/evidence-counts-base-r4.txt`).
Head, all scopes: 184 paths, 125 without "Tested by", 116 without "Accepted by". Base: 137 and 124. So 12 and 8 fewer.
Tables head: 12 paths, 12 with `@tests_req` outside test/integration/, 12 with `@accepts_req`. Base: 0 and 4.

C2 VERIFIED, carried from 451b896: the interdiff changes no StRS and no StRS marker, so the site's two columns are the same.
Proof at 451b896: `node verifier/sitecheck.js` over StRS-MDOKFSTUDIO-TABLE-001 to 008: "paths 12, with a file in both columns 12" (`verifier/c2-site.txt`); image `verifier/evidence/c2-table-005-paths.png`, opened then, no user name, no home folder.

C3 VERIFIED, at 4d441ba. `npm run compile && npm run bundle && STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks`, Windows: tests 45, pass 45, fail 0, skipped 0; the 12 walks of test/walks/tables.test.ts among them (`verifier/walks-r4.log`).
CI visual-3, PR run 52174916017 (job 161338735615): 45 pass, 0 fail, 0 skipped, 12 of 12 table walks (`scratch/verifier-r4-pr-visual3.log`).

C4 VERIFIED, carried from 451b896: the walks of tables.test.ts and the four `src/` files broken are unchanged by the CR's interdiff.
Proof at 451b896: `python verifier/breaks.py`, one temporary break in each of tableCellEditor.ts, tableRowMove.ts, tableConversion.ts and tableEditActions.ts, each failing its walk (`verifier/break-*.log`); files restored.

C5 VERIFIED, at 4d441ba. Earlier search carried from 451b896 (no posted message, hook, controller or session in either column).
The one new walk, read in `git diff 8791dabc..4d441ba4`: click, setViewportSize, hintOver, editMode, and `evaluate` calls that only read.

C6 VERIFIED, carried from 451b896: no walk or acceptance of TABLE-002 S1 or TABLE-005 changed.
Proof at 451b896: TABLE-005 S1 compares `walk.documentText()` and `bufferText(document)` with the source; TABLE-002 S1 and TABLE-005 S2 assert one document change in both columns.

C7 VERIFIED, carried from 451b896 for the three parts of `integration` together: the CR's interdiff changes nothing a heavy job runs.
Proof at 451b896: heavy run 52155229422 green in every job.
At 4d441ba, heavy run https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52175023034 (completed, conclusion failure), job s / main step s (`scratch/verifier-r4-times.log`):
acceptance table-editing 54/23, lifecycle-sync 87/54, trust-security 105/71, rendering-core 108/66, all green, the four shards together; limits 300/180 s.
integration (1) 54/24 RED, (2) 527/495 green, (3) 272/235 green. stress (1) 480/448 green, (2) 589/545 green, 11 rounds each.
Logs at this head: "STEP done: table-005-s1-list-table-and-back (4454 ms)", "ACCEPTANCE passed: table-editing.acceptance"; integration (2) "passed: real-input/" table-cell-enter, table-cell-inline-code, table-in-container, table-moves, table-structure, table-tab; stress (1) "PASS stress" table-tab 11 times. So every table scenario of this CR ran and passed here.
The red: "STEP failed: stock-coexistence (1836 ms): Open With of the delayed document left a ready preview active" (`scratch/verifier-r4-integration1.log`); the steps after it in part 1 did not run.
Not the CR's: the diff holds neither stockCoexistence.test.ts nor `src/`; the step passed (3.1 to 3.6 s) at the base 1b846272 (run 52164199037) and at 451b896 (run 52155229422). Same message before this CR: runs 48379955854 (CR-581) and 49003770071 (CR-604), recorded in 703-strs-walks-workspace/work/debugger/diagnosis.md.
The project's rules call a flake a bug: it needs a note for the Chief of Staff; `gh run rerun 52175023034 --failed` is the Driver's to run.

C8 VERIFIED, carried from 451b896: no completed test changed (range-diff).
Proof at 451b896: every earlier assertion kept; captures table-editing/r01, r05, r08 in artifact e2e-integration-2-attempt-1 of run 52155229422, opened then, no user name, no home folder.

C9 VERIFIED, at 4d441ba. counts.py: 30 table SwRS, 214 scenarios, 0 without `@tests_req` (base: 70, on 23 SwRS); no marker names a missing table scenario.
The spot check of 13 scenarios and the removed half of TABLE-006 S6 are carried from 451b896: those markers are unchanged.

C10 VERIFIED, at 4d441ba. counts.py: 161 test paths named by the table SwRS, 0 missing (base 158, 7 missing); no unknown bare test file name.

C11 VERIFIED, at 4d441ba. CI static jobs of PR 846 pass: "check: check-markers passed", "check: requirements-lint passed", "check-requirement-ids: passed (0 ids added, 16 refs compared)", "ci-static: passed" (`scratch/verifier-r4-pr-static*.log`).
`gates/just-check-r4.log` ends "check: passed" (head 8791dabc plus the worktree committed as 4d441ba, coder/r4.md). The diff holds no baseline file.

C12 VERIFIED, at 4d441ba. `gh pr checks 846 --repo gsemet/markdown-okf-schema-studio` (PR head confirmed 4d441ba): every check that runs passes; the skipped ones are the heavy and release jobs (C7).
visual-3 347 s (job 161338735615), under 540 s. Before, carried from 451b896: main runs 263 to 310 s.
Table walks there, ms, file order: 3934 1907 1623 1597 1586 1532 1557 2937 2055 1564 1356 2746.

C13 VERIFIED, at 4d441ba. `git diff --name-only 1b846272..HEAD -- src requirements/tiers/strs`: no file. counts.py: no StRS with `acceptance_exemption: true`.

## Checks asked by the order

M VERIFIED, at 4d441ba: both acceptance entries live together. `.github/workflows/ci.yml` line 763 `group: [rendering-core, table-editing, lifecycle-sync, trust-security]`, limits 5 and 3; `docs/how-we-test.md` line 282 and `project.guidelines.md` line 454 list the same four; test/integration/acceptance/ holds both files; both shards green in run 52175023034.

R1 VERIFIED, at 4d441ba: SwRS TABLE-014 S3 matches the product. `rewriteSegment` (src/page/modules/markdownTable.ts) read; `node verifier/probe-table014.js <worktree>` on the compiled module (`verifier/probe-table014.log`):
emptied `| c | d |` gives `| c |   |` and `| c | abc |` gives `| c |     |` (width kept, spaces only); filled `| c |   |`, `| c |  |`, `| c | |` give `| c | x |`; filled `| c |      |` gives `| c | x    |`.
The new assertions of test/page/modules/markdownTable.test.ts say the same and ran in CI (static-unit pass).

R2 VERIFIED, at 4d441ba: SwRS TABLE-003 S2 matches the product. The walk "the open cell of a narrow column grows wider, and its row gets shorter" passes on Windows (1299 ms) and in CI visual-3 on Linux (1524 ms); it asserts the column under 250 px then at least 300 px or the room, the row shorter, the other columns unchanged. The first layout walk (the row grows) passes in both.

Seen, not a fault of this change: the first two rows of the TABLE-014 S3 table hold unescaped pipes and render split (unchanged by round 4).
