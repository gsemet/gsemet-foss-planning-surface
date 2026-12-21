## Summary

Dragging the grip at one end of a comment's highlight on text moved that end, but the highlight jumped while the pointer moved: with the end grip it went to the end of the block and back, with the start grip it shrank to one character and back. The release sends the passage shown, so a release during a jump would have saved the wrong edge (**UNVERIFIED** in a real window). The highlight now follows the pointer character by character, on the first drag and on later ones, in a paragraph, a list item, a table cell and a nested admonition. The code block grip already behaved and is now protected by a test.

## Deliverables

- While a grip of a comment on text is dragged, the grip no longer takes pointer events, so the text under the pointer decides the edge instead of the grip itself.
- A new Chromium page test moves a grip 1 pixel at a time and checks the highlight after every move, for both grips, a first and a second drag, in a paragraph, a list item, a table cell, a nested admonition and a code block.
- A scenario in the requirement for the grips of a comment on text says the highlight follows the pointer at every move.
- A changelog line.

Work done over the same 24 moves of 1 pixel (counted with a mutation observer in the page test; no time was measured):

| | Highlight marks added, before | after | Grip elements added, before | after |
| --- | --- | --- | --- | --- |
| End grip, text blocks | 18 | 3 | 76 | 16 |
| Start grip, paragraph, list, admonition | 28 | 3 | 84 | 16 |
| Start grip, table cell | 25 | 3 | 76 | 16 |
| Code block, either grip | 3 | 3 | 6 | 6 |

No screenshot: a smooth drag cannot be shown in a still image.

## Changes

- `src/core/preview/styles/reviewCommentStyles.ts`: `html[data-okf-comment-text-dragging] span[data-okf-comment-text-grip] { pointer-events: none; }`, next to the existing rule of the code block grip. `src/page/modules/textRetarget.ts` is unchanged: its drag logic was right, but `caretPositionFromPoint` returned the grip (appended to `document.body`, outside the block) when the grip was under the pointer, so the pointer was treated as outside the block.
- `test/page/textGripDragSmoothInChromium.test.ts`: the new test.
- `test/core/preview/commentStyles.test.ts`: the pinned size and digest of the comment stylesheet follow the added rule; no other assertion changed.
- `requirements/`: scenario in `SwRS-MDOKFSTUDIO-REVIEW-082`, the new test listed under `SwRS-MDOKFSTUDIO-REVIEW-061`, and a dated entry in the requirements log.

## Impacts

No visual change besides the end of the jump. What a release saves does not change: the committed edge, the undo, the thread, the escape key and the grip look are untouched.

## Blast radius

Grade: 1. One style rule active only while a text grip is dragged, plus tests and docs. A plain `git revert` restores the previous behaviour.

## Known gaps

- **UNVERIFIED:** a drag in a real Studio window, before and after the fix. The page test runs in headless Chromium; no real-window recording was made, so a remaining flicker there is not ruled out. The existing real-window scenarios `comment-text-retarget` and `comment-retarget` pass in CI.
- **UNVERIFIED:** that the new test fails on the previous code: it was seen failing from the first move in the author's run, and it was not rerun at the base. The counts in the table are the author's, not re-measured.
- The highlight and the grips are still rebuilt at each change of the passage (3 changes and 16 grip elements for 24 moves, instead of 18 and 76). Whether this is visible in a real window is not known.
- The local `just check` run: the `release-tests` step fails on this machine on 10 tests of `test_copilot_plugin_publish.py` ("Cannot open shim file", the scoop node shim), unrelated to this change; CI is the judge.

<details>
<summary>Details</summary>

## Test plan

- [ ] New or changed tests (**UNVERIFIED** that they fail on the previous code, see Known gaps): the four text cases of the new test fail before the fix from the first move and pass after; the code block cases pass before and after.
- [x] Requirements: scenario added to the grips requirement, markers in code and test, `just requirements-update` run.
- [x] Changelog: one line under `## Unreleased`.
- [ ] Local gates at `c1d2f6f`: `just check`: format, compile, boundaries, browser, limits, markers, settings, exports, security and requirements-lint pass; `release-tests` fails on this machine (node shim) and the unit step could not finish there (local dependency problem); CI is the judge.
- [ ] Evidence: after at `c1d2f6f`; no before/after screenshot (a drag is not a still).
- [x] Review: approved at `c1d2f6f` (first round at `5d8b92e`).
- [x] Verified at `c1d2f6f`.
- [x] CI green at `c1d2f6f`: pull request run and full run (integration, acceptance, perf, stress) succeeded.

</details>
