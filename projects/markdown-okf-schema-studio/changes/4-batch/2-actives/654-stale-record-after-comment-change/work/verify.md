# CR-654 verify
Result: VERIFIED (outcome "not reproduced", tests only, src clean, PR body judged)
Head: ac904d2f37c8cd51d6f48c5c05e7f1a8efd7cca3
Failed: none
UNVERIFIED: none (heavy run 51004588026 finished `success` at this head while I worked; it was in progress when I started)
Wording: 5, in this file (section "PR body wording")
open: none
Evidence folder: C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/654-stale-record-after-comment-change/evidence/ (reproduction.md, verifier-*.txt)
Background tasks: mine (two host background commands) all completed; none left running.

## 1. Reproduction record (spec 6.1) at ac904d2f
Command: `STUDIO_REAL_INPUT_SCENARIO=stale-record-after-thread-change npm run test:integration -- --trusted-only` in the worktree (a real VS Code window opened on this host), EXIT=0. Output: evidence/verifier-green-integration.txt. Six sequences (1, 2, 3, 4a, 4b, 4c), paths delta, full, full, delta, full, full, 480 / 513 elements, each "equal to a loaded page". Record with the path table: evidence/reproduction.md. Source read: test/integration/staleRecordAfterThreadChange.test.ts (`SEQUENCES`, `play`): comment through the real host, path read from the page's `message` events, `threadChangeFallbacks` 0, no new frame document, then a reopened preview compared on every line/block/tab attribute. Spec 4.2 items: test in review-annotations (test/shared/e2eGroups.ts row), `@tests_req SwRS-MDOKFSTUDIO-WORK-015#S16`, two Chromium cases with `path` fixed (whole content, in-place deletion), no src change, no changelog line (diff touches none): met.

## 2. Deliberate defect (spec 6.2) at ac904d2f plus the temporary edit, reverted
Defect 1 (`recorded.position = renumberedPosition(recorded.position, [])` in `followThreadChange`, src/page/modules/contentMorph.ts), after `npm run compile`, `npm run bundle`, `npm run bundle:web-host`:
- `node scripts/node-test.mjs commentthen out/test/host-web/commentThenEditInChromium.test.js`: 5 tests, pass 2, fail 3, EXIT=1 (including "an edit of the first and the last chunk brings the blocks back, whole"). Output: evidence/verifier-defect-chromium.txt.
- Integration: red at sequence 1, "'483' !== '477'", EXIT=1. Output: evidence/verifier-defect-integration.txt.
Defect 2 (positions renumbered for positive shifts only): Chromium pass 4, fail 1, the in-place deletion case, EXIT=1. Output: evidence/verifier-defect2-chromium.txt.
Note: my first defect run was green because out/embed/host was stale; I rebuilt both bundles and the defect then went red. A run without the rebuild proves nothing.
Revert: after each defect `git diff --stat -- src` and `git status --short` printed nothing; final check below.

## 3. Chromium files (spec 6.4) at ac904d2f, bundles rebuilt from the clean src
- commentThenEditInChromium: 5 of 5 pass, EXIT=0 (evidence/verifier-green-chromium.txt); 10 runs in a row, each EXIT=0, pass 5, fail 0 (evidence/verifier-chromium-10-runs.txt).
- host-web editEqualityInChromium: tests 149, pass 125, fail 0, todo 24, EXIT=0 (evidence/verifier-editequality-hostweb.txt). The 24 todo are known divergences marked todo in the file, not failures.
- page editEqualityInChromium: tests 207, pass 207, fail 0, todo 0, EXIT=0 (evidence/verifier-editequality-page.txt).

## 4. PR body (as posted, equal to work/pr-body.md) against the diff
PR 763 is a draft, title "test: check a block's line after a comment change in the real Studio", headRefOid ac904d2f. Claims checked against `git diff origin/main...HEAD` (9 files: test/integration/staleRecordAfterThreadChange.test.ts new, trusted-suite.ts, test/shared/trustedParts.ts, e2eGroups.ts, test/build/trustedParts.test.ts, test/site/e2eGroups.test.ts, commentThenEditInChromium.test.ts, WORK-015 S16 row and notes, requirements/tiers/log.md): src/ unchanged (`git diff --stat -- src` empty), no changelog, sequence table (1, 2, 3, 4a, 4b, 4c and their paths) equals my run, "tests fail when the renumbering is skipped (two deliberate defects)" proven in section 2, Chromium cases and autonomous decisions match the test source, S16 second row widened as stated. Gates: forge check list at the head (`gh pr checks 763`): static, static-windows, security, embed, viewer-graph, visual 1-4, report all pass (static runs `just check` and `just requirements-lint`, per justfile `ci-static`); heavy run https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/51004588026 (headSha ac904d2f, workflow_dispatch): conclusion success, integration (1), (2), (3), perf, stress (1), (2), acceptance all success; the log of integration (1) at 2026-12-22T08:00:47Z shows the six sequences "equal to a loaded page". The Review and Verified boxes are unchecked, consistent with `$CHANTIER log` (an approved pass at e4516b2a, committed as ac904d2f, no verdict yet).
No `before first push` note and no long gate at the head: not mine to run (none named by the rules).
No image in the PR or in my evidence: the look does not apply.

### PR body wording
- Wording: Known gaps: "**UNVERIFIED:** the new integration test passing in the heavy CI jobs (it runs only there); it passed in a local real window." -> "The new integration test runs in the heavy CI jobs only; it passed there at `ac904d2` (run 51004588026) and in a local real window."
- Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code): the new tests are red with a defect in the renumbering of the records" -> "- [x] New or changed tests (they fail on the previous code): the new tests are red with a defect in the renumbering of the records" (proof: section 2).
- Wording: Test plan: "- [ ] Evidence: pending (provisional body)" -> "- [x] Evidence: reproduction record, deliberate-defect outputs and green runs in the change's `evidence/` folder".
- Wording: Test plan: "Local gates at `ac904d2`: `just check` (every step passed), the Chromium case file 10 runs in a row green, ..." -> "At `ac904d2`: `just check` passes in the CI jobs `static` and `static-windows`, the Chromium case file passes 10 runs in a row, ..." (no local record of `just check` at this head; the coder's run was before the round 2 edits).
- Wording: Details, Changes: "`test/host-web/commentThenEditInChromium.test.ts`: the path can be pinned to `full`, two cases added." -> "`test/host-web/commentThenEditInChromium.test.ts`: the path can be pinned to `full`, two cases added, and the comparison with a loaded Studio reads both sides again on each attempt (the thread marks are decorated after a load)."

## 5. Final state
`git diff --stat -- src`, `git status --short` in the worktree at the end: both empty (output printed in the last run of the session). HEAD ac904d2f37c8cd51d6f48c5c05e7f1a8efd7cca3.
