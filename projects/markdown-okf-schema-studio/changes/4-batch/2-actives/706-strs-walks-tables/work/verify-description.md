# CR-706 verification (description pass)

Result: NOT VERIFIED
Head: 451b8963f0f17778fc2f895f6353d834396d202a
Failed: D1 (walk times missing), D2 (one marker correction is wrong), D3 (a time range is wrong).
Wording: 3, at the end.
The code claims C1 to C13 of `verify.md` are not judged again here.

## Failed

D1. NOT VERIFIED, at 451b896: the time of each walk is not in the body. The specification (C12) asks: "The pull request gives the time of `visual-3` before and after, and the time of each walk."
Command: `gh pr view 846 --json body --jq .body | grep -c -E "3317|2583|2425|time of each walk|per walk"` -> 0.
Fix, after the `visual-3` sentence (times of `verify.md` C12, run 52155229422): "Walk times in that job, ms: TABLE-001 S1 3317, S2 1640; 002 S1 1397, S2 1383; 003 S1 1335; 004 S1 1249, S2 1250; 005 S1 2425, S2 1926; 006 S1 1274; 007 S1 1254; 008 S1 2583; the two layout walks 2095 and 1396."

D2. NOT VERIFIED, at 451b896: "Test markers corrected" says "HTML refusal test gains 022 S13 and S17". The diff gives that test S13 only.
Command: `grep -n -A3 -E "TABLE-022#S(13|16|17)$" test/page/modules/listTable.test.ts` -> lines 124-126: S16 and S17 on "a table already in the target form is refused, text that is no table is not recognised"; lines 174-175: S13 alone on "an HTML table with spans, markup or no body cells in a row is refused".
Fix: "HTML refusal test gains 022 S13; the already-in-the-target-form test gains 022 S17".

D3. NOT VERIFIED, at 451b896: "took 262 to 310 s on recent runs of `main`". 262 s is the branch's heavy run, not a run of `main`.
Command: `gh run view <id> --json jobs` for `visual-3` on the runs of `main`: the last six are 310, 270, 303, 263, 294, 295 s (the six of `verify.md` C12); none of the last 21 green runs is 262 s.
Fix: "took 263 to 310 s on recent runs of `main`".

## Passed, at 451b896

- Posted body: `gh pr view 846` equals `pr-body.md` but for a final newline. Head of the PR and of the worktree: 451b896; `git status --porcelain` empty.
- Rendering (`body_html` of the forge): 7 tables, 6 folds, 6 checkboxes, 9 headings, the Mermaid block recognised; no image, no user mention; no user name or home folder in the text.
- 70 scenarios: `python -I verifier/bodycheck.py` (output `verifier/bodycheck.txt`): 70 rows; every named test exists and carries its marker; "written", "marked", "completed", "renamed" match base 5f1d5c26 against head. The one line it prints (013#S1) is a test declared inside a loop: the diff adds its marker at markdownTablePreservation.test.ts line 144, so "marked" holds.
- Markers corrected and later moves: read against the same output and the diff; all match but D2.
- Completed real-window tests (7 rows), the four renames, the host dialog case removed from TABLE-006 S6, the CI matrix and limits, "nothing under `src/`": match the diff.
- Break table: the 12 rows are those of `evidence/c4-breaks.md` of the CR folder; `verify.md` C4 ran four breaks of its own.
- Deliverables counts (`verify.md` C1, C9), measured times and run link (C7), `visual-3` 288 and 262 s (C12), checked boxes (C3, C7, C11; review: `chantier log CR-706`, r3 approved at 66d92d1c, committed as 451b8963; CI: `gh pr checks 846`, heavy run 52155229422 success at 451b896).
- Known gaps: the third one checked in runtimeTableCellEditor.test.ts line 905 (button texts) against TABLE-003 line 92 (accessible names); the two others are in `verify.md`.

## Wording

Wording: Known gaps / folds: "" -> "## Internal references" (heading before the first fold: the project's PR rules put scenario ids in that last section)
Wording: No walk takes a shortcut: "A search of the walk and acceptance files for page messages, test hooks, controller or session calls found none among their steps." -> "`grep -rnE \"postMessage|dispatchMessage|__test|testHook|acquireVsCodeApi|\.controller|Controller\b|session\.|Session\b|executeCommand|__okf|window\.__\"` over the walk and acceptance files found no match." (the specification, C5, asks for the search)
Wording: Later changes to tests and markers: "The two cell layout walks no longer depend on the fonts of the machine." -> "The two cell layout walks do not depend on the fonts of the machine." (the body describes the PR as it is, not its history)
