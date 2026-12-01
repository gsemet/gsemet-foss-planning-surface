## Summary

When the preview changes height (a block above the reading line is hidden, a comment closes, an
image loads), the page settles its layout at the next animation frame. If the reader scrolled in the
frame between the layout and that settling pass, the page took the scroll back to the earlier place
and told the editor nothing. After this change the reader's scroll wins: it is not taken back, it
becomes the reading position, and it is reported. A scroll that the layout change itself causes (the
browser clamping the page to a shorter document) still does not become the reading position.

This first commit adds the reproducing test only: it fails on the current code, as expected.

## Deliverables

None beyond the behaviour change; the evidence is command output (see Test plan).

## Changes

- `test/page/chromiumPage.ts`: the Chromium page helpers of `frameReadsInChromium.test.ts`, shared.
- `test/page/readerScrollInChromium.test.ts`: the reader case (a key press in the one-frame window
  between a height change and its settling pass) and the clamp case (a height change with no input).
- `package.json`, `test/build/test_workflows.py`: the new test joins `test:breakout`.

## Impacts

No visual change: the difference is where the page rests after a scroll made in a window one frame
wide, which a still picture cannot show.

## Blast radius

Grade: 1 (test files only in this commit).

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Known gaps

- The fix is not in this commit.

## Internal references

- CR-532, batch-11.
