# Phone: batch views take the whole screen, narrower CR column

Short name: `phone-views`. Destination: the running (paused) batch, batch-35.

## Goal

On a phone or a touch tablet, a live batch's Timeline, Gantt and Kanban (made to fill the window
under the title, the figures and the tabs by CR-621, the page not scrolling) leave the view little
room. The user wants:

1. to scroll the page down until the view takes the whole screen, then, inside it, pan both ways
   with one finger and zoom with two fingers and with the zoom buttons;
2. to leave the view by a precise, always visible point at its top;
3. on the Timeline and the Gantt, a button that collapses the left column so that only the CR's
   number (`CR-xxx`) stays.

The desktop stays as it is, but for the collapse button (point 3, see "The collapsed column").

## Decisions (from `02-answers.md`)

- **phone-views-Q1 (A).** The page scrolls: the user scrolls down, the header, the title, the
  figures and the tabs leave, the view catches the top of the screen and takes all of it. No "full
  screen" button for now.
- **phone-views-Q2 (B).** A thin bar at the top of the view, always visible, with an arrow: a drag
  from it, up or down, scrolls the page; a tap on it returns the page at once to its top (the
  header in view).
- **phone-views-Q3 (A).** The whole-screen behaviour (Q1, Q2, the two-finger zoom) is for a phone
  and a touch tablet (a narrow screen) only; the desktop stays as it is.
