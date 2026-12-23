# Gantt: the mouse pan fails in a case of the owner (to reproduce)

## Goal

The owner still sees a mouse drag fail to move the batch Gantt sideways, in a case nobody has
reproduced. CR-643 (PR #673) changed no behaviour: it only pinned the drag with a test on a stubbed
box, and never tried a real browser layout. This CR tries the Gantt in a real browser, fixes what
fails, and otherwise says plainly that nothing failed and asks the owner for the case.

## Decision

| Source | Decision |
| --- | --- |
| D1 (the Chief of Staff's default, not the owner's answer; reviewed at the PR) | Reproduce as the request says. If nothing fails, say so in the PR and add the test only where it has value. |

## What changes

### 1. Reproduce first, in a real browser

Before any fix, drag the Gantt with a mouse in Chromium, at the CR's base, on a board serving a copy
of the fictional demo (`docs/demo/README.md`, "A live demo"; `scripts/docs_screenshots.py` shows how
Playwright opens it). Never use the owner's board or planning surface. The script is throwaway and
is not committed.

Try the combinations of:

- **window**: several widths, at least one where the Gantt overflows its box at zoom 1 and one wide
  enough that it fits;
- **file panel**: closed, open;
- **zoom**: 1, an intermediate level, 4 (the maximum);
- **start of the drag**: the background, a bar, an arrow;
- **batch**: running (`shop-api`), closed (`mobile-app`, `batch-01`; it draws no arrow).

For each, record the box's `scrollWidth`, `clientWidth`, `scrollLeft` before and after, and the
element that received the press. A drag **fails** when the box has something to scroll sideways in
the drag's direction, the press reaches the Gantt, and `scrollLeft` does not follow the pointer.

### 2. Fix what fails

Fix each failure at its cause, in the module that holds it, most likely one of:
`js/ui/pan-drag.js`, `js/ui/pan.js`, `js/views/batch-gantt.js`, `css/views/batch-gantt.css`,
`css/views/batch-views.css` (under
`skills/chantier/scripts/cli/src/chantier/clients/web/`). The first two are shared with the
Timeline, the Kanban, the Graph and the DAG, whose drag must stay as it is. Read `DESIGN.md` there
first, and update it if the fix changes a rule it states ("The Batch views", "Navigation").

### 3. The test

- A failure was fixed: a test that fails on the base and passes with the fix. Extend
  `tests/web_pan_drag.mjs` and `tests/test_web_pan_drag.py` (under `skills/chantier/scripts/cli/`)
  when a stubbed box can show the failure; when only a real layout can, test the shipped rule that
  was changed and leave the browser run as the proof of the behaviour.
- Nothing failed: add only a case the current test lacks and that could really regress. It already
  covers the background, a bar, an end mark, a cross, the axis labels, a CR row, a PR link and a box
  that fits. It does not cover the pill at an arrow's origin (`.gt-pill`).

### 4. If nothing fails

The PR says so, gives the matrix of what was tried, changes no behaviour, and asks the owner for the
case: window size, file panel, zoom, gesture, what happens, running or closed batch.

## Leads, read in the code and not tried

- **Wide window, zoom 1.** The Gantt is then exactly as wide as its box (`.gt` in
  `batch-gantt.css`), so nothing scrolls sideways; `syncPan` shows no grab cursor and hides ‹ ›. If
  many CRs overflow vertically, the drag moves up and down only. Not a failure by the definition
  above, but a likely source of the owner's report: Q1.
- **File panel open.** Above 760px of window the dimmed layer (`#backdrop`) covers the page and takes
  every press, on all views, and a click on it closes the panel. That is `DESIGN.md`'s rule ("The
  file panel's backdrop"): record what happens, do not change it.
- **A press on a CR row** of the left column does not drag in a running batch: the row carries
  `data-open`. A Timeline lane head does drag, through the `grab` option added after CR-643: Q2.
- **An arrow** takes no pointer (`svg.edges` has `pointer-events: none`), so the press should land on
  the time area; its pill is HTML above it and takes the press itself.
- **A redraw during the drag.** A running batch repaints on live data; `paint.js` puts the scroll
  back and `pan-drag.js` finds the box again at each move. Try a drag held across a repaint.

## Out of scope

- Making the Gantt wider than its box at zoom 1, and dragging from a CR row (Q1, Q2).
- The backdrop and the file panel's behaviour.
- Touch, the wheel, the buttons, the zoom range, and the drag of the other views.

## Evidence

- The matrix of section 1 at the base, one line per combination: moved, nothing to scroll, press
  taken by another element, or failed. It goes in the PR's details, with no local path or user name.
- With a fix: the failing combinations run again at the PR's head and pass, the others are
  unchanged, and the new test is shown red on the base and green at the head.
- With a fix in a shared module: a mouse drag on the Timeline and the Kanban still works in the
  browser at the head.
- `tests/test_web_pan_drag.py`, `tests/test_board_pan_web.py` and `tests/test_board_gantt_web.py`
  pass; they read the shipped web files at the head.
- Screenshots only if the fix can be seen
  (`.agents/guidelines/screenshots.guidelines.md`); otherwise the PR says there is no visible change.

## Questions for the Chief of Staff

- **Q1.** If the only case found is the wide window at zoom 1, should the Gantt be made wider than its
  box so that it always pans? CR-643 left this choice to the owner and it is still open. As written:
  no change, and the PR puts the question to the owner.
- **Q2.** Should a drag also start on a CR row of the Gantt, as it now does on a Timeline lane head?
  CR-643 aimed for "the Gantt drags wherever the Timeline drags", but `DESIGN.md` now reserves this
  to the Timeline. As written: no change, reported in the PR.
- **Q3.** If nothing fails and no test has value, there is no diff to open a PR with. Should the CR
  then finish with no PR, its matrix kept in the CR's folder and the question put to the owner?
