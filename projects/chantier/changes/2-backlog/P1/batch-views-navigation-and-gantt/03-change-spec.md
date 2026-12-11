# Batch views: sideways navigation and zoom, denser Gantt with tooltip

## Goal

On the Batch page of the web board, the owner moves sideways through the wide views (Timeline,
Gantt, Kanban) without a horizontal wheel, with a mouse, a trackpad, the keyboard or a phone, and
zooms the time views in and out. The three views fill the window's height and scroll inside, so
their horizontal bar and the swipe stay in reach. The Gantt reads denser and in the same colours as
the Timeline: each CR is a two-line row, its bar takes the colour of that CR's agent, and hovering a
part of a bar shows a real tooltip. Owner's request: `intake/request.md`; decisions: `02-answers.md`.

## What changes

All of it is in the web client, `skills/chantier/scripts/cli/src/chantier/clients/web/`
(below, paths are relative to it). The change reads `DESIGN.md` first and keeps it true
(`AGENTS.md`). No server, protocol, CLI or card change.

### 1. The three views fill the window's height (views-Q4)

- The Timeline (`.tl`, `js/views/batch-timeline.js`), the Gantt (`.gscroll[data-scroll="gantt"]`,
  `js/views/batch-gantt.js`) and the Kanban (`.bkanban`, `js/views/batch-kanban.js`) are each one
  box as tall as the main area's visible height below the sticky breadcrumb bar and the tab bar
  (on a phone, above the bottom bar `.bnav`, through `--bar-height`), on a computer and on a
  phone. The box scrolls inside, both ways; nothing of the view is drawn below the box, so its
  horizontal scroll bar sits at the bottom of the window and is always reachable.
- The box's height comes from the shell's own frame (`css/shell.css`'s `100dvh` rule, `.main`),
  in `css/views/batch.css` and the views' sheets, with tokens only (DESIGN.md "Tokens"); never
  `100vh`.
- The Kanban's columns scroll in themselves inside that box, as Triage's do (DESIGN.md "The
  shell's height").
- The Graph and the time cards tabs are not changed.

### 2. Sideways navigation, on the three views

Each view's scroll box (`[data-scroll="timeline"]`, `[data-scroll="gantt"]`, the Kanban's
`.board`) gets the same means, in one shared module (a new `js/ui/pan.js`, bound by each view's
`mount` and cleaned by its cleanup):

- **Drag the background to pan** (request: yes). With a mouse or a pen, a press on the box's
  background (not on a block, a card, a row, a link or a button) and a move scroll the box both
  ways; the cursor is `grab`, then `grabbing`. A drag past a few pixels opens nothing on release
  (no click goes through). A touch is never captured: a finger keeps the browser's own scroll.
- **Left and right buttons** (request: yes), with **zoom in and zoom out** beside them on the
  Timeline and the Gantt (§3): one small control group per view, the chip in its button form
  (`tag off`, as `.tl-jump`), each with an i18n `aria-label` and `title`, shown at every width.
  A left or right press scrolls the box by most of its visible width, smoothly unless
  `prefers-reduced-motion`. A button at the end it points to is disabled.
- **The keyboard arrows** (request: yes): Left and Right scroll the box as the buttons do, while
  the box itself holds the focus (it becomes one tab stop, `tabindex="0"`, with its
  `aria-label`). Where an arrow already has a meaning it keeps it (see open question Q1).
- **Shift + wheel scrolls sideways** (views-Q3), on every browser (the code turns a vertical
  wheel delta with Shift held into a horizontal scroll); **the bare wheel** keeps scrolling up
  and down, never sideways.
- **On a phone**, swiping sideways scrolls the view: the box keeps `touch-action` open to
  horizontal pans, nothing in the view stops a touch move, and the view's height (§1) puts the box
  under the finger. The owner's failing swipe is not reproduced and its view not named (request);
  the CR's proof is the swipe test of the evidence on each of the three views.
- A live redraw keeps the scroll place (DESIGN.md "A redraw keeps the place"); the Timeline still
  opens on "now" the first time, and its "now →" chip stays.
- Left out: a minimap (request: no).

### 3. Zoom in and out, on the Timeline and the Gantt (views-Q3)

- **Buttons** zoom in and out (§2).
- **Ctrl + wheel** zooms, and so does **a trackpad pinch** (which the browsers send as a wheel with
  Ctrl, and Safari as `gesture*` events); the page's own browser zoom is not triggered over the
  view (`preventDefault` on a non-passive listener). On a phone the wheel is not needed (request);
  the buttons zoom there.
- The Timeline's zoom changes its scale (`PX_PER_MIN`, 12 px a minute today, `js/model/timeline.js`
  `scaleOf`); the Gantt's zoom widens its time area beyond the box's width (today the axis spans
  the area in percent, `scaleOf` in `js/views/batch-gantt.js`, `minmax(400px, 1fr)` in
  `css/views/batch-gantt.css`). The instant under the pointer (Ctrl + wheel, pinch) or at the
  box's middle (buttons) stays in place.