- **phone-views-Q4.** The left column of the Timeline and the Gantt has a collapse button.
  Collapsed by default on a phone (only "CR-xxx" stays), open by default elsewhere; the user's
  choice is kept in the browser. On a collapsed column, a tap on a CR shows a tooltip naming the
  task (the CR's title).
- **From the request (not a question).** Inside the whole-screen view, one finger pans both ways,
  two fingers zoom, and a zoom button stays; the collapse button is for the Timeline and the Gantt.
- **Settled by the Chief of Staff (implementation).** How the view catches the top of the screen,
  how a gesture is told from the page's scroll, and the exact design of the bar and the button are
  the implementation's, within the behaviour this specification states.
- **phone-views-S1 (which screens).** "Phone and touch tablet" is `(max-width: 1100px) and
  (pointer: coarse)` for the page scroll, the thin bar and the gestures; the collapsed default of
  the CR column is 760px or less. The desktop, and a narrow desktop window with a mouse, stay as
  they are.
- **phone-views-S2 (Kanban zoom).** None: the zoom (two fingers and buttons) is for the views that
  have one, the Timeline and the Gantt; the Kanban keeps no zoom.
- **phone-views-S3 (collapse button on the desktop).** The button is offered at every width on the
  Timeline and the Gantt; "open elsewhere" means open by default, not without the button.
- **phone-views-S4 (Timeline lanes with no CR number).** The lead's, the stack driver's and the QA
  drivers' lane heads, collapsed, keep their colour square alone; a tap shows their full name in the
  same tooltip.
- **phone-views-S5 (one choice or two).** One choice, shared by the Timeline and the Gantt, kept in
  the browser.
- **phone-views-S6 (tap on a collapsed CR).** The first tap shows the tooltip (the CR's title); a
  second tap on the same CR opens its folder, as a tap does today.

## What changes

All under the web client, `skills/chantier/scripts/cli/src/chantier/clients/web/` (below, `web/`).
The change reads `web/DESIGN.md` first and keeps it true (AGENTS.md).

### Which screens

- "Narrow touch screen" is one media query, written once as a constant and reused by the CSS and
  the JS: a screen at 1100px or less (the board's existing breakpoint where the PR column becomes
  a panel) whose primary pointer is coarse, `(max-width: 1100px) and (pointer: coarse)`. A phone
  (760px or less) is always inside it; a desktop window narrowed with a mouse is not, and keeps
  CR-621's behaviour unchanged (S1).
- The Graph, the time cards and a closed batch's record are untouched: they keep scrolling with the
  page.

### 1. The view takes the whole screen (narrow touch screen)

Files: `web/css/views/batch-views.css` (the three views' height, today "the page does not scroll
on these tabs"), `web/css/shell.css` (on a phone `.app` is the scroller and `.main` is static),
`web/js/views/batch.js` (the `.batch.fill` page, `FILL_TABS`, `narrow()`).

- On a narrow touch screen the page scrolls again on these three tabs: the title, the figures, the
  tabs and the PR panel stay above the view, in the page's flow, and the view's frame (the thin bar,
  the line above the box and the box) is exactly as tall as the visible viewport less the phone's
  bottom bar (`100dvh` and `--bar-height`, never `100vh`; the shell's rule). Scrolling the page
  down by the height of what is above brings the view's top to the screen's top, where it fills the
  whole screen down to the bottom bar.
- The view catches the top: once the user has scrolled near it, the page settles with the view's top
  at the screen's top (and, scrolled back up, settles at the page's top), so the view is never left
  half in. The means are the implementation's (for instance a proximity scroll snap on the page's
  scroller with the view's frame as a snap point); they must not jump while the user's finger is
  down and must honour `prefers-reduced-motion` (no smooth scroll then).
- The phone's browser toolbar that shows and hides while scrolling must not leave the view taller
  or shorter than the screen: the height follows the visible viewport (`dvh`) in both toolbar
  states.
- The breadcrumb bar (`.head`, sticky) must not cover the view when it is at the top: while the
  view takes the screen, nothing of the page's chrome but the phone's bottom bar is drawn over or
  above it.
- A redraw (a live update, a tab change between the three views) keeps the page's scroll and the
  box's scroll (`data-scroll`, `js/core/paint.js`), so a live batch does not throw the user out of
  the whole-screen view. A move to another view or project still goes to the top (`js/main.js`).
- The view's floor (200px) and the PR panel's open height stay as CR-621 set them.

### 2. The thin bar: the one way out

Files: `web/js/views/batch.js` (or a small module beside it), `web/css/views/batch-views.css`,
`web/js/i18n/en-batch.js` and `fr-batch.js`.

- On a narrow touch screen, a thin bar is the top edge of each of the three views' frame, above the
  line with the hint and the buttons, always visible (it is the first thing of the frame, so it is
  at the screen's top while the view takes the screen). It carries an arrow pointing up, and is
  tall enough to be pressed with a finger (at least the board's touch target size).
- A drag that starts on the bar, up or down, scrolls the page (the bar is not part of the box that
  pans, so a finger on it moves the page natively).
- A tap on the bar returns the page to its top at once (the header, the title, the figures and the
  tabs in view; smooth unless reduced motion is asked for).
- The bar is a `button` with an `aria-label` in English and French (a new key in
  `en-batch.js` and `fr-batch.js`, for instance `batch.view_leave`), so the keyboard and assistive
  tools reach it too.
- On the desktop (outside the narrow touch screen) no bar is drawn.

### 3. Gestures inside the box (narrow touch screen)

Files: `web/js/ui/pan.js`, `web/js/ui/pan-drag.js`, `web/js/views/batch-timeline-zoom.js` and the
Gantt's `zooming` in `web/js/views/batch-gantt.js`, `web/css/views/batch-views.css`.

- **One finger** pans the box both ways (the Timeline's canvas and the Gantt) and the Kanban's board
  sideways while each column scrolls its cards, as today: the browser's own scroll of the box. When
  the box reaches an edge, the gesture does not go on to scroll the page (no scroll chaining: the
  box contains its overscroll, for instance `overscroll-behavior: contain`); the page is moved by
  the thin bar, or by a gesture outside the box.
- **Two fingers** (a pinch) zoom the Timeline and the Gantt through each view's existing zoom
  (`zoom.by(factor, clientX)`), the instant between the two fingers staying in place, within the
  same bounds as today (from the scale at which the whole batch fits up to four times zoom 1). The
  pinch inside the box never zooms the page itself (today `pan.js` leaves "a touch screen's pinch
  to the page"; on a narrow touch screen the box now takes it, for instance with `touch-action:
  pan-x pan-y` on the box and two-pointer handling). Outside the box the page keeps the browser's
  own pinch.
- A pinch is told from a one-finger pan by the second finger; a pinch that ends with one finger
  still down goes on as a pan, with no jump.
- **The zoom buttons** (`panControls({ zoom: true })`, the line above the box) stay, on the
  Timeline and the Gantt, with the same step and bounds. The Kanban keeps no zoom, by buttons or
  by pinch (S2): a pinch on the Kanban's board is not taken by the board.
- A tap on a block, a card, a lane head, a link or a button keeps doing what it does today; a pan or
  a pinch that moved opens nothing.

### 4. The collapsed column (Timeline and Gantt, every width)

Files: `web/js/views/batch-gantt.js` (the left cell `row`, `.gt-labels` marked `data-pan-stuck`),
`web/css/views/batch-gantt.css` (`.gt-labels`), `web/js/views/batch-timeline-lanes.js` (the lane
`head`, `.lhead`, up to `HEAD_MAX` 380px), `web/css/views/batch-timeline.css` (`.lhead`),
`web/js/views/batch-gantt-tip.js` (the board's one `role="tooltip"` of the Gantt),
`web/js/core/store.js` (`pref`, `setPref`: the only writer of `localStorage`), the two i18n files.

- A button collapses and opens the left column, in the line above the box with the view's other
  controls (`.vctl`), on the Timeline and the Gantt only, at every width (S3), the desktop
  included. Its `aria-label` and `title` say what it does now
  ("Collapse the CR column" / "Show the CR titles", French with them), and it carries
  `aria-pressed` or `aria-expanded`.
- **Collapsed**, a CR's row or lane head shows the CR's chip (`CR-xxx`) only:
  - the Gantt's left cell drops line 2 (the title) and, on line 1, the state badge and the PR
    number, keeping the CR chip whole; the column becomes as narrow as the widest chip; the bars'
    rows keep their height and alignment with the cells (`batch-gantt.js` paints from the cells'
    measured places);
  - the Timeline's CR lane head (`.lhead[role="link"]`) keeps its colour square and the CR chip,
    and drops the title (`.nm`) and the badge;
  - the Timeline's plain lane heads (`.lhead.plain`: the lead, Foreman or Chief of Staff, the stack
    driver, the QA drivers) keep their colour square alone, dropping the name and the sub line
    (S4).
  - The Timeline's head column becomes as narrow as its widest collapsed head; the lanes and the
    blocks stay aligned with the heads.
- **The default**: collapsed at 760px or less (the board's phone breakpoint), open otherwise, while
  the browser holds no choice. The user's press is kept with `setPref` under one key (for instance
  `chantier.batchLabels`, values `collapsed` / `open`), read with `pref` on the next draw and the
  next visit, and then wins over the default at every width. One choice for both views (S5): a
  press on the Timeline's button collapses the Gantt's column too, and the reverse. A `localStorage` that throws or is empty (a private window) leaves the default, with no
  error.
- **The tooltip on a collapsed CR**: a tap on a collapsed CR (a Gantt row's cell, a Timeline CR lane
  head) shows a tooltip naming the task, its CR id and title, styled as the Gantt's existing tooltip
  (`batch-gantt-tip.js`, `--tip-x`, `--tip-y`), inside the box and the window; a press elsewhere
  closes it. A tap on a collapsed plain lane head of the Timeline shows its full name in the same
  tooltip (S4).
- **First tap, second tap (S6)**: on a collapsed column, the first tap on a CR shows its tooltip
  and opens nothing; a second tap on the same CR, while its tooltip shows, opens the CR's folder as
  a tap does today (`data-open`). A tap on another CR moves the tooltip to that CR (its first tap).
  A plain head opens nothing, as today. On an open column a tap opens the folder at once, as today.
  The keyboard keeps opening the folder with Enter on a focused CR head at either width. With a
  mouse, hovering shows the same title (the existing `title` attribute is enough) and a click
  opens the folder as today.
- Open, the column is exactly as today (CR-622's rows: chip, badge, PR, title; the Timeline's
  heads up to 380px).
- The zoom keeps working with either width: the Gantt's zoom already keeps its labels' width and
  measures `.gt-labels` at each use; the left and right steps already subtract the stuck column's
  width (`step` in `pan.js`).

### 5. Words and the design file

- `web/js/i18n/en-batch.js` and `fr-batch.js`: the new keys (the bar's label, the collapse button's
  two labels, and the hint's words if they change), present in both languages.
- `web/DESIGN.md`: "The Batch views: height, navigation and zoom" says the narrow touch screen's
  whole-screen view, the thin bar, the gestures (one finger, two fingers, no scroll chaining) and
  the media query; "The Batch Timeline" and "The Batch Gantt" say the collapse button, its default,
  its kept choice and the tooltip on a tap; "The Batch page on a phone" points to them. The
  sentence "the page does not scroll" is narrowed to the desktop.

## Out of scope

- A "full screen" button or the Fullscreen API (Q1: not for now).
- The Graph, the time cards, a closed batch's record, and every other page of the board.
- Any change on the desktop but the collapse button (Q3).
- A zoom of the Kanban (S2).
- The server, the CLI, the cards and the protocol: none changes.

## Evidence

- **Shipped-file tests** (pytest, reading the files at the head under test, never a copy), added to
  `skills/chantier/scripts/cli/tests/test_board_pan_web.py` and `test_board_phone.py`, few and
  parametrized:
  - the narrow-touch media query is defined once and used by `batch-views.css` and the JS that binds
    the gestures;
  - on that query the three views' frame is sized from `dvh` and `--bar-height`, and no sheet of the
    views uses `100vh` (the existing check stays);
  - the box contains its overscroll and takes the pinch (`overscroll-behavior` and `touch-action` in
    the views' sheet under that query);
  - `pan.js` (or its touch module) handles a two-pointer pinch into `zoom.by`, and the Gantt and the
    Timeline still pass a `zoom` to `bindPan`;
  - each of the three views draws the thin bar as a `button` with an `aria-label`, and the Timeline
    and the Gantt draw the collapse button; the Kanban draws none;
  - the collapse choice goes through `pref` / `setPref` in `js/core/store.js` (no other module
    writes `localStorage`, the existing rule) and its default reads the 760px breakpoint;
  - every new word key is in `en-batch.js` and `fr-batch.js`;
  - `DESIGN.md` names the thin bar, the pinch, the collapse button and its kept choice.
- **By hand, on a phone-sized touch emulation** (Chromium device emulation, 375x812, touch on), the
  Verifier proves on the demo (`docs/demo/`): scrolling down brings each of the three views to fill
  the screen to the bottom bar; one finger pans the box both ways and stops at its edge without
  moving the page; a pinch zooms the Timeline and the Gantt and not the page; the zoom buttons
  work; a tap on the thin bar returns to the header and a drag on it scrolls the page; the collapse
  button narrows the column to the CR chips (the Timeline's plain heads to their colour square),
  the choice survives a reload and holds on the other view, a first tap on a collapsed CR shows its
  title without opening it and a second tap opens its folder, and a tap on a collapsed plain head
  shows its full name. And on the desktop size (1400x860, mouse) the three views are as on the base
  but for the collapse button.
- **Screenshots** (`.agents/guidelines/screenshots.guidelines.md`): before and after with
  `just docs-screenshots-pr`, views `batch-timeline,batch-gantt` and the Kanban tab, phone and
  laptop variants, in the PR's Deliverables; on the phone, the after shows the view scrolled to take
  the whole screen and the collapsed column.
- `just check` green on the three systems (the PR's `check` jobs); the long gate `scenario` is owed
  as for any change to the CLI's package (the web client ships in it).

## Questions for the Chief of Staff

None. The six questions of the first draft are settled in `02-answers.md` (phone-views-S1 to S6)
and stated above.
