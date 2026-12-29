# CR-709 verification
VERIFIED
Head: 191779a85b526efd5d05863be699ba92ea5da4e8
open: none
Passed: C1 to C11 (C11 as amended), the eight product fixes. Delta pass on the stack restack with conflicts.

## Restack pass at 191779a

- `git rev-parse HEAD` = 191779a85b526efd5d05863be699ba92ea5da4e8, `git status --porcelain` empty, PR 871 `headRefOid` equal, `baseRefOid` 5eb9a89dacbbced4ddcb2c5cb07a79a984af1fbd, `mergeable` MERGEABLE. No tracked file changed by this pass, no test run.
- `git range-diff c83b861..5d02648 5eb9a89..191779a`: commits 1 to 7 and 10 are identical (`=`); 8, 9 and 11 differ by conflict resolution in `package.json`, `test/build/test_workflows.py`, `requirements/tiers/log.md` and SwRS EDIT-049.
- `work/verifier/restack.py` (added and removed lines of the whole patch, old against new): 326 files both times, none only on one side. The lines differ in `package.json` and `test_workflows.py` only: the merged Chromium test lists. On both bases the CR adds `blockEditorInChromium` and `rawCopyChromeInChromium` and removes no name, so the base's `findBarReadsInChromium` is kept. No conflict marker in the tree.
- `git diff 5eb9a89 191779a -- log.md EDIT-049.md`: the CR's log entry and requirement lines sit beside the entries of the base (CR-730), which are unchanged.
- The new base adds four commits (CR-730, CR-725: blank-line placement, find bar, wiki link search, their tests).

C1 PASS at 191779a. `uv run --no-sync --group requirements okfreq trace requirements --json` (`work/scratch/trace-191779a.json`), then `work/verifier/restack_trace.py`: "swrs 141 scenarios 746 unmarked []", "markers naming no scenario []". The one scenario more than at 5d02648 is EDIT-049 S9, from the base, and it is marked. The script's "declared/body mismatch" for EDIT-082 is its own artifact: the description holds `---`, which cuts its front matter split; the file declares S1 to S3 and the CR does not touch it.

C2 PASS at 191779a. Same script on the posted table comment 8165824930, fetched in this pass (work/scratch/comment-191779a.md): "table rows 206", "rows whose tests differ from the markers 0".

C3 PASS. carried from 5d02648: the CR's added and removed lines in tests, sources and requirements are the same.

C4 PASS. carried from 5d02648: the CR's patch in `src/` and `test/` is the same, apart from the test list; the base's changes under it pass in CI.

C5 PASS. carried from 5d02648: the CR's marker changes are the same; the comment was not part of the restack.

C6 PASS. carried from 5d02648: the CR removes and adds the same lines, so no assertion changed in the restack.

C7 PASS. carried from 5d02648: the CR removes no scenario; no marker names a missing one (C1).

C8 PASS at 191779a. `out/verifier/delta/paths.py`: "files 142 distinct test paths named 263 missing []". The merged Method lines of EDIT-049 checked against the test titles and markers of `test/page/runtimeBlankLinesContainers.test.ts` (containers, cases that show nothing, page and front matter scans at lines 580-660) agree. The other notes are carried from 5d02648.

C9 PASS at 191779a. Driver note "before first push at 4e2742f: just check: pass"; the static jobs of PR 871, requirements lint and markers included, pass at 191779a. `scripts/marker-baseline.json`: the same one line. Not rerun here.

C10 PASS at 191779a. `gh pr checks 871`: every job that ran passes (checks, embed, equality 1-4, report, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope), run 52433141829. The jobs that run only on `main` or on a release are skipped. No heavy run is owed: the CR's `test/integration/` difference is the same comment lines.

C11 PASS, as amended. carried from 5d02648: the CR's difference with its base is the same in `src/`, `.github/`, StRS and SwRS.

Eight product fixes: carried from 5d02648: same source and test lines; their tests pass in CI at 191779a.