- The zoom is kept for the page load, per view, across live redraws and tab changes; a reload
  starts at today's scale. Bounds: open question Q3.
- The geometry the Timeline's DESIGN.md section states ("12px a minute", the 150 px fold, the
  14 px pip) is restated as the scale at zoom 1.

### 4. The Gantt's rows (views-Q1: rendering 3)

- Each CR's left cell becomes a table-like row of two lines, replacing the compact card
  (`label` in `js/views/batch-gantt.js`): **line 1**: the CR chip (`tag cr`), the state badge
  (`badge` of `js/views/batch-graph.js`) and the PR number (`prNumber(c.pr)` from
  `js/core/format.js`, a link to `safeUrl(c.pr)` as the PR column's card has; nothing when the CR
  has no PR); **line 2**: the title on the row's full width, on one line, cut with an ellipsis,
  its full text in `title` (DESIGN.md "One-line titles").
- The batch folder chip (`priority: c.stage` of today's card) is not on the row: the request keeps
  four elements, CR, state, PR, title.
- The row still opens the CR's folder (`opener(crKey(c), 'gantt-')`), keeps its `data-id` (the bar
  is placed on its measured middle) and its hover light (`bindLight`).
- The rows are much shorter than today's cards; the left column may narrow from 240 px (220 px at
  700 px or less) when the row stays readable. Hairline separators between rows, existing tokens
  only; no side accent border (DESIGN.md).
- A row is not a card (DESIGN.md "One card": it is not built by `js/ui/card.js`); its styles live
  in `css/views/batch-gantt.css`, from existing tokens.

### 5. The Gantt's colours: by agent, as the Timeline (views-Q2)

- A CR's bar takes the colour pair of that CR's lane in the Timeline: the lane index `i` of the
  lane whose `unit` is the CR in `batch.timeline.lanes`, class `l${(i % 6) + 1}`, read as
  `currentColor` (`--lane-N` ink, `--lane-N-tint` fill), the same rule as
  `js/views/batch-timeline-lanes.js`. The same CR has the same colour on both tabs.
- The `--state-*` rules of the bars in `css/views/batch-gantt.css` (`.gt-svg .blocked` to
  `.done`) go for the bars: the colour says whose bar it is, the row's state badge says how it went
  (DESIGN.md, "The Batch Timeline": never a state colour on a lane).
- A bar keeps its segments, one per period in a state, told apart without a state colour (a gap or
  a hairline between two segments); the open segment stays hatched, in the lane's ink, and runs to
  "now".
- A CR with no lane yet (not started) keeps its cross at the right edge. The end mark and the
  cross: open question Q2.
- No new colour or token.

### 6. The Gantt's tooltip

