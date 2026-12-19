# Fix the frame coordinates of the comment-text-retarget drag test

## Goal

The heavy integration scenario `real-input/comment-text-retarget` (CI job `integration (2)`) has been
red at every push to `main` since 7fa2f0ca ("feat(render): drag the start or end of a comment on
text"; first red push 7eb5b696, 2026-12-18 15:12Z; last green 6216f60f). It blocks the heavy run of
release 1.18.0 (CR-640, PR #752). Make it green again with the smallest test-only change, after
confirming that the test is wrong and the product is right. One PR on `main`; the chain
#750 ← #751 ← #752 is then rebased on it.

## Diagnosis to confirm first

The diagnosis of CR-640's Driver (`changes/4-batch/2-actives/640-release-1-18-0/work/diagnosis.md`
in the planning surface) says the test is wrong:

- In `scenarioCommentTextRetarget` (`test/integration/realInput/codeRetarget.ts`, lines 153-171), the
  drag target after "epsilon" comes from `frame.evaluate(... range.getBoundingClientRect())`: these
  are coordinates in the webview frame's viewport.
- It is given to `page.mouse.move`, which takes page (workbench window) coordinates. The grip, read
  by `locator.boundingBox()`, is already in page coordinates.
- The side preview sits at about x 724, y 68 in the window, so the pointer leaves the preview to the
  left; the page reads it as "before the block", the highlight shrinks to "b", and the test times
  out on "the highlight to follow the pointer".
- A local probe that shifted the target by the frame offset passed in about 2 s.

The coder reproduces the red run before changing anything, then confirms with the fix. If the
scenario still fails once the target is in page coordinates, and the failure shows the product does
not do what SwRS-MDOKFSTUDIO-REVIEW-082#S1 or REVIEW-083#S1 states, stop: change nothing in `src/`,
write the diagnosis in the CR's `work/` and report it to the Chief of Staff (02-answers).

## What changes

Only `test/integration/realInput/codeRetarget.ts`, function `scenarioCommentTextRetarget`:

- The drag target is converted to page coordinates before `page.mouse.move(target.x, target.y,
  { steps: 12 })`. The way to do it is the one the probe proved: in the same `frame.evaluate`, also
  return the in-frame rect (left, top) of the end grip `[data-okf-comment-text-grip="end"]`, and move
  the pointer to `target.x + (grip.x - gripLeft)`, `target.y + (grip.y - gripTop)`, where `grip` is the
  page box already read by `boundingBox()`. Measuring the same element both ways gives the frame's
  offset, nested webview iframes included.
- The comment above the target computation says the coordinates are converted from the frame to the
  page, and why (the grip's box is in page coordinates, the range's in frame coordinates).
- Nothing else changes: the document, the hover, the press on the grip, the assertions, the expected
  `moved` text, the undo, and the `@tests_req SwRS-MDOKFSTUDIO-REVIEW-082#S1` and
  `@tests_req SwRS-MDOKFSTUDIO-REVIEW-083#S1` markers stay as they are.

No change to `src/`, to another test, to `test/integration/realInput/run.ts`,
`test/shared/realInputNames.ts`, the CI workflows or the justfile.

## Decisions (02-answers.md)

- Test-only change; if the product is wrong, stop at the diagnosis and report.
- Proof: a heavy run on the CR's branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`), with
  `integration (2)` green.
- Requirements: the test keeps its `@tests_req` markers; no SwRS text changes. No dated entry in
  `requirements/tiers/log.md` (not a substantive requirements change).
- CHANGELOG: no line (no user-visible change).
- Rounds: the default number.

## Out of scope

- Any change to the grip drag of comments on text (`src/page/modules/gripDrag.ts`,
  `src/page/modules/commentPlan.ts`) or any other product code.
- The code-block scenario `scenarioCommentRetarget` in the same file (it uses `boundingBox()` and is
  green).
- Making the real VS Code jobs run on pull requests, or any other CI change that would have caught
  this earlier.
- A shared harness helper for frame-to-page coordinates.
- The other heavy jobs (green at 19f3293).

## Commit and PR

- One commit, type and scope per `.agents/guidelines/git-commit-message.guidelines.md` and
  `.agents/guidelines/git-commit-allowed-scopes.md`: type `test`, no scope (scopes are for `fix` and
  `feat` only), for example "test: give the comment text drag a target in page coordinates".
- PR on `main`, body per `.agents/guidelines/pull-request.guidelines.md`: the cause (frame vs page
  coordinates), the first red push, and the heavy run's link as proof. Draft until the heavy run is
  green.

## Evidence

1. Before the fix, local, in a real VS Code window, after `npm run compile && npm run bundle`:
   `STUDIO_VSCODE_EXECUTABLE=<Code.exe> STUDIO_REAL_INPUT_SCENARIO=comment-text-retarget node out/test/integration/run-tests.js --trusted-only`
   fails with "Timed out waiting for the highlight to follow the pointer." (the diagnosis confirmed).
2. After the fix, the same command prints `passed: real-input/comment-text-retarget`.
3. `git diff origin/main --stat` at the PR head lists only `test/integration/realInput/codeRetarget.ts`;
   the two `@tests_req` lines are unchanged in the diff.
4. `just requirements-update` leaves no change to commit (or only the regenerated output it always
   writes for a moved line, committed with the fix), and `just requirements-lint` passes.
5. `just preflight` passes (on Windows: the static and security stages).
6. A heavy run on the CR's branch, `gh workflow run ci.yml --ref <branch> -f heavy=true`, at the PR
   head: `integration (2)` green, with `real-input/comment-text-retarget` passed in its log; the
   other jobs green. Its run URL goes in the PR body.

## Questions for the Chief of Staff

None.
