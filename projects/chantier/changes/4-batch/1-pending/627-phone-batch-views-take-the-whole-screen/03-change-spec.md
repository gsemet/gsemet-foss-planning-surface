# Phone: batch views take the whole screen

Short name: `phone-views`. Destination: the running (paused) batch, batch-35, after
`column-collapse` (`1-inbox/timeline-and-gantt-a-button-collapses-th`), which goes first
(phone-views-Q5).

## Goal

On a phone or a touch tablet, a live batch's Timeline, Gantt and Kanban (made to fill the window
under the title, the figures and the tabs by CR-621, the page not scrolling) leave the view little
room. The user wants:

1. to scroll the page down until the view takes the whole screen, then, inside it, pan both ways
   with one finger and zoom with two fingers and with the zoom buttons;
2. to leave the view by a precise, always visible point at its top.

The desktop stays as it is. The collapsible CR column the user also asked for is the CR
`column-collapse`, not this one.

## Decisions (from `02-answers.md`)

- **phone-views-Q1 (A).** The page scrolls: the user scrolls down, the header, the title, the
  figures and the tabs leave, the view catches the top of the screen and takes all of it. No "full
  screen" button for now.
- **phone-views-Q2 (B).** A thin bar at the top of the view, always visible, with an arrow: a drag
  from it, up or down, scrolls the page; a tap on it returns the page at once to its top (the
  header in view).
- **phone-views-Q3 (A).** The whole-screen behaviour (Q1, Q2, the gestures) is for a phone and a
  touch tablet (a narrow screen) only; the desktop stays as it is.
- **From the request (not a question).** Inside the whole-screen view, one finger pans both ways,
  two fingers zoom, and a zoom button stays.
- **Settled by the Chief of Staff (implementation).** How the view catches the top of the screen,
  how a gesture is told from the page's scroll, and the exact design of the bar are the
  implementation's, within the behaviour this specification states.
- **phone-views-S1 (which screens).** "Phone and touch tablet" is `(max-width: 1100px) and
  (pointer: coarse)` for the page scroll, the thin bar and the gestures. The desktop, and a narrow
  desktop window with a mouse, stay as they are. (S1's second half, the column's collapsed default
  at 760px or less, moved to `column-collapse` with Q5.)
- **phone-views-S2 (Kanban zoom).** None: the zoom (two fingers and buttons) is for the views that
  have one, the Timeline and the Gantt; the Kanban keeps no zoom.
- **phone-views-S7 (touch tablet, 761 to 1100px, sidebar still shown).** The view takes the main
  area's whole height beside the sidebar, with no bar height subtracted (there is no bottom bar
  above 760px) and the breadcrumb bar scrolled away. The phone (760px or less) takes the whole
  screen down to its bottom bar.
- **phone-views-S9 (acceptance).** The Verifier proves the phone behaviour on a touch emulation and
  the PR says "not tried on a real phone"; the user tries it on their phone before their yes to
  merge.
