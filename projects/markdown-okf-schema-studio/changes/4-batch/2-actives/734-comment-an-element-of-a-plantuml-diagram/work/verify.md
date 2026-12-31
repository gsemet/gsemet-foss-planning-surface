# CR-734 verification: NOT VERIFIED

Head: 294980d14199bc242ee7e4ca65c240202de77ed9

- FAILED C20: PR CI is red at this head: job `visual` cancelled at its 12 minute limit, `checks` fail; see "C20".
- FAILED C13 (heavy-green part only): the heavy run at this head cannot be green, its `visual` job was cancelled too; see "C13".
- Fixed since 23e14bb: C14 and C17 (`diag-007-s3-diagram-click` passes in real VS Code).

The product behaviour and the one-line test fix are right. What is left: `visual` (part 1) no longer fits its time limit reliably with the page tests this CR adds.

## Proof, common

Second pass. PR 922 head `gh pr view 922 --json headRefOid` = 294980d (same at the end; worktree clean). Base 1afa4b3 (`git ls-remote` of the CR-751 branch, unchanged).

- Delta: `git diff --stat 23e14bb 294980d`: `test/integration/acceptance/diagrams.acceptance.ts | 3 +--`, one commit `294980d14`. The diff removes `await setEditMode(page, false);` and rewords one comment. No product file, no assertion, no other test moved.
- PR CI at 294980d: `gh pr checks 922` after the wait, run 52976792044: `visual fail 12m20s`, `checks fail`; pass: static, static-unit, static-windows, static-windows-unit, security, embed, equality 1-4, visual-2, visual-3, visual-4, viewer-graph, report; real VS Code jobs skipped.
- Heavy run 52976789007 (head 294980d, `workflow_dispatch`): job `acceptance (diagrams)` 164025914487 success. Not concluded when read.
- Images, probe logs and looks of 23e14bb stand: no product change, no window opened, nothing captured.
- Logs read this pass: `scratch/verifier-294980d/` (`acceptance-diagrams.log`, `visual.log`, `visual-23e14bb.log`, `visual-base.log`).
- Below, "carried" proofs are of 23e14bb: its PR run 52970678291 (all run jobs pass), its heavy run 52972540848, and `verifier/` files.

## Claims

C1 VERIFIED. carried from 23e14bb: no source or unit test moved. Unit XML, Linux and Windows, pass: `CR 734 C1: a comment on an element of a .puml file writes the markers and a target in the document alone, in one undo step` and `CR 734 C1: Set target on an element of a .puml file writes the target alone, or nothing`.

C2 VERIFIED. carried from 23e14bb: no source or unit test moved. Unit XML pass: `CR 734 C2: the element of a thread is found again in the .puml file as it is now, and its absence orphans nothing` and `CR 734 C2: a .puml file past the include budget of a render leaves its element not found`.

C3 VERIFIED. carried from 23e14bb: no source or unit test moved. Unit XML pass: both `CR 734 C3` session tests.

C4 VERIFIED. carried from 23e14bb: no source or test of it moved. Unit XML and `visual` log 164005733386 pass: both `CR 734 C4` tests.

C5 VERIFIED. carried from 23e14bb: no source or page test moved. `visual` log 164005733386 pass `CR 734 C5`; own probe (`verifier/probe-after*.log`).

C6 VERIFIED. carried from 23e14bb: no source or test of it moved. Unit XML, `visual` log pass `CR 734 C6`; probe positions on line 8.

C7 VERIFIED. carried from 23e14bb: no source or page test moved. `visual` log pass `CR 734 C7`, test read.

C8 VERIFIED. carried from 23e14bb: no source or page test moved. `visual` log pass `CR 734 C8`.

C9 VERIFIED. carried from 23e14bb: no source or test of it moved. `visual` log and unit XML pass `CR 734 C9`.

C10 VERIFIED. carried from 23e14bb: no source or page test moved. `visual` log pass, three `CR 734 C10` tests; `diagramFileClick.test.ts` unchanged, its 4 cases pass.

C11 VERIFIED. carried from 23e14bb: no source or page test moved. `visual` log pass, four `CR 734 C11` page tests; unit XML pass. A real JAR or command is not checked (P3), as `docs/user/plantuml.md` says.

C12 VERIFIED. carried from 23e14bb: no source or page test moved. `visual` log pass, two `CR 734 C12` tests.

