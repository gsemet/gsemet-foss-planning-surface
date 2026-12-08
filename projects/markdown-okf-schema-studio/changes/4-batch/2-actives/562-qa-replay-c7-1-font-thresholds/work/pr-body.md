## Summary

The real-window test that guards the first lines of a narrow side preview against the unrolled
toolbar compared the layout with fixed pixel values. A change of toolbar metrics, font size or
theme could make it fail while the preview was correct. Its thresholds are now measured on the page.

## Deliverables

The preview keeps text out from under the toolbar with an invisible float, called the clearance
float below.

| Check of the test | Before | After |
| --- | --- | --- |
| Toolbar fully unrolled | height above 120 px | height at least the rolled-up height plus one main-row height per hidden row |
| Text could be covered | the paragraph starts above the toolbar's bottom, checked once | the paragraph's whole first line ends at or above the toolbar's bottom, or else the heading's does and the clearance float narrows the heading; retried |
| No text under the toolbar | no heading or paragraph line intersects it | unchanged |

## Changes

- `test/integration/realInput/qa210Replays.ts`: measures the rolled-up toolbar before the click,
  derives the full-height floor from it, and waits for the "could be covered" condition.
- It first waits for the rows to be rolled up, because the load hint shows them for a moment and
  would inflate the measure.
- To tell whether the float narrows the heading, it sets the float's height to 0 for one layout
  read and restores the previous inline value.

## Impacts

No visual change: only a test changes.

## Blast radius

One test file; a plain `git revert` restores the previous checks.

Grade: 1

## Test plan

- [x] New or changed tests: at dc5db8e, the replay run locally in a real VS Code window on
  Windows, unpatched and with the temporary, uncommitted variants of the table below. The change
  makes a test more robust, so no run fails on the previous code for a product bug; the
  float-hidden row shows the guard still catches the bug.
- [x] Requirements: no behaviour change; at dc5db8e `just requirements-update` changes no file
- [x] Changelog: at dc5db8e no user-facing change
- [x] Local gates: at dc5db8e `just preflight` passed on Windows (its static and security stages)
- [x] Review: independent review approved the change committed as dc5db8e
- [x] CI green: at dc5db8e the pull request checks and a run with the real VS Code jobs
  (https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/47955457989) passed

| Variant | Result |
| --- | --- |
| unpatched, and default (14 px) | passes |
| font 12 px, font 18 px | pass |
| theme `white`, theme `dark` | pass |
| clearance float hidden (the old bug), at 14 px and at 18 px | fails on "the first heading and paragraph to wrap around the unrolled toolbar" |
| paragraph pushed below the toolbar, heading not narrowed | fails on "the first paragraph, or else a first heading the float narrows, to start beside the toolbar, where it could be covered" |

## Autonomous decisions

These were decided without the maintainer.

- The measured thresholds: toolbar height of at least the rolled-up height plus one main-row height
  per hidden row, and a whole first line beside the toolbar, which is stricter than the previous
  "the paragraph starts above the toolbar's bottom".
- The "could be covered" check accepts the heading when the paragraph is not beside the toolbar,
  and only if the float narrows it. At 18 px the paragraph's top is at 163 px, below the toolbar's
  bottom at 146 px, and the float wraps the heading to a second line. The test document is
  unchanged.
- The font, theme and old-bug variants were run with a temporary patch; they are not steps of the
  committed test.

## Known gaps

- When only the heading branch holds (18 px), the paragraph sits below the toolbar while the float
  is there.
- A heading whose width ends within the float's 8 px margin left of the toolbar would count as
  narrowed although nothing would cover it without the float. This is read from the code, not
  reproduced.
- "Narrowed" compares heights only: a heading the float re-wraps without adding a line reads as not
  narrowed, and the test would then time out if the paragraph also sat below the toolbar. Read
  from the code, not reproduced.

## Internal references

CR-562, qa-replay-c7-1-font-thresholds.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