The PR's description was not judged in this pass.

## Delta pass at 5d02648

- `git rev-parse HEAD` = 5d026487020fb6c84733664c75006071efc8cb09, `git status --porcelain` empty, PR 871 `headRefOid` equal. No tracked file changed by this pass.
- `git log b02a524..5d02648`: one commit, "docs(requirements): say which editing cases are now tested". `git diff --stat`: 25 files, 32+/32-: `requirements/tiers/log.md` and the notes of editing SwRS 002, 004, 006, 009, 010, 011, 013, 016, 017, 018, 020, 022, 025, 029, 032, 033, 036, 043, 072, 078, 090, 102, 109, 119. No file under `src/` or `test/`, so the other claims are carried.
- Targeted reads and searches only (memory is low): no test run, no `just check`.

Earlier C1 PASS. carried from b02a524: the only commit since changes requirement notes and the requirements log.

Earlier C2 PASS at 5d02648. `work/verifier/table_check.py` rerun on the edited scenario table comment (head export of b02a524, whose tests are those of 5d02648): 206 rows, none missing, none extra, no row whose tests differ from the markers; marked 66, completed 67, written 73, which is the line now under the title.

Earlier C3 PASS. carried from b02a524: the only commit since changes requirement notes and the requirements log.

Earlier C4 PASS. carried from b02a524: the only commit since changes requirement notes and the requirements log.

