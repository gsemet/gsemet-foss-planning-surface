## Summary

The web board's Batch page showed who works on what only as a graph. There was no way to see, at a glance, who is working, since when, and who waits. This adds a **Timeline** tab beside the Graph (the Graph is kept): one lane per agent, one block per step as wide as it lasted, on a clock-time axis that ends at "now", with a curve at each start and each return and a count of the agents that returned.

## Deliverables

```mermaid
flowchart LR
  E[events.jsonl] --> T[board/times.timeline]
  T --> S[board/state.py: batch.timeline]
  S --> M[js/model/timeline.js]
  M --> V[js/views/batch-timeline.js]
  V --> L[batch-timeline-lanes.js]
  R[router.js TABS] --> V
```

- A fifth Batch tab, **Timeline**, right after Graph (`&t=timeline`); Kanban stays the desktop default and Graph the phone default. On a phone the tab bar scrolls sideways.
- Lanes: the steering session first, then one per CR driver, the stack driver and each QA driver; a driver's workers are blocks. A recorded pause over 30 minutes is folded into a hatched band; waits are dashed lines with their duration; a `now →` chip scrolls back to now.
- Six new lane colour pairs (`--lane-1` to `--lane-6` with tints), never used for a state.
- Choices: a step lasts until the next step of its lane (a worker's own end is not recorded); a closed batch shows a note only; no new record, command or transcript read.

## Blast radius

Grade: 1. A new tab and a new `timeline` field in the board state; the other tabs are untouched. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The view's sheet is split in two files (`batch-timeline.css`, `batch-timeline-blocks.css`) to keep each under the linter's 300-line limit.
- The timeline's geometry is computed in a model module (`js/model/timeline.js`), apart from the view, so it can be read and tested on its own.

## Known gaps

- The Timeline screenshot (`docs/web-board/batch-timeline-pc.png`) shows the demo batch at desktop width only; there is no phone-width screenshot and no screenshot of the Graph beside it in this description (phone width was measured in Chromium, not pictured here).
- The demo batch's events hold no pause, so the folded band is not shown on the demo.
- On a phone the next Tab after the view's one tab stop reaches the visible `now →` chip; this is by design, and a strict one-tab-stop check reports it.

<details>
<summary>Details</summary>

## Changes

- `board/times.py` (`timeline`) and `board/state.py`: lanes, runs, steps and pauses derived from the batch events; `timeline` joins the batch state.
- `clients/web`: `router.js`, `store.js`, `batch.js`, `index.html` (tab and sheets), `js/model/timeline.js`, `js/views/batch-timeline.js`, `js/views/batch-timeline-lanes.js`, `css/views/batch-timeline*.css`, `css/tokens.css`, `css/views/batch.css`, English and French words, `DESIGN.md`.
- `docs/web-board.md`, `scripts/docs_screenshots.py`, demo events.
- Tests: `test_board_times.py` (data) and `test_board_timeline_web.py` (shipped files).

## Human decisions

- The Timeline goes beside the Graph, which is kept.
- Lanes are the steering session, each driver and QA driver; workers are blocks.
- The lead lane is a line with start and return points only; one count chip per group of agents running together.
- The whole batch at a fixed scale, scrolled, opening on "now"; a recorded pause over 30 minutes is folded.
- One colour per agent; a closed batch shows a note; on a phone the tab scrolls sideways and the Graph stays the default.
- Axis in clock time; no dark theme in this change.

## Impacts

A new Timeline tab on the Batch page; nothing else changes. The screenshot in `docs/web-board/batch-timeline-pc.png` shows the Timeline on the demo batch at desktop width.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `65ca919` (carried from `49f3ba9`; CI and the long gate re-run at the pushed head): `just check` and `just eval-dry-run` pass
- [x] Evidence: after at `65ca919` (carried from `49f3ba9`): the Timeline on the demo batch, `docs/web-board/batch-timeline-pc.png`
- [x] Review: approved at `65ca919` (carried from `49f3ba9`: the reviewed patch is unchanged by the rebases)
- [x] Verified at `65ca919`
- [x] CI green at `65ca919`

## Internal references

CR-593 batch-timeline-view

</details>





