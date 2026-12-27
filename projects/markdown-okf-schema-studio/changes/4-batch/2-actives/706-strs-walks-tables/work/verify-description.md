# CR-706 verification (description pass 2, short)

Result: VERIFIED
Head: 451b8963f0f17778fc2f895f6353d834396d202a
open: none
Judged: D1, D2, D3 of pass 1, its three Wording lines and the lines changed since (`scratch/pr-body.checked-1.md` against `pr-body.md`).
Wording: 1, at the end.

## Claims, at 451b896

D1 VERIFIED, at 451b896. The body gives 14 walk times. Command: `gh api --allow-escape-sequences repos/gsemet/markdown-okf-schema-studio/actions/jobs/161275374722/logs` (visual-3 of run 52155229422; copy `scratch/verifier-desc2-visual3.log`). All 14 match the rounded test durations; "tests 24, pass 24, fail 0". The job ran 262 s.

D2 VERIFIED, at 451b896. "HTML refusal test gains 022 S13; the already-in-the-target-form test gains 022 S17".
Command: `git diff origin/main...HEAD -- test/page/modules/listTable.test.ts` -> S13 alone added on "an HTML table with spans, markup or no body cells in a row is refused"; S16 and S17 added on "a table already in the target form is refused, ...". S16 is in the body's table of the 70 scenarios.

D3 VERIFIED, at 451b896. "took 263 to 310 s on recent runs of `main`": the six of `verify.md` C12 are 310, 270, 303, 263, 294, 295 s. `gh run list --workflow ci.yml --branch main`: newest run still 5f1d5c26, no newer one.

W1 VERIFIED, at 451b896. "## Internal references" is posted before the first fold.

W2 VERIFIED, at 451b896. The posted search, run over test/walks/tables.test.ts, test/walks/tableCellLayout.test.ts, test/integration/acceptance/table-editing.acceptance.ts, and over blockKeys.ts, editorWidgets.ts, tableInContainer.ts, tableInsertSlash.ts, tableMoves.ts, tableStructureReal.ts (the files with `@accepts_req StRS-MDOKFSTUDIO-TABLE`): no output in both runs.

W3 VERIFIED, at 451b896. "The two cell layout walks do not depend on the fonts of the machine."

Posted body, at 451b896: `gh pr view 846` -> the text of `pr-body.md`, head 451b896; worktree HEAD the same, `git status --porcelain` empty. `body_html`: 10 h2 (the last "Internal references"), 6 folds, 7 tables, no image, no user mention. `grep -c -i -E "gaeta|C:[\\/]+Users|/home/" pr-body.md` -> 0.

## Wording

Wording: Test plan and Internal references: "Time of each walk in that job, in ms, by use case path: TABLE-001 S1 3317, [...] the two cell layout walks 2095 and 1396." (under Test plan) -> the same paragraph moved under "## Internal references", before the folds, starting "Time of each walk in the `visual-3` job of the full run, in ms, by use case path:" (the project's PR rules allow no scenario ids outside that section; pass 1 asked for the line at that place).
