# Batch views: fill the window, pan and zoom without a sideways wheel

## Goal

On the Batch page of the web board, the owner wants to move sideways through the three wide views (Timeline,
Gantt and Kanban) without a horizontal wheel. That should work with a mouse, a trackpad, the keyboard
or a phone. The owner also wants to zoom the two time views in and out. The three views fill the
window's height under the figures and the tabs, and they scroll inside. So their sideways scroll bar
and the swipe are always within reach.

The owner's request is in `intake/request.md` and the decisions are in `02-answers.md`. This CR holds the
navigation half only (views-Q7). The Gantt half (rows, colours by agent, tooltip) is the CR
`batch-gantt-rows-colours-tooltip`, which is stacked on this one.

## What changes

All of it is in the web client, `skills/chantier/scripts/cli/src/chantier/clients/web/`. The paths below
are relative to it. The change reads `DESIGN.md` first and keeps it true (`AGENTS.md`). There is no
server, protocol, record, CLI or card change.

### 1. The three views fill the window's height (views-Q4, Q8 A, Q6)

- **What the view holds.** On the Timeline, Gantt and Kanban tabs, the open view takes all the height
  that the main area (`.main`) leaves under the title row, the figures (`.batch .bhead`) and the tab bar
  (`.batch .tabs`). On a phone it ends at the top of the bottom bar (`.bnav`, through `--bar-height`).
  This holds on a computer and on a phone.
- **No page scroll.** The page does not scroll on these three tabs (views-Q8 A). The view scrolls
  inside, and nothing of the page is drawn under it. So the view's sideways scroll bar sits at the
  bottom of the window.
- **The boxes.** Each view's box is the one that scrolls:
  - the Timeline's `[data-scroll="timeline"]` in `.tl` (`js/views/batch-timeline.js`);
  - the Gantt's `.gscroll[data-scroll="gantt"]` (`js/views/batch-gantt.js`);
  - the Kanban's `.bkanban .board` (`js/views/batch-kanban.js`).
- **How the height is made.** The height comes from the shell's own frame: the `100dvh` rule of
  `css/shell.css` and `.main`. It is set in `css/views/batch.css` and the views' own sheets, with tokens
  only (DESIGN.md "Tokens"), never `100vh`. It follows the pattern DESIGN.md "The shell's height" already
  sets for Triage (`.view:has(> .triage)`).
