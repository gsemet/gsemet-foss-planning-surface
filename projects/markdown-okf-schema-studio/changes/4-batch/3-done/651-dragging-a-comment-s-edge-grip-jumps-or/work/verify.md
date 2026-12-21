# Verify CR-651
Result: VERIFIED with two claims UNVERIFIED (below), neither able to change the verdict alone.
Head: c1d2f6f34dab9796b7090b8aedc6bb7fb980cfe7
UNVERIFIED: "Failing before the fix" (spec item 2, new test fails on text cases at 66d7ea18): not run, local environment cannot render pages.
UNVERIFIED: "Real window before/after recording" (spec items 1 and 5): none exists; the repo has no frame recording facility and none was made.
UNVERIFIED: "24-move counts before/after" (spec item 6): taken from work/coder/r1.md only, not re-measured.
open: none other. Wording: 1, below.

## 1. New test passes at head: PASS by CI, not locally (c1d2f6f3)
Local: fresh detached worktree of c1d2f6f, `npm ci --ignore-scripts`, `tsc -p .`, `node --test out/test/page/textGripDragSmoothInChromium.test.js`: both tests fail with `RenderError: Cannot find module ...markdown-it\lib\common\utils.js imported from markdown-it-dollarmath\dist\index.js`. The lock pins markdown-it 14.3.3, whose lib/common has only utils.mjs. Same error in the Driver's worktree. Environment fault, not a test result; the worktree was removed.
CI: `gh run view 50836888595` (pull_request, headSha c1d2f6f34dab9796b7090b8aedc6bb7fb980cfe7): job static, log `check: unit passed (273.7 s)`; the unit glob `out/test/{...,page,...}/**/*.test.js` (package.json test:unit) includes the new test. All jobs success (static, static-windows, security, embed, visual x4, viewer-graph, checks, report).
Heavy dispatch run 50836927859 (workflow_dispatch, same head): integration (1)(2)(3), acceptance, perf, stress (1)(2) success. I did not open the per-scenario lines of `comment-text-retarget` / `comment-retarget`; relied on the job conclusion.

## 2. Shipped stylesheet rule (item 7): PASS
`git grep -n` at c1d2f6f3 in src/core/preview/styles/reviewCommentStyles.ts lines 314-318: `html[data-okf-comment-text-dragging] span[data-okf-comment-text-grip] { pointer-events: none; }`, preceded by `@implements_req SwRS-MDOKFSTUDIO-REVIEW-082`. The attribute is the one set in src/page/modules/textRetarget.ts (DRAGGING const).

## 3. Existing grip tests unchanged (item 3/4): PASS
`git diff origin/main...HEAD --name-only -- test`: test/core/preview/commentStyles.test.ts and test/page/textGripDragSmoothInChromium.test.ts only. The first changes only the pinned byte size (35104 to 35407) and digest. No integration or grip test touched.

## 4. Requirements: PASS
SwRS-MDOKFSTUDIO-REVIEW-082 has scenario S9 (title and body) and the new files in implemented_in/tested_in; REVIEW-061 lists the new test; requirements/tiers/log.md has the 2026-12-21 entry. Markers in the new test: `@tests_req SwRS-MDOKFSTUDIO-REVIEW-082#S9` (line 117), `@tests_req SwRS-MDOKFSTUDIO-REVIEW-061#S2` (line 134). CHANGELOG has the line under Unreleased. requirements-lint ran in the CI static job (passed).

## 5. PR body vs diff (as posted, head c1d2f6f3)
Renders; Changes and Deliverables match the diff (rule, test, pin, S9, 061 list, log, changelog); textRetarget.ts is indeed unchanged. The UNVERIFIED real-window gap is declared in Known gaps; counts are the coder's, not re-measured (see head block). The claim that the text cases fail before the fix is unproven here.
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (CI is green at the head, runs above).
