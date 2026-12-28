# CR-707 description pass 3 (PR 849, draft)

Result: VERIFIED
Head: 3c92ed25b0002eb9a23b8cadeabd6ad04010685b
open: none

Judged: the body posted on PR 849 (`gh pr view 849`), identical to `pr-body.md` (CR ignored; copy kept `scratch/pr-body.checked-3.md`), title unchanged, base `main`. Scope: D3 of pass 2 and the three wording edits (`git diff --no-index` from `scratch/pr-body.checked-2.md`: four lines changed, nothing else). The rest is carried from pass 2 at the same head.

## Proof, at 3c92ed2

- D3 fixed: the bullet reads "changeBarTooltipStyles 041#S3 to the tooltip test; 041#S2 and 042#S2 removed (keeps S1)". `grep -n "@tests_req" test/core/preview/changeBarTooltipStyles.test.ts`: 040#S3 and 041#S3 (lines 6, 7), 041#S1 and 042#S1 (lines 23, 24); no S2.
- 013#S9 "(+1 more)": `grep -rn "REVIEW-013#S9\b" test`: pageToHost.test.ts:285 and documentComments.requirements.test.ts:623, two markers.
- Test plan line names 019 S9, 009 S8, 013 S9, 041 S3, 046 S1, as the delta proven in pass 2.
- "Changes" bullet on the over-long comment: posted as asked, facts unchanged; one comma missing (below).
- `gh pr checks 849`: all pass or skipping. No image in the body.

## Wording

Wording: Changes: "is dropped with no message an empty one" -> "is dropped with no message, an empty one"