C13 FAILED (heavy-green part). Judged at 294980d.
- Scenario, carried from 23e14bb (its test did not move): job `integration (2)` 164011787918 log `passed: real-input/comment-plantuml-file (2297 ms)`; test read.
- "Heavy CI green before the PR is ready" is not met: `gh api .../runs/52976789007/jobs`, filtered to `visual`: `294980d visual completed cancelled 14:02:42Z 14:15:03Z` (12 min 21 s, limit 12 min). The same job was cancelled in heavy run 52972540848 at 23e14bb (13:26:42Z to 13:38:42Z); the first pass read that run while `visual` was still running.
- The steering order was to read only `acceptance (diagrams)` in run 52976789007. I also read this one job's name, state and times (read-only, nothing cancelled or rerun).

C14 VERIFIED. Judged at 294980d.
- Real VS Code: job 164025914487 log: checkout `294980d14199bc242ee7e4ca65c240202de77ed9`, `STEP start: diag-007-s3-diagram-click`, `STEP done: diag-007-s3-diagram-click (4254 ms)`, `ci-acceptance: passed`. The step now runs through `opensWhatAPlantUmlFileComesFrom` (element click offers a comment, file stays closed; click beside opens `parts.puml`).
- Walk part: `visual-3` pass at 294980d (`gh pr checks 922`); its test carried from 23e14bb (`a click on an element of a .puml file offers a comment and a click beside it opens the file`).

C15 VERIFIED. carried from 23e14bb: no product, fixture or scenario moved. `visual-4` v81 and v82 passed, images looked at then; `visual-4` also pass at 294980d.

C16 VERIFIED. carried from 23e14bb: no source or unit test moved. Unit XML pass: three `CR-732: ... diagram file ...` worker-host tests and `CR 734 C16`.

C17 VERIFIED. Judged at 294980d. The one test that failed, `diag-007-s3-diagram-click` (it holds the base and `.mmd` assertions), passes (C14). The delta changes no assertion. The other tests of the PlantUML and `.mmd` changes: carried from 23e14bb (same test code and product; `visual` 261 of 261 there, run 52970678291). At 294980d the `visual` job was cut before all of them reported; no failed test line in its log. The PR's reasons for each changed assertion are not judged in this pass.

C18 VERIFIED. carried from 23e14bb: no spec or skill file moved. Unit XML: `cfmSpecExamples` 137 and `writingSkill` 17, 0 failed; no change in `docs/cfm/0.1/`.

C19 VERIFIED. carried from 23e14bb: no requirement or marker moved. `requirements-lint passed`; `static` pass again at 294980d.

C20 FAILED. Judged at 294980d. "`just check` before the push, then green CI at the same commit, or `just preflight`": CI is not green at 294980d.
- `gh pr checks 922`: `visual fail 12m20s` (job 164029219195), `checks fail`.
- `gh api .../check-runs/164029219195/annotations`: `failure: The job has exceeded the maximum execution time of 12m0s`.
- Its log: `just ci-visual 1` started 14:06:25Z, `The operation was canceled` 14:17:26Z; 203 passed lines of the 261 tests, no failed line. Last result 14:15:21Z; the next one at 23e14bb was `CR 734 C12`, 109.3 s there.
- Not red on the default branch: `visual` passed on main at f14a3f4 (10 min 27 s) and dc84f38 (11 min 07 s), and on the base 1afa4b3 (9 min 43 s, run 52957624540, 246 tests, `duration_ms` 316734).
- This CR's part: at 23e14bb the job took 10 min 31 s, 261 tests, `duration_ms` 381705 (+65 s over the base). The new `test/page/plantUmlFileInChromium.test.ts` and the 15 `CR 734` page tests sum to 243.6 s of test time (run in parallel), `CR 734 C12` alone 109.3 s.
- So not only a slow runner: of four runs of this job on the CR's product, one passed (23e14bb PR) and three were cancelled at 12 min (23e14bb heavy, 294980d PR, 294980d heavy).
- Also: the note before this push is `npm run compile pass` and the one acceptance step run locally, not `just check`; the CI form of the gate is the one that applies.
- Long gate: none in the project's rules.

## Looks

carried from 23e14bb: no new or changed image. The images in `verifier/evidence/` were opened then: no username, no home folder.

## Other notes

- A rerun of `visual` could pass on a faster runner and would not remove the thin margin (main itself came within 53 s of the limit).
- Heavy run 52972540848 ended `failure`: `acceptance (diagrams)` failed, `visual` cancelled, `checks` and `report` failed; every other run job passed, `perf`, `stress`, `integration` and the other acceptance groups included.
- `host-web/webStudio.ts` `refresh()` now tells the page to read PlantUML includes again (CHANGELOG fix line), with its test and SwRS-EMBED-011 marker.
