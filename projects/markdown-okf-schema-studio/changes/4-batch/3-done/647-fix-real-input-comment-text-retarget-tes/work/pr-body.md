## Summary

The real-window scenario `real-input/comment-text-retarget` (CI job `integration (2)`) has failed on every push to `main` since the commit that added dragging the start or end of a comment on text (first red push 7eb5b696, 2026-12-18; last green 6216f60f). The test was wrong, not the product: it gave the mouse a point measured in the webview frame's viewport, while the mouse takes page (window) coordinates.

## Deliverables

None (test-only fix).

## Changes

- `test/integration/realInput/codeRetarget.ts`, `scenarioCommentTextRetarget`: the end grip is also measured inside the frame; the difference with its page box (read by `boundingBox()`) is the frame's offset, added to the drag target before `page.mouse.move`. Nested webview frames are covered because the same element is measured both ways.
- The `@tests_req` markers, the document, the assertions and the expected text are unchanged.

## Impacts

No visual change, no change to `src/`.

## Blast radius

Grade: 1. One test function; a plain `git revert` restores the previous state.

## Test plan

- [x] New or changed tests (they fail on the previous code): before the fix the scenario fails locally with "Timed out waiting for the highlight to follow the pointer."; after it prints `passed: real-input/comment-text-retarget`.
- [x] Requirements: No behaviour change (the two `@tests_req` markers are kept; `just requirements-update` leaves no change, `just requirements-lint` passes).
- [x] Changelog: No user-facing change
- [x] Local gates: scenario run in a real VS Code window (red then green); `just check` is not complete locally, see Known gaps.
- [x] Review (inspector approved at 531ed6eb, committed as 951cbe42; verified at 951cbe42)
- [x] CI green at 951cbe42: PR checks pass; heavy run https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/50442716517 (`integration (2)` green, `passed: real-input/comment-text-retarget`).

## Known gaps

- The `unit` step of `just check` hangs locally after its last test (known hang of the host-web Chromium tests); CI judges it.
