# CR-707 description pass (PR 849, draft)

Result: NOT VERIFIED
Head: a4506808b4a246ef7186601847dbe1fba80a849b
failed: D1 (marker list states a wrong scenario), D2 (a marker moved to a wrong test, unmentioned)

Judged: the body posted on PR 849, identical to `pr-body.md` (CR and LF ignored), title `test: walk every review use case from start to end`, base `main`.

## Failed

D1. SHA a450680. Internal references, "Markers that named the wrong scenario", bullet 019-023, as posted: "021#S6/S8 on "cost stays bounded" to 021#S7". False.
  `git diff origin/main...HEAD -- test/core/comments/anchoring.test.ts`: the test "T45: the cost stays bounded ..." loses `SwRS-MDOKFSTUDIO-REVIEW-020#S6` and `-020#S8` and gains `-021#S7`. 021#S6 was added to another test ("two fuzzy matches far apart").
  Fix, description only: "020#S6/S8 on "cost stays bounded" to 021#S7".

D2. SHA a450680. `test/page/modules/commentCompose.test.ts`: the new tests were inserted between `// @tests_req SwRS-MDOKFSTUDIO-TRUST-016#S7` and its test.
  Base: line 439 marks `a comment save waits 15 seconds for the host's answer`. Head: line 454 marks `the box is a dialog with the quote and an empty text area; Cancel closes it and sends nothing` (no timeout checked), and `a comment save waits 15 seconds ...` (line 496) has no marker.
  The body says wrong markers were corrected and does not mention this move. TRUST-016#S7 is still marked in `commentThreads.test.ts` and `commentWrite.test.ts`.
  Fix, code (a new commit): move the marker line down to the 15 seconds test. The full pass did not see it.

## Proven in this pass, at a450680

- Walks fail when broken, the rows the full pass had not broken: `verifier/breaks2.log` (`python -I verifier/breaks2.py <export of the head> ...`): 001 S1, 002 S2, 004 S1, 004 S2, 005 S1, 007 S1 (contents swapped; removed words not marked), each exit 1, fail 1. `verifier/breaks3.log`: 007 S1 with the two columns swapped fails on "the last commit is left, the current text right". The other 8 bench walks: `verifier/breaks.log` of the full pass.
- `just requirements-update` in the worktree: exit 0, `git status --short` empty (`verifier/requirements-update.log`).
- Search of `test/walks/review.test.ts` with the body's exact pattern: no hit.
- CI figures, `gh run view`: run 52164199037 at 1b84627 (visual-3 303 s, static-unit 358, static-windows-unit 475); heavy run 52194850498 at 182c7be, success (325, 332, 376; acceptance jobs 116, 100, 99, 75 s, test steps 71, 70, 62, 40); PR run 52194763016 at 182c7be (visual-3 284); PR run 52200303842 at a450680 (335, 279, 356). Walk times match C14.
- `gh pr checks 849` at a450680: all pass or skipped. Last commit: `.github/workflows/ci.yml` only.
- Review box: `chantier log CR-707`: approved at 89d5c90, 182c7be and a450680.
- Markers list against a per-test count of base and head markers (`scratch/markers.py`): no other wrong statement found.
- Requirements: only 019 (S9) and 046 (S1) change a scenario; the other SwRS diffs are verification notes and file lists. Changelog: two `fix` lines.
- Human decisions: third bullet rests on the owner's standing rule of 2026-12-27 (`3-done/703-strs-walks-workspace/02-answers.md`); the first two on walks-review-Q2 and walks-workspace-Q2.
- Known gaps match the full pass; no UNVERIFIED claim; no `issue:` line. The body carries no image.

## Wording

Wording: Changes: "`test/walks/review.test.ts`; the walk bench gains undo and save" -> "`test/walks/review.test.ts`: the new walks. The walk bench gains undo and save"
Wording: Test plan: "Review at 182c7be (carried from 89d5c90), and of the CI limits" -> "Review at 182c7be (carried from 89d5c90 over a clean rebase), and of the CI limits at a450680"
Wording: Internal references: "On `main` before" -> "On `main` at 1b84627"
