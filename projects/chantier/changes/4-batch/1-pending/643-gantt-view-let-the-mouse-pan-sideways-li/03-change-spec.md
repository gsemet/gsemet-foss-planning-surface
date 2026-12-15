# Gantt view: let the mouse pan sideways like the Timeline

## Goal

The owner reports that in the batch Gantt view dragging with the mouse does not move the canvas
sideways, while on the Timeline it does. After this change, the Gantt pans by a mouse drag wherever
the Timeline does, and the owner can do it on their own window.

## Decisions

| Source | Decision |
| --- | --- |
| Q1 | The owner could not say where the drag fails. The Coder reproduces it (several window widths, zoom 1 and zoomed in, a press on empty background, on a bar, on an end mark or a cross, on the axis labels) before any fix. |
| Q2 | Reproduce first, then fix. Criterion: the Gantt drags wherever the Timeline drags. If the Coder cannot reproduce any failure, it says so in its hand-back, adds only the test below and changes no behaviour. |

## What is known

- Both views bind the same module (`js/ui/pan.js`, which binds `js/ui/pan-drag.js`) on a box marked
  `data-pan-box`; the Gantt's box is `.gscroll[data-scroll="gantt"]`, the Timeline's `.tl-scroll`.
- On the running board (batch-36, 2026-12-15) a mouse drag moved the Gantt from empty background, from a
  bar, at zoom 1 (content 640 px in a 566 px box) and at 3.4x. A press on a CR row of the left column
  does not drag (those rows open the CR's folder); the Timeline's lane heads behave the same.
- Lead, not proven: `pan-drag.js` refuses a drag when the box has nothing to scroll (`fits`). The Gantt's
  time area is at least 400 px wide, plus the 240 px column, and fits the box at zoom 1 on a wide window;
  the Timeline overflows more often.

## Out of scope

- Touch screens (a finger keeps the browser's own scroll, as now).
- Dragging from the CR column, and any change to the Timeline's drag.
- The zoom range, the wheel and the buttons.

## Evidence

- A test (or the web client's own check) showing that a mouse drag on the Gantt's background and on a bar
  changes the box's horizontal scroll, at a width where it overflows.
- If a case failed, the Coder names it and the test covers it.

## Files

`js/ui/pan-drag.js`, `js/ui/pan.js`, `js/views/batch-gantt.js`, `css/views/batch-gantt.css`,
`css/views/batch-views.css`: read `clients/web/DESIGN.md` first.

Overlap with the batch's web CRs: CR-641 reads `js/ui/pan.js` and `css/views/batch-views.css` (it
compares the Kanban's pan with the Timeline's and adds zoom to the Kanban), and also touches
`js/views/batch.js` and `js/ui/cr-column.js`: ship after it, or rebase on it, if this CR edits `pan.js` or
`batch-views.css`. CR-638 touches the Timeline's files (`batch-timeline*.js`, `batch-timeline.css`) only: no overlap
unless the Coder changes the Timeline. CR-636 (costs files) and CR-639 (triage files) do not overlap.