Earlier C5 PASS at 5d02648 (re-check after the marker comment was edited, 2026-12-29T02:15:12Z; head unchanged).
- First half: the comment "Existing editing markers read and corrected" (https://github.com/gsemet/markdown-okf-schema-studio/pull/871#issuecomment-8170241724) gives "Markers read: 2185 editing `@tests_req` marker lines in 225 test files" (the count at the start of the reading, `work/coder/r2.md`; `main` has 1877 lines in 222 files by `git grep -c`, and the comment says which count it gives) and the list of corrections.
- The edit only appends a table of the twelve section 3 corrections this pass had found missing (`diff` of the comment before and after). Each of the twelve rows compared with the markers of its test on c83b8613 and 5d02648 (`out/verifier/delta/s3b.py`): all twelve agree.
- Earlier in this pass: 24 rows of the rest of the list, drawn at random (seed 5026), agree with the tree; the other section 3 repairs are in this comment or in the "How" column of the scenario table (007, 093, 104, 108, 112, 113, 114, 116 S8, 120, 123).
- Remark, not a failed claim: the T31 figure test of `test/page/modules/editActions.test.ts` went from 104 S2, S7 to S1. The line "104 : S1/S2 markers swapped; ... carried S7 ..." covers it by requirement but does not name that test.
- The 20 other markers (second half of C5): carried from b02a524: the only commit since changes requirement notes and the requirements log; all 20 named the scenario their test checks.

Earlier C6 PASS. carried from b02a524: the only commit since changes requirement notes and the requirements log.

Earlier C7 PASS. carried from b02a524: the only commit since changes requirement notes and the requirements log; the diff of the SwRS files touches verification notes only.

Earlier C8 PASS at 5d02648.
- Named files: `out/verifier/delta/paths.py` on the 142 editing SwRS files: 262 distinct test paths named, none missing.
- The corrected notes of the 24 SwRS above read against the tests they name: they agree.
- Stale notes: searched the editing SwRS for "untested", "not tested", "not asserted", "no test", "no assertion", "does not assert", "no unit test", "has no ... test" and like wording. The notes that remain (001, 005, 013 (three), 016, 032, 033, 043, 056, 078, 102) name cases for which no test was found.
- Remark, not a failed claim: EDIT-033 line 146 ends "no test holds a pending block edit in it" (`settleHostEdits`). `test/integration/previewHistory.test.ts` lines 137-157 sends a final block save and Back without waiting between them, so that step may hold a pending edit there; whether it does depends on timing and was not run here. `test/session/blockReq.requirements.test.ts` S7 also runs the step, with a stand-in pending save, beside the link test the note names.

Earlier C9 PASS. carried from b02a524: the only commit since changes requirement notes and the requirements log; requirements lint is part of the static jobs, green at 5d02648.

Earlier C10 PASS at 5d02648. `gh pr checks 871`: every job that ran passes (checks, embed, equality 1-4, report, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope); the jobs that run only on `main` or on a release are skipped.

Earlier C11 PASS, as amended. carried from b02a524: the only commit since changes requirement notes and the requirements log.

Eight product fixes: carried from b02a524: the only commit since changes requirement notes and the requirements log.

Six earlier Wording lines, all applied: (1) body "one user-facing line per fix"; (2) scenario comment, row EDIT-112 S5 filled and the counts line added; (3) Changes bullet; (4) Test plan review line, which the Driver's notes "r4 approved at 4e2742f, committed as b02a524" and "r5 inspector approved at b02a524" support; (5) Autonomous decisions; (6) `requirements/tiers/log.md` says 206. No image, username or home folder in the body or the two comments (pattern search). No security finding.

## Earlier pass at b02a524: scope

- Head judged for every claim: b02a524535beb1e8f9ddc05266810820af9e11c4 (worktree clean, PR 871 `headRefOid` equal). Base: origin/main c83b8613fa95ea9d98b5671aff1dfc8179dbcc00.
- Gates: `handoff CR-709` shows no long gate in chantier.yaml. Driver notes: "before first push at 4e2742f: just check: pass" and "CI: gh pr checks 871 at b02a524: all run jobs pass". The last gate log (prepush-check.log, FAILED release-tests) is the earlier Windows temp PermissionError flake noted at be19068.
- Targeted tests only, on a scratch export of both commits under `out/verifier/` (ignored by git). No tracked file of the worktree was changed. Evidence: `work/verifier/evidence/`.

## Earlier pass at b02a524: claims

Earlier C1 PASS. `okfreq trace requirements --json` on both exports, then `work/verifier/count.py`: head "swrs 141 scenarios 745 unmarked 0"; base "scenarios 745 unmarked 206 swrs with unmarked 96". No editing scenario lacks a marked test.

Earlier C2 PASS. `work/verifier/table_check.py` on the posted comment: 206 rows, 206 scenarios unmarked on base, none missing, none extra, no row whose tests differ from the markers. By "How": marked 65, completed 67, written 73, one row empty (EDIT-112 S5, a marker moved by section 3; Wording 2). Removed 0.

Earlier C3 PASS. 37 scenarios read with their marked tests, every state, outcome and row present: blocks 004 S4, 008 S11, 009 S5, 011 S6, 013 S7, 015 S2, 025 S3, 028 S3, 031 S1, 032 S7, 034 S2, 039 S2; raw copy 057 S2, 059 S2, 060 S2, 064 S1, 069 S3; palette and pickers 072 S8, 086 S4, 090 S5, 100 S3, 101 S3, 105 S9, 108 S6; paste 111 S2, 112 S4, 113 S2, 114 S3; slash 115 S3, 116 S6, 118 S7, 121 S4; other keys 122 S4, 123 S4, 129 S8, 131 S4, 132 S2. Note: the "no shortcut in the tooltip" part of EDIT-123 S4 is asserted only by an unmarked test (test/page/runtimeEditPalette.test.ts:110).

Earlier C4 PASS. `work/verifier/evidence/breaks.js`, log `c4-breaks.log`: 17 temporary breaks named by the PR comment, one at a time, targeted tests, each restored ("src-restored"). Each gives at least one named failure: 024 S4 "the block has the focus"; 027 S6 "1 !== 2"; 025 S5 "its own key"; 027 S8 the frontmatter span; 033 S8 "0 !== 1"; 042 S3 "true !== false"; 030 S6 blank clipboard; 001 S3 "no longer in the source"; 104 S4 the longest fence; 113 no default alt, and rowspan ignored; 116 S6 "'false' !== 'true'"; 119 S4 "<img src=x>"; 129 S8 whole marker run, and "sub over a backtick"; 086 S4 "0 !== 1"; 112 S2 the error message. No written or completed row of the comment lacks a break.

Earlier C5 FAIL.
- Missing: the criterion asks the pull request for "the number of existing markers read" and each correction. Neither the body nor the one comment (27902 characters, read with `gh pr view 871`) has them; the body says only "Markers that named another scenario are moved."
- The data exists: `work/coder/r2.md` ("2185 markers, 225 files", tables "Corrections (old -> new, file)"). Fix: post the number and the list, updated for rounds 3 and 4, as a PR comment.
- Second half holds. Section 3 repairs are in the head (`c5-section3.log`); pageToHost also keeps 042 S1 on two of the tests. 20 other markers, drawn with a fixed seed (`pick.py`; one StRS draw replaced by EDIT-051 S5), name what their test checks: 049 S2, 046 S2, 015 S8, 030 S2, 021 S3, 136 S1, 072 S1, 009 S2, 001 S7 (two files), 085 S4, 067 S3, 009 S6 (two files), 048 S4, 064 S2, 011 S6, 075 S1, 109 S1, 051 S5. Note: test/page/modules/dropFiles.test.ts:8 (075 S1) checks only that the drag is recognised and its addresses read; other S1 tests check the link.

Earlier C6 PASS. `asserts.py` (every assert and expect call of test/ on base, whitespace-free, against head): base 31977, head 33554, 7 base calls not found as written, no other. Six are in "inside a web application the editing keys of a text box apply at once" (test/page/hostHandBack.test.ts), now a loop over Linux and macOS with `[primary]` for `ctrlKey` and one more redo key; each check remains for the base case. The seventh is `assert.equal(saves.length, 1)` of "CR 025: pagehide saves the typed text of an open table cell", which now carries the message `hide`. Base tests whose title is gone (CR 119 table keys, CR245 Escape, P11 Alert chord, the code-block line marker, Delete and Backspace) were found again with their assertions. No assertion is lost; these seven lines were edited in place, not moved.

Earlier C7 PASS. count.py: "scenarios removed [] added []".

Earlier C8 FAIL. No SwRS names a test file that does not exist. These notes (`requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-NNN.md:line`) are false at this head:
1. 002:117 "the tooltip is not asserted by a test": test/page/runtimeEditModeScenarios.test.ts about lines 21-30 (S1, S2).
2. 002:117 order of previewEditModeChanged and the final save "not asserted": same file, about line 44 (S3).
3. 004:100 "included-block skip and the toggle-button focus rows are untested": test/page/runtimeBlockSelection.test.ts:734-741, runtimeBlockSelectionScenarios.test.ts:163-189.
4. 011:128 "Done and Ctrl+Enter on an unchanged existing block are untested": test/page/blockReq.requirements.test.ts:561.
5. 013:145 "checkbox failure, label rename failure and label rename undo cases are untested": test/session/radioChoice.test.ts:211 "the host refuses a checkbox toggle ... VS Code cannot apply", and test/session/renderReq.labelRename.requirements.test.ts:89 "a label rename is its own undo step; a refused or rejected edit...".
6. 013:141 "failure answers of the finish handler are untested": test/session/reviewReqThreads.requirements.test.ts:187 "a thread reply or delete is its own undo step; a refused or rejected edit is answered with its reason".
7. 025:121 mousedown paragraph, control, properties, editor and insert point rows "untested": test/page/runtimeBlockSelectionScenarios.test.ts about lines 280-300 (S8).
8. 032:141 no open block editor, and no open field editor, on a patch "untested": test/page/fmtableReqFrontmatter.requirements.test.ts:429-450 (S6, S7).
9. 036:107 "the CR row is untested": test/page/runtimeBlockEditorLineEndings.test.ts:182 loops LF, CR LF, CR and none.
10. 072:174 same-mode case "not tested": test/page/runtimeEditPalette.test.ts about line 508, "choosing the same mode again posts nothing".
11. 078:130 colour picker and heading list mouse press and typing "not tested": test/page/runtimePalettePopovers.test.ts:51-65.
12. 090:103 unbalanced parentheses "no test covers it": test/page/modules/linkEditActions.test.ts:135-142 (S3).
13. 102:99 "no test opens the real dialog or reads its options": test/session/paletteReq.requirements.test.ts:378-379 asserts the dialog options.
14. 109:87 failed-dialog answer "not tested": paletteReq.requirements.test.ts about lines 551-575 (S3).

Fix: correct these notes, search the 140 editing SwRS again for "untested", "not tested", "not asserted" and "no test", then `just requirements-update`. The list is what this pass confirmed, not proof that no other note is stale.

Earlier C9 PASS. From the Driver note "before first push at 4e2742f: just check: pass" and the static jobs of the PR CI green at b02a524 (the round 4 commits came after that local run; it was not run again). `git diff --stat` of scripts/marker-baseline.json: one line, blockMove 5 to 4 (shrinks). Not rerun here.

Earlier C10 PASS. `gh pr checks 871` at b02a524: every job that ran passes (checks, embed, equality 1-4, report, security, static, static-unit, static-windows, static-windows-unit, visual, visual-2, visual-3, visual-4, viewer-graph, visual-scope). The `test/integration/` difference (23 files) is comment lines only, so no heavy run is owed; none exists on the branch (`gh run list --event workflow_dispatch`: empty).

Earlier C11 PASS, as amended by the two owner rules of 2026-12-27 named in the Verifier prompt (product bugs fixed here with a test; contradicting rows corrected with a log entry). No difference under requirements/tiers/strs or .github. `reworded.py`: 21 SwRS have a changed scenario, all named in the 2026-12-28 log entry; no requirement statement changed. src/ holds 11 files, for the eight fixes.

## The eight product fixes

PASS, each fails on origin/main's src and passes at the head.
- Head, the 10 fix test files: "tests 218 pass 218 fail 0".
- Base src with head tests: "pass 207 fail 11" (backtick; three rich-paste blank-line tests; "T37: the move chord is consumed when nothing can move", 'a table cell'; two code-line marker and two blank-run directive tests; lone CR alert; old-side card copy).
- runtimeBlockSelectionScenarios and runtimeStructuralNavigation on base: 38 of 40, failing the unanswered move and the included block.
- Copy fix in Chromium, rawCopyChromeInChromium on base: 1 fail ("inside, across the bold word", 'uick brown fo' for 'uick **brown** fo'); at head 2 of 2.

Logs: `work/verifier/evidence/fix-head.log`, `fix-base.log`, `fix-base2.log`, `copy-base.log`, `copy-head.log`.

No security finding.

## Wording

For the description check; none of these decides this verdict.

Wording: Test plan: "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "Changelog: one user-facing line per fix under `## Unreleased` in `CHANGELOG.md`"
Wording: PR comment, table row EDIT-112 S5: "| core/protocol/pageToHost |  |  |" -> "| core/protocol/pageToHost | marked (section 3 repair, moved from S3) | existing test |", and add under the title "Marked 66, completed 67, written 73, removed 0: 206."
Wording: Changes: "One commit per bug fix, then one commit with the tests and the requirement rows." -> "One commit per bug fix, and one commit with the tests and requirement rows; the copy fix and the changelog come after it."
Wording: Test plan: "Review: approved, committed as `b02a524`" -> keep only with a Driver's note saying so: the log has "r4 inspector approved at 4e2742f", on the then uncommitted round 4 changes, and no "committed as b02a524".
Wording: Autonomous decisions: "Tests and requirement rows are in one commit, not one per part of the work." -> add "; the copy fix carries its own tests and notes."
Wording: requirements/tiers/log.md, 2026-12-28: "207 scenarios of the editing scope had no test" -> "206 scenarios of the editing scope had no test" (recount on origin/main c83b8613).
