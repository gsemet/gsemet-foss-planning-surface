# Batch view buttons stay in sight, and the multi-project view zooms

## Goal

On a project's Batch page, the user scrolls down a graph on the phone and loses the buttons that act
on it: − and +, and the full page button. He has to scroll back up to use them. On the multi-project
Batches page the buttons do stay in sight, but on the phone − and + are missing.

After this change:

1. In a project's Batch view, the line of buttons above the view stays stuck at the top while the
   page scrolls, on a phone and on a computer.
2. The multi-project Batches page also shows − and + on a phone, and they zoom as the project view's
   do.

The request's picture is `intake/phone-batch-graph.jpg` in this CR's folder: the Batch page's Graph
tab on a phone, with **Recentre** at the left of the line and −, + and full page at its right. That
line is the one that must stay.

## Decisions (`02-answers.md`, batch-buttons, 2026-12-27)

- **D1**: In a project's Batch view, −, + and full page stay stuck at the top while the page scrolls,
  as in the multi-project view, on a phone and on a computer.
- **D2**: The multi-project view also shows − and +, zooming as the project view does.
- **D3**: It holds for every tab that has these buttons: Kanban, Graph, DAG, Timeline, Gantt.
- **D4**: The CR joins batch-37, so v0.20.0.
- **D5**: No spec critic: a view-only change, cheap to correct.

## What happens today

Paths below are relative to `skills/chantier/scripts/cli/src/chantier/clients/web/`. The positions
were measured in Chromium on the demo board, at `main` 2bcd9780.

| View | Where | Today |
| --- | --- | --- |
| Graph, DAG (project) | page of 960px or less, or narrow touch screen | The view is "paged" (`.gview.paged`): it has no box of its own, the page scrolls, and the button line (`.vbar`) scrolls away with it. **This is the defect of D1.** |
| Graph, DAG (project) | wider page | The view fills the window and scrolls in its box; the buttons stay. |
| Kanban, Gantt (project; Timeline shares their frame, not measured) | computer | The view fills the window; the buttons stay, in a very low window (1400x420) too. |
| Kanban, Gantt (same) | phone, touch tablet | The page scrolls down to a frame as tall as the screen, and the line is at the top of that frame: it stays in sight at the end of the scroll. |
| Batches page (Graph only) | page wider than 760px | The box scrolls; the line stays, with − and +. |
| Batches page (Graph only) | page of 760px or less (phone, and a 1050px touch tablet beside the sidebar) | The line stays, but − and + are hidden. **This is the defect of D2.** |

"Page" is the `page` container (`.view`), not the window.

## What changes

### 1. The button line sticks where the page scrolls the view (D1, D3)

Styles: `css/views/batch-graph.css`, which holds the `.gview.paged` rules; `css/views/batch-dag.css`
and `css/views/batch-views.css` if the DAG or the shared `.vbar` rule needs it.

- In every paged view, that is the Graph and the DAG of a live batch and of a closed one, the whole
  `.vbar` line sticks while the page scrolls: **Recentre**, `‹ ›` where shown, −, + and full page. It
  is one line, so it sticks as one.
- It sticks **directly under** the page's own sticky bar (`.main > .head`), with no gap where cards
  show through, and never over or under that bar. The bar's height is not one constant: 58px above
  1000px of window, the height of its content at 1000px or less (50px measured on the phone, more
  when it wraps). The offset follows the real height.
- The line has an opaque ground, as wide as the view, from the existing tokens. It is above the
  cards, the arrows and the shadows, and below the page's bar, the menus, the tooltips and the CR
  panel.
- At the top of the page the line sits where it does today: same place, same height, no jump when it
  starts to stick. It leaves with the view once the view itself has scrolled past.
- Full page mode does not change: there the frame is fixed and the paged box scrolls in itself, so
  the offset for the page's bar must not apply.
- **The trap**: `position: sticky` holds to the nearest scroll container. In every paged window
  measured, the element that scrolls is `.main`, not `.app`. No element between the line and `.main`
  may become a scroll container (`overflow: clip` is safe, `hidden` and `auto` are not).

Kanban, Timeline and Gantt already keep their buttons in sight. The change must leave that true; it
adds no rule for them unless the check of C2 finds a case where the buttons leave the screen.

### 2. Centring counts the stuck line

Script: `js/views/batch-graph-layout.js`.

`regionOf` takes the readable region of a paged view from the bottom of `.main > .head` to the top of
the bottom bar. With the line stuck, the first pixels of that region are covered. The region now
starts under the stuck line, so that opening the page, **Recentre** and the kept place of the
In progress band (`centre`, `measure`, `keepAnchor`) work on what is really visible.

### 3. − and + on the Batches page at 760px of page or less (D2)

Styles: the closing `@container page (width <= 760px)` block of `css/views/batch-graph.css`. Scripts:
`js/views/batch-graph-view.js` (`zooming`), `js/model/graph-widths.js` (`ladderOf`), and
`js/views/batch-graph-state.js` or `js/views/batch-graph-layout.js` if the drawn width needs it.

- − and + show: `[data-zoom]` leaves the rule that hides it, and the `locked()` test of `zooming`
  goes. The **Narrow columns** button (`.gnarrow`) stays hidden there, as today.
- The columns follow the chosen width: the rule that forces `.bcol` to `width: 100%` goes, or holds
  only for the widest step.
- As in the project view, a column is never wider than its box, and two steps that would draw the
  same width are one. On these narrow pages the widest step is "one column fills the box". Above
  760px of page the Batches page's steps do not change.