- **phone-views-S10 (details for the writer).** Applied below: phone variants of the three tabs in
  `scripts/docs_screenshots.py`; the scroll reset on a move to another view or project covers the
  phone's scroller too (`js/main.js`); the media query is the same text in the views' sheet and in
  one JS constant, with a test that the two are equal; the bar's minimum height is a figure here
  and in `DESIGN.md`. (S10's two column details, the hover title on a collapsed head and the lane
  heads' bullet, went to `column-collapse` with Q5.)
- **phone-views-Q5 (A).** Two CRs: this one keeps the whole-screen view, the way out, the gestures,
  S1, S7 and S9; the collapsible column (Q4, S3 to S6, S8) is `column-collapse`, which goes first.
  This specification has no column section, test, screenshot or `DESIGN.md` line of its own; its
  work starts from the main branch with `column-collapse` merged (or, in a stack, on top of it),
  and keeps that CR's button in the line above the box working on a narrow touch screen.

## What changes

All under the web client, `skills/chantier/scripts/cli/src/chantier/clients/web/` (below, `web/`).
The change reads `web/DESIGN.md` first and keeps it true (AGENTS.md).

### Which screens

- "Narrow touch screen" is one media query, `(max-width: 1100px) and (pointer: coarse)` (1100px is
  the board's existing breakpoint where the PR column becomes a panel, `css/views/batch.css`). Its
  text is written once in the JS, as one exported constant (for instance `NARROW_TOUCH` in a small
  module beside `js/views/batch.js`), read with `matchMedia`, and the same text appears in
  `css/views/batch-views.css`'s `@media` rule; a test reads both shipped files and proves the two
  texts equal (S10).
- A phone (760px or less) is always inside it; a touch tablet from 761 to 1100px is inside it with
  the sidebar still shown (S7); a desktop window narrowed with a mouse is not, and keeps CR-621's
  behaviour unchanged (S1).
- The Graph, the time cards and a closed batch's record are untouched: they keep scrolling with the
  page.

### 1. The view takes the whole screen (narrow touch screen)

Files: `web/css/views/batch-views.css` (the three views' height, today "the page does not scroll
on these tabs"), `web/css/shell.css` (above 760px `.main` is the scroller, sticky at `100dvh`; at
760px or less `.app` is the scroller and `.main` is static), `web/js/views/batch.js` (the
`.batch.fill` page, `FILL_TABS`, `narrow()`), `web/js/main.js`.

- On a narrow touch screen the page scrolls again on these three tabs: the title, the figures, the
  tabs and the PR panel stay above the view, in the page's flow, and the view's frame (the thin bar,
  the line above the box and the box) is exactly as tall as the scroller's visible height:
  - on a phone (760px or less), the visible viewport less the phone's bottom bar (`100dvh` and
    `--bar-height`, never `100vh`; the shell's rule);
  - on a touch tablet (761 to 1100px), the main area's whole height beside the sidebar (`100dvh`,
    no bar subtracted, S7).
  Scrolling the page down by the height of what is above brings the view's top to the scroller's
  top, where it fills the whole screen (the phone down to its bottom bar; the tablet the whole main
  area beside the sidebar).
- The view catches the top: once the user has scrolled near it, the page settles with the view's top
  at the scroller's top (and, scrolled back up, settles at the page's top), so the view is never left
  half in. The means are the implementation's (for instance a proximity scroll snap on the page's
  scroller with the view's frame as a snap point); they must not jump while the user's finger is
  down and must honour `prefers-reduced-motion` (no smooth scroll then).
- The phone's browser toolbar that shows and hides while scrolling must not leave the view taller
  or shorter than the screen: the height follows the visible viewport (`dvh`) in both toolbar
  states.
