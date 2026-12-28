# CR-706 verification (short pass on C12 after the re-run of the failed jobs)

Result: VERIFIED
Head: 1cf6fe2334d95d6a0b7a6905b8151483529b4174
open: none
C12 now holds: run 52282864658, attempt 2, succeeded at this head. Every other claim keeps its result.
The PR's description is not judged.

## Notes on the run

- This pass judged C12 only, at the same head 1cf6fe2334d95d6a0b7a6905b8151483529b4174 as the pass before (kept in `verifier/verify-1cf6fe2-c12-red.md`). Worktree HEAD and remote branch head are 1cf6fe2, `git status --short` empty, base branch head still aae4aef319be7570c68c69ba0e35bbc8cf3bf98c.
- Earlier passes: 1cf6fe2 and 4d441ba (`verifier/verify-4d441ba.md`). `git range-diff` of the judged states at 1cf6fe2: commits 1 and 2 changed to resolve conflicts (`ci.yml`, `how-we-test.md`, `project.guidelines.md`, `log.md`, `test/walks/bench.ts`), commit 3 identical; against 0d373fc all three `=`.
- `git diff 4d441ba 1cf6fe2` over `tables.test.ts`, `tableCellLayout.test.ts`, `table-editing.acceptance.ts`, `tableCellEditor.ts`, `tableRowMove.ts`, `tableConversion.ts`, `tableEditActions.ts`, `markdownTable.ts`: empty. No conflict marker in the tree (`git grep`, exit 1).
- Not run by me: any test, lint, gate, build or local walk. Proof is CI's logs and reads of the tree. No image captured or opened. No background task started in this pass.
- Paths are relative to this work folder, unless they start with `test/`, `src/`, `requirements/`, `docs/` or `.github/`.

## Claims

C1 VERIFIED, at 1cf6fe2. `python -I verifier/counts.py <worktree> HEAD` and `... aae4aef3` (`verifier/evidence-counts-head-1cf6.txt`, `verifier/evidence-counts-base-1cf6.txt`).
Head, all scopes: 184 paths, 66 without "Tested by", 64 without "Accepted by". Base: 78 and 72. So 12 and 8 fewer.
Tables head: 12 paths, 12 with `@tests_req` outside test/integration/, 12 with `@accepts_req`. Base: 0 and 4.

C2 VERIFIED, carried from 451b896: the CR changes no StRS and no StRS marker since, and the counts of C1 are the same for the tables. Proof there: `verifier/c2-site.txt`, "paths 12, with a file in both columns 12".

C3 VERIFIED, at 1cf6fe2. CI `visual-3` (job 161694762350, pass): "tests 100, pass 100, fail 0, skipped 0", the 12 table walks among them (`scratch/verifier-1cf6-pr-visual3.log`).
Windows half carried from 4d441ba: the walk files are unchanged (`verifier/walks-r4.log`, 45 of 45). The merged `test/walks/bench.ts` was not run on Windows.

C4 VERIFIED, carried from 451b896: the walks and the four `src/` files broken are unchanged (empty diff above). Proof there: `verifier/break-*.log`, each break failing its walk.

C5 VERIFIED, carried from 4d441ba: the walk files are unchanged. `git diff aae4aef3..HEAD -- test/walks/bench.ts` adds only the reading `documentChanges()` and its counter; no act, message or hook.

C6 VERIFIED, carried from 451b896: the walks and the acceptance of TABLE-002 S1 and TABLE-005 are unchanged; the merged counter still counts one per applied edit of the opened document, and the walks that read it pass in `visual-3`.

C7 VERIFIED, carried from 4d441ba: the CR's patch changes nothing a heavy job runs except a comment and the list of acceptance groups. Run 52175023034 at 4d441ba is now green (`gh run view`: attempt 2, success): acceptance table-editing, integration (1), (2), (3), stress (1), (2). The red of attempt 1 is gone.
No heavy run exists at 1cf6fe2 or 0d373fc; the base since brought `src/` changes (autosave, one Undo for a block session) that these real VS Code tests have not run against.

C8 VERIFIED, carried from 451b896: the CR's hunks in the completed tests are unchanged (range-diff). Captures `table-editing/r01`, `r05`, `r08` judged there.

C9 VERIFIED, at 1cf6fe2. counts.py: 30 table SwRS, 214 scenarios, 0 without `@tests_req` (base: 70, on 23 SwRS); no marker names a missing table scenario.

C10 VERIFIED, at 1cf6fe2. counts.py: 161 test paths named by the table SwRS, 0 missing (base 158, 7 missing).

C11 VERIFIED, at 1cf6fe2: the re-run `static` (job 161730913662) ran what was missing: "check: requirements-lint passed (113.5 s)", "check-requirement-ids: passed (0 ids added, 23 refs compared)", "check: passed", "ci-static: passed" (`scratch/verifier-1cf6-pr-static-rerun.log`). The CR's diff holds no baseline file (carried from 4d441ba: same patch).

C12 VERIFIED, at 1cf6fe2: the pull request CI is green.
`gh pr checks 846`: every job that runs passes, `static` (3 min 30 s, limit 8 min) and `checks` included; the others are skipped. `gh run view 52282864658`: headSha 1cf6fe2334d95d6a0b7a6905b8151483529b4174, attempt 2, completed, success. `gh pr view 846`: same head, `mergeStateStatus` CLEAN.
The red of attempt 1 was `static` cancelled at its time limit during `git fetch`, before any check step (`scratch/verifier-1cf6-pr-static.log`); the re-run of the same merge commit b207f217 passed.
The time limits hold: `visual-3` 382 s (before, on main, 263 to 310 s), under 540 s; visual 450 s, visual-2 303 s, visual-4 375 s. Table walks, ms, file order: 3666 1828 1360 1383 1361 1481 1511 2620 2105 1459 1313 2728.

C13 VERIFIED, at 1cf6fe2. `git diff --name-only aae4aef3..HEAD -- src requirements/tiers/strs`: no file. counts.py: no StRS with `acceptance_exemption: true`.

## Checks of the move

M VERIFIED, at 1cf6fe2: the merged acceptance matrix is whole. `.github/workflows/ci.yml` lists rendering-core, code-blocks, gfm, diagrams, block-editing, palette-slash, table-editing, lifecycle-sync, trust-security, in the order of `test/shared/e2eGroups.ts`, one for each file of `test/integration/acceptance/`; limit 12 for diagrams, 5 otherwise. `docs/how-we-test.md` and `project.guidelines.md` list the same nine. `test_workflows.py` is in `release-tests`, passed in `static-windows`; `static-unit` (with `howWeTest`) passed.

R1 VERIFIED, carried from 4d441ba: `src/page/modules/markdownTable.ts` is unchanged, SwRS TABLE-014 S3 still matches the product.

R2 VERIFIED, at 1cf6fe2: SwRS TABLE-003 S2; the walk "the open cell of a narrow column grows wider, and its row gets shorter" passes in CI `visual-3` (1428 ms).
