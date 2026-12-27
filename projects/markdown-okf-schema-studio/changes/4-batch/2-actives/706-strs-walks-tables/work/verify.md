# CR-706 verification (full pass)

Result: VERIFIED
Head: 451b8963f0f17778fc2f895f6353d834396d202a
open: none
Known gaps, reported and not fixed here: SwRS TABLE-014 S3 (emptied compact cell) and TABLE-003 S2 ("row is taller").
The PR's description is not judged (full pass).

## Notes on the run

- All claims are judged at 451b8963f0f17778fc2f895f6353d834396d202a. Base for the before and after: 5f1d5c26ac35be6b16622db01ec3e330406d22f8 (merge base, read as git blobs, no worktree).
- Way out used: I ran `npm run test:walks` and `npm run test:acceptance -- --group table-editing`, because this CR changes what these checks cover. No unit test, lint, type check or gate was run by me.
- Setup: `just dev` in the worktree, exit 0; `git status` clean after it.
- Paths below are relative to this work folder, unless they start with `test/`, `src/` or `requirements/`.

## Claims

C1 VERIFIED, at 451b896. Command: `python verifier/counts.py` on head and base (`verifier/evidence-counts-head.txt`, `verifier/evidence-counts-base.txt`).
Head, all scopes: 184 paths, 146 without "Tested by", 135 without "Accepted by". Base: 158 and 143. So 12 and 8 fewer.
Tables head: 12 paths, 12 with `@tests_req` outside test/integration/, 12 with `@accepts_req`. Tables base: 0 and 4.

C2 VERIFIED, at 451b896. `just site-assemble` stopped at its gallery step ("the final review report is missing": it needs the e2e reports); the requirements, compile and bundle steps before it had run. `npm run site` then exit 0.
`node verifier/sitecheck.js` over the pages StRS-MDOKFSTUDIO-TABLE-001 to 008: "paths 12, with a file in both columns 12" (`verifier/c2-site.txt`).
Image `verifier/evidence/c2-table-005-paths.png`, opened once: both TABLE-005 paths show a file in both columns; no user name, no home folder.

C3 VERIFIED, at 451b896. `npm run compile && npm run bundle && STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks` on Windows: tests 24, pass 24, fail 0, skipped 0 (`verifier/walks.log`); 12 are the table walks of test/walks/tables.test.ts.
CI visual-3, heavy run 52155229422 and PR run 52155149313 (job 161275088616): 24 pass, 0 fail, 0 skipped in both.

C4 VERIFIED, at 451b896. One temporary break per named file, each rebuilt and walked (`python verifier/breaks.py`, logs `verifier/break-*.log`). This edited four src files for the time of the run; all restored byte for byte, rebuild exit 0, `git status --porcelain` empty, HEAD unchanged.
- tableCellEditor.ts, Tab ignores Shift: "the keyboard moves the cell editor from cell to cell..." fails (timed out waiting for the editor in row 1, column 1); 11 pass, 1 fails.
- tableRowMove.ts, drop index off by one: both move walks fail on the document order; 10 pass, 2 fail.
- tableConversion.ts, list-table cell upper-cased: the TABLE-005 S1 walk fails on "the document is the first one, byte for byte"; 11 pass, 1 fails.
- tableEditActions.ts, inserted table one row short: the TABLE-008 S1 walk fails on the expected 3x2 table; 11 pass, 1 fails.

C5 VERIFIED, at 451b896. Search of test/walks/tables.test.ts, table-editing.acceptance.ts and the accepting functions for postMessage, dispatchEvent, executeCommand, hooks, controller, session, applyEdit: no walk in either column posts a page message, sets a hook or calls a controller or session.
Found and not steps of a walk: the harness opens the preview with `executeCommand` (starting state); tableInsertSlash.ts reads `__studioDiagnostics.startedAt` inside a failure message; the `applyEdit` calls of editorWidgets.ts are in other scenarios.

