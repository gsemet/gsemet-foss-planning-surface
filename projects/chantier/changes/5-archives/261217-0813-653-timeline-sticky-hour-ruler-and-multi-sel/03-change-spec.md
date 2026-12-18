# Timeline: hours and lead's line stay on top, clicked runs stay lit

## Goal

On a batch's Timeline in Chantier Web, the user can always read the hours, however far down the view is scrolled, and can keep one or several runs marked to see when each started and ended.

Today the hours and the lead's line scroll away with the lanes, and a lane's lines light only while the pointer is on it.

The approved look and behaviour is the prototype [work/prototype-timeline.html](work/prototype-timeline.html), made from batch-36's real Timeline (the user's verdict on its third version, 2026-12-16: "Oui, c'est bon"). Its page controls are not part of the change. `work/mockup-range-marks.html` is a rejected mockup, not a target.

## Words used here

- **Run**: one passage of one agent on a lane, from its start on the lead's line to its return to it. A Driver that comes back for a second passage is a second run. In the code it is `lane.runs[n]`.
- **Lead's line**: the line of the Foreman, or of the Chief of Staff in direct mode, with a point where each run starts and where it returns.
- **Start line, end line**: the two curves that join a run to the lead's line.
- **Band**: the part that stays at the top.

## What the user sees

### 1. The band at the top

