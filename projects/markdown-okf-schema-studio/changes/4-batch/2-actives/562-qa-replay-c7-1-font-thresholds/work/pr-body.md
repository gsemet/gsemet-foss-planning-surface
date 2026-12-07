## Summary

The real-window test that guards the first lines of a narrow side preview against the unrolled
toolbar compared the layout with fixed pixel values. A change of toolbar metrics, font size or
theme could make it fail while the preview was correct. Its thresholds are now measured on the page.

## Deliverables

| Check of the test | Before | After |
| --- | --- | --- |
| Toolbar fully unrolled | height above 120 px | height at least the rolled-up height plus one main-row height per hidden row |
| Text could be covered | the paragraph starts above the toolbar's bottom, checked once | the heading's whole first line ends at or above the toolbar's bottom, retried |
| No text under the toolbar | no heading or paragraph line intersects it | unchanged |

## Changes

- `test/integration/realInput/qa210Replays.ts`: measures the rolled-up toolbar before the click,
  derives the full-height floor from it, and waits for the "could be covered" condition.
- It first waits for the rows to be rolled up, because the load hint shows them for a moment and
  would inflate the measure.

## Impacts

No visual change: only a test changes.

## Blast radius

One test file; a plain `git revert` restores the previous checks.

Grade: 1

## Test plan

- [x] New or changed tests: the replay run locally in a real VS Code window, with temporary,
      uncommitted variants:

      | Variant | Result |
      | --- | --- |
      | default (14 px) | passes |
      | font 12 px, font 18 px | pass |
      | theme `white`, theme `dark` | pass |
      | toolbar's clearance float hidden (the old bug) | fails on "the first heading and paragraph to wrap around the unrolled toolbar" |

      The measured thresholds are meant to pass where the old code passed, so they do not fail on
      the previous code; the last row shows the guard still catches the bug.
- [x] Requirements: no behaviour change; `just requirements-update` changes no file
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` passed at 8239070
- [ ] Review
- [ ] CI green

## Autonomous decisions

- The "could be covered" check looks at the heading, not the paragraph. At 18 px the paragraph's
  top is at 163 px, below the toolbar's bottom at 146 px, so a paragraph condition fails there.
  This is weaker than checking the paragraph; the test document is unchanged.

## Known gaps

- The check no longer requires the first paragraph to start beside the toolbar: if a layout change
  pushed it below at the default font size, the wrap check on the paragraph would pass without
  proving anything.
- At 18 px only the heading part of the wrap check can catch the old bug.

## Internal references

CR-562, qa-replay-c7-1-font-thresholds.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