C6 VERIFIED, at 451b896. TABLE-005 S1: the walk asserts `walk.documentText() === source`, the acceptance `bufferText(document) === source`.
TABLE-002 S1: the walk asserts `documentChanges() === before + 1`, scenarioRowMoves `dragged === 1`. TABLE-005 S2: the walk and scenarioConversionRoundTrip assert `changes === 1`.

C7 VERIFIED, at 451b896. Heavy run https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52155229422 (`gh run view`: head 451b896, workflow_dispatch, success), every job green.
Times, job s / main step s: acceptance table-editing 77/31, trust-security 134/89, rendering-core 120/76; integration 540/506, 566/527, 249/216; stress 476/433, 538/494. The limits of 5 and 3 minutes are about twice the slowest acceptance shard.
CI logs (`scratch/verifier-ci-*.log`): "STEP done: table-005-s1-list-table-and-back (3842 ms)", "ACCEPTANCE passed"; "passed: real-input/" table-cell-enter, table-cell-inline-code, table-in-container, table-moves, table-structure, table-tab (also 11 of 11 in stress). These hold the 8 added acceptances and the completed ones.
Local too: `npm run test:acceptance -- --group table-editing` exit 0, "ACCEPTANCE passed: table-editing.acceptance (trusted) in 31 s" (`verifier/acceptance.log`); no test VS Code left running.

C8 VERIFIED, at 451b896. Diff of the completed tests read: every earlier assertion is kept (scenarioConversionRoundTrip expects the typed text added, no comparison dropped). Page tests renamed by the diff keep their assertions.
Captures: `gh run download 52155229422 -n e2e-integration-2-attempt-1` holds table-editing/r01-cell-enter-saves, r05-tab-adds-row and r08-cell-bold-shortcut (.png, .json, .md).
The three images, opened once: saved cell "one1", added row with "gamma / three" and "betaX", bold "one"; no user name, no home folder. Kept under scratch, not published.

C9 VERIFIED, at 451b896. counts.py: 30 table SwRS, 214 scenarios, 0 without `@tests_req`; base 70 without, on 23 SwRS. No marker names a missing table scenario.
Spot check of 13 scenarios (001 S2, 003 S2 and S3, 005 S4, 006 S2 and S6, 007 S17, 010 S4, 012 S7, 013 S4, 018 S8, 024 S3, 014 S3): the marked test matches the scenario; 009 S7 marks the visual check of the cell bar.
TABLE-006 S6, removed half (host file dialog): right, as the three `hostDialog` actions (Image, Document link, Figure) have scope "block" only, so the cell group shows none.

C10 VERIFIED, at 451b896. counts.py: 161 test paths named by the table SwRS, 0 missing (base 158, 7 missing); no bare test file name is unknown.

C11 VERIFIED, at 451b896. `gates/just-check-r3.log`, first line `66d92d1c739a3a7389e07039611c6baface2ba4d`, ends "check: passed", "just-check-exit=0"; it ran on that head plus the worktree committed as 451b896 (coder/r3.md). `chantier handoff CR-706` notes "before first push at 66d92d1c: just check: pass".
At 451b896, CI static jobs pass: "check: check-markers passed", "check: requirements-lint passed", "check-requirement-ids: passed (0 ids added, 16 refs compared)". The diff holds no baseline file.

C12 VERIFIED, at 451b896. `gh pr checks 846`: every check that runs passes (heavy jobs are skipped there and covered by C7).
visual-3 before, recent main runs: 310 (base 5f1d5c26), 270, 303, 263, 294, 295 s. After: 288 s (PR run), 262 s (heavy run). Under 540 s.
Walk times in CI, ms (heavy run visual-3): TABLE-001 S1 3317, 001 S2 1640, 002 S1 1397, 002 S2 1383, 003 S1 1335, 004 S1 1249, 004 S2 1250, 005 S1 2425, 005 S2 1926, 006 S1 1274, 007 S1 1254, 008 S1 2583; the two layout walks 2095 and 1396.

C13 VERIFIED, at 451b896. `git diff --name-only origin/main...HEAD -- src requirements/tiers/strs`: no file. counts.py: no StRS with `acceptance_exemption: true`.