- The hours and the lead's lane (its name, its line, its points and its counts) stay at the top of the Timeline's box while the view scrolls down. The lanes pass under them, hidden by the band's opaque background, with a thin line at its bottom edge.
- The band scrolls sideways with the view, so an hour, a point and the blocks under them stay aligned at every zoom. The lead's name stays at the left edge, as today.
- Without slot lines the band is 82px high (30 for the hours, 52 for the lead's lane).
- CR-638 adds one or two slot lines (42px each) between the hours and the lead's lane. They are part of the band, which is then 124px or 166px high. Its height is computed from what is really drawn, never fixed at 82.
- A block reached with the arrow keys is never left hidden behind the band.

### 2. Selecting runs

| Gesture | Effect |
|---|---|
| Click on a block | Selects its run and replaces the selection |
| Ctrl+click, or Cmd+click on macOS | Adds its run to the selection, or removes it |
| Click on a block of the only selected run | Clears the selection |
| Click on the empty background | Clears the selection |
| Escape | Clears the selection; with a menu, the journal or the CR panel open over the Timeline, it closes that first (the page's present order, innermost first) and the next Escape clears the selection |
| Enter on a focused block | Same as a click |
| Ctrl+Enter or Cmd+Enter on a focused block | Same as Ctrl or Cmd+click |

- The click still shows the block's read-out, as today.
- The unit is the run: neither the whole lane, nor every lane of the CR.
- A click on a lane's head still opens the CR's folder, and leaves the selection as it is. So does a click on a slot box, which only shows its read-out.
- The selection stays when the pointer leaves, when the view is dragged, scrolled or zoomed, and when the live view redraws. It ends with a page reload or when another batch is shown. It is not in the address and not saved.

### 3. How a selected run looks

- **Its blocks**, all of them, have a 2px outline in their lane's colour. A very short step (a pip) has the same outline, set off by 1px of background.
- **Its start and end lines** are lit as a lane's are on hover today. The other lines are dimmed, as on hover today.
- **The hour ruler** has a light tint of the lane's colour (opacity 0.2) behind the hours, from the run's start line to its end line. Nothing else is drawn there: no pill, text or frame. The tints of two runs that overlap both show.
- **A run still open** has no end line. Its tint stops at now, and follows it as the view redraws.

### 4. Hover

- With no selection, hovering or focusing a lane lights it, as today.
- With a selection, hovering or focusing lights nothing more. The read-out still follows the pointer and the focus.

### 5. Dragging

- The mouse drags the Timeline in every direction, and a drag can start anywhere in it: the background, a block or a lane's head. Today it cannot start on a block or a head.
- A press that moves less than 5px is a click. Beyond, it is a drag: it opens nothing, selects nothing and clears nothing.
- Touch is unchanged: a swipe scrolls natively, and a tap counts as a click.
- The Gantt, the Kanban and the Batches page keep their present rule: a drag does not start on a card, a block or a head.

### 6. Lines at rest

With no hover and no selection, the start and end lines are slightly paler: opacity 0.42 instead of 0.55. Dimmed (0.18) and lit (1) do not change.

## What changes in the files

Paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/` unless said otherwise. The structure is the Coder's choice; the points below are constraints found in the code.

- **`js/views/batch-timeline.js`**: draws the band, holds the selection beside the module's other view state (`lit`, `stop`), binds the gestures.
  - The page replaces the view's markup at each live redraw, so the selection is put back after it, as the read-out and the lit lane are.
  - A run is remembered by its batch, its unit and its start, not by its lane's number: lanes can shift during a batch.
  - The lines cross from the band to the lanes. If the top of the drawing is repeated in the band, as in the prototype, lighting applies to both parts, and no `data-key` appears twice.
- **`js/views/batch-timeline-lanes.js`**: each block and each curve says which run it belongs to; a block says whether it is selected (`aria-pressed`).
- **`css/views/batch-timeline.css`, `batch-timeline-blocks.css`**: the band, the tint, the outline, the rest opacity, the pointer's shapes (a hand on a block, the grab elsewhere). The band must not clip with `overflow: hidden` around elements stuck to the left edge. Existing tokens and lane colours only. Positions go through `data-vars`, since the page's security policy forbids `style` attributes.
- **`js/ui/pan-drag.js`, `js/ui/pan.js`**: an option, off by default, that lets a drag start on a block or a head. Only the Timeline sets it. A press from a block or a head that does not move must leave the focus and the click as today.
- **`js/main.js`**: Escape clears the selection last, after everything its present order closes.
- **`js/i18n/en-batch.js`, `fr-batch.js`**: `batch.tl_hint` adds that a click keeps a run lit and that Ctrl or Cmd+click adds one, in both languages.
- **`DESIGN.md`**: read first, then corrected in "The Batch Timeline" (band, selection, hover, rest opacity, keyboard) and in "The Batch views", "Navigation", which says a block and a lane head never start a drag.
- **`docs/chantier-web.md`** (repository root): the "Timeline" paragraph and the "Moving around" one; the picture `docs/chantier-web/batch-timeline-pc.png` is retaken.

No server code, command, card, configuration key or record changes.

## Order and overlaps

This CR joins batch-36 and starts after these three:

| CR | What it brings here |
|---|---|
| CR-638, slots over time | The slot lines above the lead's lane, and the shift of the lines and lanes below them. The band holds them. |
| CR-643, the Gantt's mouse drag | Tests of the shared drag code (`tests/test_web_pan_drag.py`, `tests/web_pan_drag.mjs`). They stay green. |
| CR-649, closed batches keep their times | Each CR once on the live Timeline, so lanes, their numbers and their colours change. Closed batches get a Timeline drawn by the same view. |

The band and the selection apply to a closed batch too, as CR-649's specification says: selecting opens nothing, so it keeps CR-649's rule that a click there opens nothing. On an older batch drawn with one bar per CR, that bar is what a click selects, and its tint covers the bar. A CR drawn with its end mark alone has nothing to select.

## Decisions

| Answer | Decision |
|---|---|
| Q1 | A plain click replaces the selection, Ctrl or Cmd+click adds or removes. The click's read-out stays. |
| Q2 | The range-mark mockup is rejected: no frame, band, bar or pill. Amended by Q8 (the outline of the selected blocks) and Q9 (the tint). |
| Q3 | The lines at rest are slightly paler; 0.42 approved with the prototype. |
| Q4 | The hours and the lead's line with its points stay at the top, about 80px. |
| Q5 | The unit selected is the run, with its start and return lines only. This refines Q1, which said the CR. |
| Q6 | Judged on a prototype: "c est bien", with the two remarks that became Q7 and Q8. |
| Q7 | The mouse drags in every direction, from a block or a lane's head too; under 5px it is a click. |
| Q8 | A 2px outline in the lane's colour; no hover lighting while something is selected. |
| Q9 | A light tint (0.2) behind the hours, from start to end; overlapping spans both show; an open run's stops at now; no pill, text or frame. |
| Q10 | CR-638's slot lines stay at the top too ("Oui, fixées aussi"): the band is 124px high with one, 166px with two. |
| Q11 | Escape follows the page's present order, innermost first: it closes what is open, and the next one clears the selection. Decided by the Griller, not by the user. |
| Verdict | The third prototype is the target, its page controls apart. |
| Restatement | The ten points of `01-intent.md`: "Complet, batch en cours". Destination batch-36, after CR-638, CR-643 and CR-649. |
| Spec critic | None: a prototype was approved, one view changes, and it is cheap to undo. |

## Out of scope

- The Gantt, the Kanban, the Graph, the Time cards, the Batches page and `chantier live`.
- Pills, text, frames or durations on the hour ruler.
- Keeping the selection across a reload, or in the address.
- A gesture to add a run by touch.
- Any new token or colour.

## Evidence

Tests: few, parametrized and fast, in `skills/chantier/scripts/cli/tests/`. They run or read the shipped files at the head under test, never a copy.

1. **Band.** The shipped Timeline module, rendered under Node as `web_timeline_slots_render.mjs` does, puts the hours and the lead's lane in the band with none, one and two slot lines, at the height expected for each. No `data-key` is repeated.
2. **Selection.** Cases: click, click on another run, click on the only selected run, click on one of two selected, Ctrl and Cmd add and remove, background, Escape, Enter, Ctrl+Enter. Each gives the expected set of runs. Two runs of one lane are two selections.
3. **Redraw.** The selection survives a redraw, also when a new lane shifts the lanes' numbers, and is gone on another batch.
4. **Tint.** It goes from the start line to the end line; for an open run, to now.
5. **Drag.** In the drag tests of CR-643: with the option, a press on a block or a head that moves 5px or more moves the box on both axes and its click is swallowed; under 5px the click goes through. Without the option, a press there still does not drag.
6. The present Timeline, Gantt, pan and design tests pass; only an assertion that states a rule changed here is edited.

On a real board, with a mouse, the Verifier checks each line of "What the user sees" on a running batch tall enough to scroll, including:

- scroll to the bottom: the hours and the lead's line stay, aligned with the blocks, at the smallest and the largest zoom;
- select two overlapping runs, one of them open, move the pointer away, drag in both axes starting from a block then from a lane's head, and wait for a live redraw: the selection is the same;
- Ctrl+Enter and the arrow keys, in Chromium and in Firefox;
- a closed batch with its times, and an older one drawn with bars;
- a phone's width: the band, a swipe, a tap;
- a drag started on a Gantt segment and on a Kanban card: still refused.

Screenshots before and after, by `.agents/guidelines/screenshots.guidelines.md`: the Timeline scrolled down, with no selection and with two runs selected, on a wide screen, and scrolled down on a phone. They are compared with the prototype. No image shows the username or the home folder.

Gates: `just check` green on Linux, macOS and Windows; `just scenario (ubuntu-latest)` green at the PR's head; and `chantier gate <cr> scenario` on Windows before the PR is called ready to merge, or at the top of its part if the batch is a stack.