- With no width chosen, the page opens as today: one column fills the box, **also** when the box is
  wider than the first width of 400px (a touch tablet beside the sidebar, a narrow computer window).
  At that point + is disabled, as it is in the project's Graph on a phone, and − is enabled.
- − draws narrower columns, so several projects show at once; + goes back up to one filling column.
  Each button is disabled at its end of the steps, and the column in the middle of the box keeps its
  place, as in the project view.
- The width is kept and read as it is today for this page (`batchGraphWidthMany`, and `z=` in the
  address). A width already chosen in that browser now applies on a narrow page too, where it was
  ignored.
- The other ways to zoom that go through the same `zooming` object answer there too, since the lock
  goes. No new gesture is added.
- The box still snaps from one column to the next.

### 4. Texts

- `DESIGN.md` (read first, kept true):
  - "The Batch graph's layout": the line sticks under the page's bar when the view is paged, and the
    centring runs between that line and the bottom bar.
  - "The Batch DAG": the same for its paged view.
  - "The Batches page", **Phone**: it says today that "the width buttons are hidden". It now says
    that − and + show, that one column fills the box until the user chooses, and that **Narrow
    columns** alone is hidden.
  - "The Batch views" and "The Batch page on a phone": only where a sentence is no longer true.
- `docs/chantier-web.md`: the Batches page's paragraph ("On a phone each column fills the screen…")
  and "The Graph tab" say the new behaviour. A docs picture that shows a changed view is retaken.
- No new word in the interface: the labels and tooltips of − and + exist in English and in French.

## Out of scope

- New zoom steps or ranges, and the default widths.
- The Batches page above 760px of page, which has its buttons already.
- **Narrow columns** on a phone: the answer adds − and + only, and − reaches the same thin strip.
- The Time cards tab, which has none of these buttons.
- Other tabs on the Batches page: it draws the Graph only.
- The page's own bar, the tabs line and the bottom bar; the CLI, the server and the cards.

## Evidence

Tests are in `skills/chantier/scripts/cli/tests/`: few, parametrized and fast. A check that guards a
shipped file reads that file at the head under test, not a copy.

- **C1**: In a browser, on a project's Batch page, for the Graph and the DAG, at 375x812 touch,
  1050x700 touch, 900x700 and 1100x700 with a mouse: with the page scrolled to its middle, the top of
  `.vbar` is at the bottom of `.main > .head` (within 1px), −, + and full page are inside the visible
  area, and `elementFromPoint` at the centre of each returns that button. Each enabled one works from
  there. Before the change the line is about 180px above the top of the screen.
- **C2**: Same page, for the Kanban, the Timeline and the Gantt, at the sizes of C1 plus 1400x860 and
  1400x420 with a mouse: at the top, the middle and the end of the page's scroll, the three buttons
  are in the visible area.
- **C3**: A closed batch's Graph and DAG pass C1 at 375x812.
- **C4**: With the line stuck, no card or arrow shows through it or between it and the page's bar; an
  open menu and the CR panel are drawn above it. With the page scrolled to its top, the line is where
  it was before the change. Shown by the before and after screenshots.
- **C5**: At 375x812, after opening the Graph and after **Recentre**, the middle of the In progress
  band is in the middle of the area between the bottom of the stuck line and the top of the bottom
  bar (within 2px), when the page can scroll that far.
- **C6**: Full page mode on the paged Graph and DAG, at 375x812 and 900x700: the line and the box are
  where they were before the change, and the box scrolls.
- **C7**: On the Batches page with two projects, at 375x812 touch, 1050x700 touch and 700x800 with a
  mouse, the opening and the presses match the matrix below. − and + are visible, **Narrow columns**
  is not.
- **C8**: The width chosen in C7 is still there after a reload, and `z=` follows the same rule as
  above 760px.
- **C9**: Above 760px of page, the Batches page's steps, first width and buttons are unchanged, and so
  are the project Graph's steps: the existing ladder tests pass, with expectations changed only for
  the narrow Batches page.
- **C10**: Automated tests on the shipped files: `web_batches_probe.mjs` and its Python test cover the
  steps of a narrow Batches page (capped at the box, the widest one filling it, a box under and over
  400px); `test_board_pan_web.py` or `test_board_phone.py` checks in the shipped CSS that the paged
  line sticks and that no rule hides `[data-zoom]`.
- **C11**: `scripts/web_narrow_audit.py` finds no new fault at its widths (375, 600, 760, 900, 1100).
- **C12**: `DESIGN.md` and `docs/chantier-web.md` at the head say the new behaviour, and neither says
  any more that the width buttons are hidden on a phone.
- **C13**: Screenshots before and after in the PR, per `.agents/guidelines/screenshots.guidelines.md`:
  the project's Graph scrolled down on a phone and in a narrow computer window, and the Batches page
  on a phone as it opens and after − is pressed. No image shows the username or the home folder.
- **C14**: The project's gates of `AGENTS.md` pass for this change, at the PR's head.

Matrix for C7, default against chosen width (page of 760px or less):

| Width kept in the browser | Box under 400px (phone) | Box over 400px (tablet, narrow window) |
| --- | --- | --- |
| None (default) | One column fills the box; + disabled, − enabled | One column fills the box; + disabled, − enabled |
| Chosen, narrower than the box | Columns at that width, the next one in sight; + and − enabled, − disabled at the narrowest | The same |
| Chosen, as wide as the box or wider | One column fills the box; + disabled | The same |

## Questions for the Chief of Staff

None: the answers settle the behaviour.