- Hovering a part of a bar (a segment, the end mark, the cross) shows a tooltip drawn by the board,
  in place of the SVG's native `<title>`: the CR, the state's word (`state.*`), the span
  (`batch.gantt_span`, "now" for the open one) and how long it lasted. Focus and a tap show the
  same, so a phone and the keyboard read it too; it stays within the screen (anchored as the title
  row's tooltips, DESIGN.md "The Batch page's title row").
- The hint under the Gantt (`batch.hover`) is updated to say it.

### 7. Words, design file, sheets

- New i18n keys in `js/i18n/en-batch.js` and `js/i18n/fr-batch.js` (both, DESIGN.md "Words"): the
  four buttons' labels, the scroll box's label, and any new tooltip word; the hints `batch.hover`
  and `batch.tl_hint` say how to pan and zoom.
- `DESIGN.md`: a new section "The Batch views: height, navigation and zoom" (§1 to §3), the
  section "The Batch Timeline" restated at zoom 1, and a new section "The Batch Gantt" (§4 to §6).
- A new sheet, if any, is linked in `index.html`.

## Decisions of `02-answers.md`, each kept

- views-Q1: rendering 3 (line 1 CR, state badge, PR; line 2 title on the full width): §4.
- views-Q2: the Gantt's colours by agent, as the Timeline: §5.
- views-Q3: Shift + wheel scrolls sideways, Ctrl + wheel zooms, and the trackpad pinch: §2, §3.
- views-Q4: the three views fill the window height, computer and phone, nothing under them, scroll
  inside: §1.
- views-Q5: specified for the running batch, batch-35.
- From the request: drag the background (yes), left and right buttons with the arrows and zoom
  (yes), the modifier wheel not needed on a phone, no minimap, the tooltip, the rows' four
  elements: §2 to §6.

## Out of scope

- A minimap.
- The Graph and the time cards tabs, the PR column's content, the Home, Triage and other pages.
- Zoom on the Kanban (open question Q4).
- The page-wide browser zoom and the phone's pinch zoom of the page.
- Any server, protocol, record or CLI change.

## Evidence

- `just check` green (Biome over the web client, the design test `tests/test_board_design.py`).
- A shipped-files test (`skills/chantier/scripts/cli/tests/`, beside `test_board_timeline_web.py`),
  reading the files at the head under test:
  - `js/views/batch-gantt.js` and `css/views/batch-gantt.css` colour the bars by lane class
    (`l1`..`l6`) and no longer by `--state-*`;
  - the Gantt's bar parts carry no SVG `<title>`; the row's markup holds the CR chip, the badge,
    the PR number and the title, and no folder chip;
  - every new `batch.*` key used by the views is in both `en-batch.js` and `fr-batch.js`;
  - the three views' scroll boxes are bound to the shared pan module, which listens to `wheel`
    non-passively and handles Shift and Ctrl;
  - `DESIGN.md` holds the new sections.
- A browser check (Playwright, as `scripts/docs_screenshots.py` drives it, on the demo, clock fixed),
  on the three views at laptop 1400x860 and phone 375x812:
  - the view's box ends at the window's bottom (phone: at the bottom bar's top) and the page shows
    nothing under it;
  - a mouse drag on the background, a right button press, the Right arrow on the focused box and
    Shift + wheel each raise the box's `scrollLeft`; a bare wheel does not;
  - a touch swipe (phone, touch emulated) raises `scrollLeft`;
  - Ctrl + wheel and the zoom buttons widen the Timeline's and the Gantt's canvas, and the browser
    page zoom stays 1;
  - hovering a Gantt segment shows the board's tooltip with the CR, the state and the span;
  - a Gantt bar has the same ink as that CR's Timeline lane.
- Screenshots before and after (`.agents/guidelines/screenshots.guidelines.md`,
  `just docs-screenshots-pr <out> <checkout> batch,batch-timeline,batch-gantt`) on laptop and
  phone, in the PR's Deliverables.

## Open questions for the Chief of Staff

- Q1 (keyboard). In the Timeline, Left and Right already move the focus between blocks and lane
  heads (DESIGN.md, "The Batch Timeline", the keyboard). Proposed: they keep that meaning on a
  block or head, and pan only while the scroll box itself holds the focus. Is that the owner's
  wish, or should the arrows always pan?
- Q2 (end mark and cross). The answer colours the Gantt by agent. Do the end mark (merged or done
  green, cancelled or abandoned grey) and the "not started" cross keep their state colours (they
  are markers, not bars), or take the lane's ink, with the end shown by its shape only?
- Q3 (zoom bounds). How far out and in: proposed, out until the whole batch fits the box, in up to
  four times today's scale. Fine?
- Q4 (Kanban). The request asks zoom with the buttons; the Kanban has no time scale. Proposed: the
  Kanban gets the pan means only (drag, buttons, arrows, Shift + wheel), no zoom. Fine?
- Q5 (nothing under the views). Under the views today sit the hint lines (`batch.hover`,
  `batch.tl_hint`), the Timeline's read-out, and, at 1100 px wide or less, the PR column. With the
  views as tall as the window, these are under them, below the fold. Proposed: the hints and the
  read-out move inside the view's frame (a line at its top), and the PR column stays below, reached
  by scrolling the page. Does that meet "nothing under them"?