- **The Kanban's box** scrolls sideways only. Its columns scroll up and down in themselves (`.kanban
  .column`, `max-height: 100%`), as Triage's do.
- **The PR column at 1100 px or less** (views-Q6). Today, below 1100 px (`@media (max-width: 1100px)`
  in `css/views/batch.css`), the PR column (`.prcol`, `prsBlock` in `js/views/batch.js` and
  `js/views/batch-prs.js`) drops below the open tab. On these three tabs it becomes **a collapsible panel
  above the view, closed by default**:
  - Its header line, with the PR count, opens and closes it.
  - Open, it takes its room above the view, and the view takes what is left.
  - Nothing is under the view.
  - Above 1100 px the PR column stays beside the view, as today. A closed batch has no PR column
    (`.bwrap.one`), as today.
- **The lines under the views today.** Three lines sit under the views today: the Gantt's hint
  `batch.hover`, the Timeline's hint `batch.tl_hint` and the Timeline's read-out
  (`.readout[data-key="tl-readout"]`). They move into the view's frame, as one line above the box. The
  read-out keeps `aria-live="polite"`. The hints stay words on that line; they do not move into the
  buttons' `title` (settled by the Chief of Staff, `02-answers.md`).
- **What is unchanged.** The Graph and the time cards tabs keep today's layout: the page scrolls there,
  and the PR column sits beside the view or below it.

### 2. Sideways navigation on the three views

The three boxes of §1 share the same means, in one new module, `js/ui/pan.js`:

- **The binding.** Each view binds the module from its `mount` and releases it in its cleanup.
  - The Timeline and the Gantt have a module (`mount`/`after`) today.
  - The Kanban has none: `tabModule` in `js/views/batch.js` returns null for `kanban`, and `kanbanBlock`
    is pure. The Kanban gains a binding of its own, either a small module that `tabModule` returns or a
    binding in `batch.js`'s `mount`. The choice is the implementer's.
- **Drag the background to pan** (request: yes).
  - With a mouse or a pen, press on the box's background and move to scroll the box. The background is
    anything that is not a block, a card, a row, a link or a button. The cursor is `grab`, then
    `grabbing`.
  - A drag past a few pixels opens nothing on release: no click goes through.
  - A touch is never captured. A finger keeps the browser's own scroll.
- **Left and right buttons** (request: yes).
  - Each view has one small control group, using the chip in its button form (`tag off`, as `.tl-jump`).
    Each button has an i18n `aria-label` and `title`.
  - A press scrolls the box by most of its visible width. The scroll is smooth unless
    `prefers-reduced-motion`.
  - A button at the end it points to is disabled.
  - The two buttons are **hidden when there is nothing to scroll sideways** (critic finding 5). Examples
    are the Kanban at 761 px or more, where its columns share the width (`flex: 1 1 0`), and the Gantt
    at zoom 1. The zoom buttons (§3) stay shown on the Timeline and the Gantt.
- **The keyboard arrows** (request: yes).
  - The box becomes one tab stop (`tabindex="0"`) with an i18n `aria-label`.
  - While the box itself holds the focus, Left and Right scroll it as the buttons do.
  - Where an arrow already has a meaning, it keeps it. In the Timeline, on a block or a lane head
    (`[data-nav]`), the arrows still move between blocks and heads (DESIGN.md "The Batch Timeline").
  - The tab bar's own Left and Right still move between tabs (`js/views/batch.js`).
- **Shift + wheel scrolls sideways** (views-Q3). This works on every browser: the module turns a
  vertical wheel delta, with Shift held over the box, into a sideways scroll.
- **A bare vertical wheel is never turned sideways** (critic finding 6). A horizontal wheel delta (a
  trackpad's sideways swipe, a tilt wheel) scrolls sideways as it does today.
- **On a phone, a sideways swipe scrolls the view.**
  - The box keeps `touch-action` open to horizontal pans, and nothing in the view stops a touch move.
  - The view's height (§1) puts the box under the finger.
  - The owner's failing swipe was not reproduced, and its view was not named (request). The CR's proof
    is the swipe check of the Evidence section.
- **Redraws.** A live redraw keeps the scroll place (DESIGN.md "A redraw keeps the place";
  `data-scroll` names the Timeline's and the Gantt's boxes). The Timeline still opens on "now" the first
  time it is drawn in a page load (`toNow`). Its "now →" chip (`.tl-jump`) stays.

### 3. Zoom in and out, on the Timeline and the Gantt (views-Q3)

- **Buttons.** Zoom in and zoom out sit in the view's control group (§2), on the Timeline and the
  Gantt.
- **Ctrl + wheel zooms, and so does a trackpad pinch** (the browsers send a pinch as a wheel with Ctrl).
  - Over the box, the module cancels the event (`preventDefault` on a non-passive `wheel` listener), so
    the page's own browser zoom does not start there.
  - Safari sends a trackpad pinch as `gesture*` events. That path is also handled, for a trackpad only,
    and it is said unproved (critic finding 2).
- **On a phone, the buttons zoom the view.** A phone's two-finger pinch stays the browser's own (critic
  finding 2), and the wheel is not needed there (request).
- **The Timeline's zoom** changes its scale: `PX_PER_MIN`, 12 px a minute today, in
  `js/model/timeline.js`.
  - Zoom 1 is today's scale.
  - The fixed widths that are not time keep their pixels: `FOLD_W`, the 150 px fold; `TINY`, `PIP` and
    `PIP_MANY`; `PAD`; `AIR`.
- **The Gantt's zoom** widens its time area beyond the box's width.
  - Today the axis spans the area in percent: `scaleOf` in `js/views/batch-gantt.js`, and
    `grid-template-columns: 240px minmax(400px, 1fr)` in `css/views/batch-gantt.css`, which is 220 px at
    700 px or less.
  - At zoom 1 the time area fits the box, as today.
- **The anchor.** The instant under the pointer stays in place for Ctrl + wheel and a pinch. The instant
  at the box's middle stays in place for the buttons.
- **The bounds** (settled by the Chief of Staff). The zoom runs from the scale at which the whole batch
  fits the box, up to four times today's scale.
  - For the Gantt, "whole batch fits" is zoom 1.
  - For a Timeline whose whole batch is already narrower than the box at 12 px a minute, the lowest zoom
    is zoom 1.
  - A button at its bound is disabled.
- **What is kept.** The zoom is kept per view for the page load, across live redraws and tab changes. A
  reload starts at zoom 1.
- **No zoom on the Kanban** (settled by the Chief of Staff). It has no time scale. It gets the pan means
  of §2 only.

### 4. Words, design file, sheets

- **New i18n keys** go in `js/i18n/en-batch.js` and `js/i18n/fr-batch.js`, both together (DESIGN.md
  "Words"). They are:
  - the four buttons' labels;
  - the box's label;
  - the PR panel's open and close label.
- **The hints say how to pan and zoom.**
  - `batch.tl_hint` is in `js/i18n/en-batch.js` and `fr-batch.js`.
  - `batch.hover` is in `js/i18n/en.js` and `js/i18n/fr.js` (line ~204), not in the `-batch` files
    (critic finding 10).
  - The Gantt CR words `batch.hover` again for its tooltip.
- **`DESIGN.md`** gains a new section, "The Batch views: height, navigation and zoom" (§1 to §3). It
  restates the passages this CR makes false (critic finding 9):
  - "The Batch Timeline", "The keyboard: one tab stop": the scroll box is now a second tab stop, and the
    arrows pan there. Its "12px a minute" becomes the scale at zoom 1. "The read-out under the view"
    follows §1.
  - "The shell's height": its last sentence names only Triage as a view that is as tall as the main
    area. The Timeline, Gantt and Kanban tabs join it.
  - "The Batch page on a phone": "The open tab comes right below the figures, and the PR column below
    the open tab (from 1100px down already…)" becomes "the PR column is a collapsible panel above the
    view, closed by default", on these three tabs.
- **Sheets.** A new sheet, if any, is linked in `index.html`.

## Decisions of `02-answers.md`, each kept

- views-Q3: Shift + wheel scrolls sideways, and Ctrl + wheel and the trackpad pinch zoom: §2, §3.
- views-Q4: the three views fill the window height, on a computer and a phone, with nothing under them,
  and scroll inside: §1.
- views-Q5: this CR is specified for the running batch, batch-35.
- views-Q6: the PR column at 1100 px or less becomes a collapsible panel above the view, closed by
  default: §1.
- views-Q7: the work is split into two CRs, navigation first (this one), with the Gantt CR stacked on
  it: Goal, Out of scope.
- views-Q8 A: the view takes what is left under the figures and the tabs, and the page does not scroll
  on these three tabs: §1.
- Settled by the Chief of Staff:
  - The arrows keep their Timeline meaning on a block or lane head, and pan on the focused box: §2.
  - Zoom runs from "whole batch fits" to four times today's scale: §3.
  - There is no zoom on the Kanban: §3.
  - The end mark and the cross keep their state colours: Gantt CR, not here.
  - The hints and the Timeline's read-out become one line at the top of the view's frame, and the
    draft's other choices stand: §1.
- Critic findings:
  - Finding 2 (the phone pinch stays the browser's; the Safari gesture path is trackpad only and
    unproved): §3.
  - Finding 3 (the cancelled event is the proof): Evidence.
  - Finding 4 (the checks start from a place that can move): Evidence.
  - Finding 5 (the buttons are hidden with nothing to scroll): §2.
  - Finding 6 (a bare vertical wheel is never turned sideways): §2, Evidence.
  - Finding 9 (the three DESIGN.md passages are restated): §4.
  - Finding 10 (the Kanban's binding, the box scrolls sideways only, `batch.hover` in `en.js`/`fr.js`):
    §1, §2, §4.
  - Finding 7 (the tooltip on hover and tap) and finding 8 (the folder chip) are the Gantt CR's.
- From the request:
  - drag the background: yes;
  - left and right buttons with the arrows and zoom: yes;
  - the modifier wheel is not needed on a phone;
  - no minimap.

## Out of scope

- The Gantt's rows, its colours by agent, its tooltip, its end mark and cross, and the folder chip: the
  CR `batch-gantt-rows-colours-tooltip`, stacked on this one.
- A minimap (request: no).
- Zoom on the Kanban.
- A phone's two-finger pinch of the page, and the page-wide browser zoom.
- The Graph and the time cards tabs, the PR column's content, and the other pages.
- Any server, protocol, record or CLI change.

## Evidence

- **`just check` is green.** This covers Biome over the web client and the design test
  `tests/test_board_design.py`.
- **A shipped-files test.** It goes in `skills/chantier/scripts/cli/tests/`, beside
  `test_board_timeline_web.py`, and reads the files at the head under test. It checks that:
  - `js/ui/pan.js` exists, listens to `wheel` non-passively and handles Shift and Ctrl;
  - the Timeline, the Gantt and the Kanban bind it;
  - every new `batch.*` key the views use is in both `en-batch.js` and `fr-batch.js`, and `batch.hover`
    is in both `en.js` and `fr.js`;
  - no sheet of the change uses `100vh`;
  - `DESIGN.md` holds the new section and the three restated passages.
- **A browser check.** It uses Playwright, as `scripts/docs_screenshots.py` drives it, on the demo with
  the clock fixed. It covers the three views at laptop size (1400x860) and phone size (375x812):
  - The view's box ends at the window's bottom, or on a phone at the top of the bottom bar. The page's
    own scroll stays 0, and nothing is drawn under the box.
  - At 1000 px wide, the PR panel is above the view and closed by default. Opening it leaves the view's
    box ending at the same bottom.
  - **The scroll checks each start from a place that can move** (critic finding 4):
    - The Timeline goes leftward from "now", where its right button is disabled.
    - The Gantt is checked after a zoom in, because at zoom 1 it does not overflow and its left and
      right buttons are hidden.
    - The Kanban is checked at phone size only. At 761 px or more its left and right buttons are hidden.
  - From those places, each of these moves the box's `scrollLeft` in its direction: a mouse drag on the
    background, a left or right button press, the arrow on the focused box, Shift + wheel (a vertical
    delta) and a touch swipe (phone, touch emulated).
  - **A bare vertical wheel** (a vertical delta, no modifier) leaves `scrollLeft` unchanged (critic
    finding 6).
  - **Ctrl + wheel over the box** is cancelled: the event's `defaultPrevented` is true (critic finding
    3). The zoom buttons and Ctrl + wheel widen the Timeline's and the Gantt's canvas, and the instant
    under the pointer stays in place.
  - The trackpad pinch, and Safari's gesture path in particular, are not proved by this evidence. The
    PR says so (critic findings 2 and 3).
- **Screenshots before and after** (`.agents/guidelines/screenshots.guidelines.md`): run
  `just docs-screenshots-pr <out> <checkout> batch,batch-timeline,batch-gantt` at laptop and phone size,
  and put them in the PR's Deliverables.

- **The lines' place.** The browser check also finds the hint line and, on the Timeline, the read-out
  above the box, inside the view's frame, and nothing of the page under the box.

## Open questions for the Chief of Staff

None.
