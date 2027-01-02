# Investigation CR-651 (edge-grip-flicker)

Smallest change: in `src/core/preview/styles/reviewCommentStyles.ts` add
`html[data-okf-comment-text-dragging] span[data-okf-comment-text-grip] { pointer-events: none; }`
next to the existing `html[data-okf-grip-dragging] ... ::before` rule (line ~324). No change to `textRetarget.ts` needed.
Then a new Chromium page test (1-pixel steps, check after every move) and a new scenario in SwRS-REVIEW-082.
Questions for the user: none (the spec's one question is for the CoS and is already assumed yes).
Risks: (1) real-window flicker may remain after the jump is gone: `dragTo` -> `deps.replace()` -> `replaceShown` paints grips twice, then `paintGrips()` again; each change rebuilds marks and grips (spec table: 3 changes/16 grips with the fix). (2) `pointer-events:none` on the grip must not break pointermove delivery: listeners are on `document` in capture, no pointer capture used, so safe. (3) Old value search: no value is resized; attribute `data-okf-comment-text-dragging` is only in `textRetarget.ts` (DRAGGING) and the CSS.
open: none

## Files and entry points
- `src/page/modules/textRetarget.ts`: `dragTo` (l.214) uses `caretAt` (l.188, `caretPositionFromPoint`); grip is appended to `document.body` by `paintGrips` (l.162), so `block.contains(caret.node)` is false when the grip is under the pointer -> end of block (end grip) or clamp (start grip). `press` (l.296) -> `gripDrag.begin()` sets `<html data-okf-comment-text-dragging>`.
- `src/page/modules/gripDrag.ts`: shared pointer plumbing (document-level capture listeners; no setPointerCapture).
- `src/core/preview/styles/reviewCommentStyles.ts`: l.288 `span[data-okf-comment-text-grip]` (no pointer-events rule), l.302 dragging cursor rule, l.324 code-block precedent.
- `src/page/modules/commentThreads.ts`: `replaceShown` l.205 (retarget.paintGrips + textGrips.paintGrips) is `deps.replace`; `src/page/modules/commentPlacements.ts` `updateMarks`.
- Code block: `src/page/modules/codeRetarget.ts` (DRAGGING `data-okf-grip-dragging`), already protected by the CSS rule; no jump reproduced.
- Tests: `test/page/textGripDragInChromium.test.ts`, `test/page/textGripsInChromium.test.ts`, `test/page/textGripsPage.ts` (`dragGrip` l.94, `highlighted`, `boundary`), `test/page/modules/codeRetarget.test.ts` (only test file that mentions both drag attributes), `test/integration/realInput/` (`comment-text-retarget`, `comment-retarget`), `test/visual/textGripScenarios.ts`.
- Requirements: `requirements/tiers/swrs/review/SwRS-MDOKFSTUDIO-REVIEW-082.md` (add scenario), `-061.md` (only if code touched), `requirements/tiers/log.md`; run `just requirements-update`. New test carries `@tests_req`.
- A CSS style change may touch a settings/visual snapshot: tests referencing the style file are `textGripsPage.ts`, `codeRetarget.test.ts`, `textGripScenarios.ts`, realInput `codeRetarget.ts`; run them.

## Evidence plan
Kind: behaviour fix (interaction), mostly not visible in a still.
- Before/after: new Chromium page test asserting highlight length after every 1px move (fails before on text cases, passes after; code block passes both). Counts of marks/grips for the 24 moves before and after (spec item 6) from the same harness.
- Real window before/after: the project's real-window harness (`just e2e` / `test/integration/realInput`) with a frame-by-frame recording per spec item 1 and 5; no username or home folder in images. I did not check the project's screenshot guideline for a stricter rule; the spec's evidence list rules.
- Cannot be shown: a smooth drag in a single still image; time per move (not measured). Flicker beyond the jump is only observable in the real window.
