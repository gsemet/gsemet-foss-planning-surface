## Summary

When the preview changes height (a block above the reading line is hidden, a comment closes, an
image loads), the page settles its layout at the next animation frame. A reader who scrolled in the
frame between the layout and that settling pass was taken back to the earlier place, and the text
editor was told nothing. After this change the reader's scroll wins: it is not taken back, it becomes
the reading position, and it is reported like any scroll. A scroll that the layout change itself
causes (the browser clamping the page to a shorter document) still does not become the reading
position.

## Deliverables

What the reader gets, for a paragraph of 36 px hidden above the window and a PageDown made in the
frame before the settling pass (measured in Chromium 156, 150 paragraphs, start at 200):

| | Before | After |
| --- | --- | --- |
| Where the page rests | 164 (taken back to the old place) | 725 (where the browser put it) |
| Reports to the editor | none | `previewScroll` at 725 with its line |
| Content shift under the reader, against a scroll with no height change | 524.6 px | 36.4 px (the height that was hidden) |

Two ways to land the reader were measured, as the specification asked:

- (a) keep the browser's position and make it the anchor: content moves once by the changed height
  `h`, the page makes no scroll of its own;
- (b) re-apply the stored anchor plus the reader's own movement: shift 0.4 px, but it is a scroll the
  page makes itself and it needs a hand-made report.

Rule (a) is kept. A smooth scroll of a key (about 150 ms in Chromium) was not cut by either rule, but a
smooth wheel or touch scroll cannot be measured in headless Chromium (a Playwright wheel is never
animated), so (b) cannot be shown not to cut it, and the specification says to keep (a) when neither
rule is shown to do both. That is a judgment on an unmeasured case, not a measured tie: (b) has the
smaller shift, and the maintainer may prefer it (a change of the one branch and of the expected values
of the Chromium test). The measurements are in the change's evidence, `step2-rule-choice.md`.

## Changes

- `src/page/features/scrollCore.ts`: a mark of the reader's input (wheel, touch, scroll-bar press,
  middle button, a scrolling key outside a field, select, button or summary), read from
  `performance.now()` and lasting 400 ms; when the settling pass finds blocks moved and a scroll
  pending, a marked scroll is kept, measured once, reported and set as the anchor. With no mark the
  anchor is re-applied as before.
- `test/page/readerScrollInChromium.test.ts`: a reproducing test in Chromium (reader case with
  PageDown in the one-frame window, clamp case with no input) and `test/page/chromiumPage.ts`, the
  helpers it shares with `frameReadsInChromium.test.ts`; joins `test:breakout`.
- `test/page/runtimeScroll.test.ts`: unit tests of the mark (wheel kept and reported, the mark ends,
  keys on a button or summary do not mark, a block editor open) and a marker moved to the right
  scenario.
- `SwRS-MDOKFSTUDIO-LIFE-119` (scenario S4 row split, Known issues), `SwRS-MDOKFSTUDIO-LIFE-108`
  (scenario S1), `docs/scroll-anchoring.md` (R6), `CHANGELOG.md`, the requirements log.

## Impacts

No visual change: the difference is where the page rests after a scroll made in a window one frame
wide, which a still picture cannot show. The bug was reproduced in Chromium only; it has not been seen
in a real VS Code window, and a wheel scroll just after toggling a properties table or a comment has
not been tried by hand there.

## Blast radius

Grade: 1. One branch of the layout pass in one file; with no reader input the old path is unchanged.
A plain `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at dc1b9e5 (unit 5596 tests, 0 fail; requirements-lint, release-tests 298); `just check-no-merge-commits`
- [ ] Review
- [ ] CI green

## Known gaps

- A Playwright wheel cannot be made to reach the page inside the one-frame window, so the Chromium
  test uses a key; the wheel, touch, middle button and scroll-bar press are proved by the unit tests
  only.
- The press on the scroll bar is seen only where the scroll bar is shown.
- Whether rule (b) would cut a smooth wheel or touch scroll is not measured.
- A scroll the page makes itself (find bar, block selection, focus) in the frame of a height change is
  still taken back, as before; see the inbox text below.

## Internal references

- CR-532, batch-11. Evidence: `evidence/` of the CR folder (`step1-*`, `step2-rule-choice.md`,
  `step3-*`).
- Inbox item to file for the page's own scrolls: `evidence/inbox-item-page-own-scrolls.md`.