- The breadcrumb bar (`.head`, sticky at the top of the scroller) must not cover the view when it is
  at the top: on both the phone and the tablet it scrolls away with the page on these tabs (S7), so
  that while the view takes the screen nothing of the page's chrome but the phone's bottom bar (and
  the tablet's sidebar beside it) is drawn over or above it.
- A redraw (a live update, a tab change between the three views) keeps the page's scroll and the
  box's scroll (`data-scroll`, `js/core/paint.js`), so a live batch does not throw the user out of
  the whole-screen view.
- A move to another view or project still goes to the top on every screen: `draw` in `js/main.js`
  today resets `$('.main').scrollTop` only, which is not the scroller at 760px or less; it resets
  the phone's scroller (`.app`) too (S10).
- The view's floor (200px) and the PR panel's open height stay as CR-621 set them.

### 2. The thin bar: the one way out

Files: `web/js/views/batch.js` (or the small module beside it), `web/css/views/batch-views.css`,
`web/js/i18n/en-batch.js` and `fr-batch.js`.

- On a narrow touch screen, a thin bar is the top edge of each of the three views' frame, above the
  line with the hint and the buttons, always visible (it is the first thing of the frame, so it is
  at the screen's top while the view takes the screen). It carries an arrow pointing up.
- Its height is at least **32px**, the whole width of the frame (above WCAG 2.5.8's 24px minimum
  target, thin enough to leave the view its room); the figure is stated in `DESIGN.md` too (S10).
- A drag that starts on the bar, up or down, scrolls the page (the bar is not part of the box that
  pans, so a finger on it moves the page natively).
- A tap on the bar returns the page to its top at once (the header, the title, the figures and the
  tabs in view; smooth unless reduced motion is asked for).
- The bar is a `button` with an `aria-label` in English and French (a new key in `en-batch.js` and
  `fr-batch.js`, for instance `batch.view_leave`), so the keyboard and assistive tools reach it too.
- Outside the narrow touch screen no bar is drawn.

### 3. Gestures inside the box (narrow touch screen)

Files: `web/js/ui/pan.js`, `web/js/ui/pan-drag.js`, `web/js/views/batch-timeline-zoom.js` and the
Gantt's zoom in `web/js/views/batch-gantt.js`, `web/css/views/batch-views.css`.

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
- A tap on a block, a card, a lane head, a link or a button keeps doing what it does today
  (`column-collapse`'s first and second tap on a collapsed CR included); a pan or a pinch that
  moved opens nothing.

### 4. Words, the design file and the screenshots

- `web/js/i18n/en-batch.js` and `fr-batch.js`: the new keys (the bar's label, and the hint's words
  if they change), present in both languages.
- `web/DESIGN.md`: "The Batch views: height, navigation and zoom" says the narrow touch screen's
  whole-screen view (the phone to its bottom bar, the tablet the main area beside the sidebar), the
  catch at the top, the thin bar and its 32px minimum height, the gestures (one finger, two
  fingers, no scroll chaining, no Kanban zoom) and the media query; its sentence "the page does not
  scroll" is narrowed to outside the narrow touch screen. "The Batch page on a phone" points to it.
- `scripts/docs_screenshots.py`: `tab()` shoots at pc size only today ("a phone opens on the Graph
  tab"); it gains phone variants of the Timeline, the Gantt and the Kanban (a Kanban step beside
  `batch-timeline` and `batch-gantt`, since `STEPS` has none), the phone shot taken with the page
  scrolled so that the view takes the whole screen (S10).

## Out of scope

- The collapsible CR column, its button, default, kept choice and tooltip: `column-collapse`.
- A "full screen" button or the Fullscreen API (Q1: not for now).
- The Graph, the time cards, a closed batch's record, and every other page of the board.
- Any change on the desktop, a narrow desktop window with a mouse included (Q3, S1).
- A zoom of the Kanban (S2).
- The server, the CLI, the cards and the protocol: none changes.

## Evidence

- **Shipped-file tests** (pytest, reading the files at the head under test, never a copy), added to
  `skills/chantier/scripts/cli/tests/test_board_pan_web.py` and `test_board_phone.py`, few and
  parametrized:
  - the narrow-touch media query's text in the JS constant equals the text of the `@media` rule in
    `css/views/batch-views.css`, and the JS that binds the gestures and draws the bar reads that
    constant;
  - under that query the three views' frame is sized from `dvh` (and `--bar-height` at 760px or
    less), and no sheet of the views uses `100vh` (the existing check stays);
  - the box contains its overscroll and takes the pinch (`overscroll-behavior` and `touch-action` in
    the views' sheet under that query);
  - `pan.js` (or its touch module) handles a two-pointer pinch into `zoom.by`, and the Gantt and the
    Timeline still pass a `zoom` to `bindPan`; the Kanban passes none;
  - each of the three views draws the thin bar as a `button` with an `aria-label`, and its sheet
    gives it a minimum height of at least 32px;
  - `js/main.js` resets the phone's scroller as well as `.main` on a move to another view or project;
  - every new word key is in `en-batch.js` and `fr-batch.js`;
  - `DESIGN.md` names the thin bar with its 32px, the pinch and the narrow-touch media query.
- **By hand, on touch emulations** (Chromium device emulation, touch on, coarse pointer), the
  Verifier proves on the demo (`docs/demo/`), at the pushed head:
  - phone, 375x812: scrolling down brings each of the three views to fill the screen to the bottom
    bar, with no breadcrumb bar over it; the view settles at the top rather than half in; one
    finger pans the box both ways and stops at its edge without moving the page; a pinch zooms the
    Timeline and the Gantt and not the page, and does nothing on the Kanban's board; the zoom
    buttons work; a tap on the thin bar returns to the header and a drag on it scrolls the page; a
    live update does not move the page or the box; a move to another view starts at the top;
  - touch tablet, 1024x768: the view takes the main area's whole height beside the sidebar, the
    breadcrumb bar scrolled away, with the same bar and gestures;
  - desktop, 1400x860 with a mouse, and a 1000px-wide desktop window with a mouse: the three views
    are as on the base, with no bar.
  The PR says "not tried on a real phone" (S9); the user tries it on their phone before their yes to
  merge.
- **Screenshots** (`.agents/guidelines/screenshots.guidelines.md`): before and after with
  `just docs-screenshots-pr`, views `batch-timeline,batch-gantt` and the new Kanban step, phone and
  laptop variants, in the PR's Deliverables; on the phone, the after shows the view scrolled to take
  the whole screen with the thin bar at its top.
- `just check` green on the three systems (the PR's `check` jobs); the long gate `scenario` is owed
  as for any change to the CLI's package (the web client ships in it).

## Questions for the Chief of Staff

None. The points left open by the earlier drafts are settled in `02-answers.md` (phone-views-S1,
S2, S7, S9, S10, Q5) and stated above.
