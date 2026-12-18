# Batch views: full page, zoom in the address, arrow origins

## Goal

After batch-36 the user tested the new Chantier Web views and asked for three things:

1. **Enlarge a view.** Any view that zooms can take the whole window (the view alone, no sidebar, no
   menu), and from there the browser's full screen.
2. **Keep the zoom in the address.** A reload or a shared link opens the view at the zoom it had.
3. **See where a vertical arrow comes from.** On the Batch page, several vertical dependency arrows
   cross the page, and each one's origin (the CR it waits for) is far below or off screen and
   unmarked. Each arrow gets a dot at its origin and a pill with the origin CR's number, and the
   pill stays in view when the origin is not.

## Decisions (from `02-answers.md`)

- **Q1.** The full-page button and the zoom in the address apply to every view that zooms, with
  the same rule in each: the Timeline, the Batch graph and the Gantt, and the Kanban too, because
  it zooms. The Batch graph appears on two pages: the Batch page's Graph tab and the Batches page.
  Both get it, since one view draws both (`js/views/batch-graph-view.js`).
- **Q2.** Two levels. The first is a **full page**: the view alone in the window, with no sidebar.
  A button and Escape bring back the normal page. From the full page, a second button goes on to
  the **browser's full screen**.
- **Q3.** A vertical arrow's origin gets a **dot** on the row the arrow leaves and a **pill** with
  the number of the CR it leaves from. The pill shows even when that row is off screen. No hover
  highlight is added.

## What changes

All files below are under `skills/chantier/scripts/cli/src/chantier/clients/web/` (the web
client). The change reads its `DESIGN.md` first and keeps it true (`AGENTS.md`).

### 1. Full page, then the browser's full screen

The views that zoom and their frames:

| View | Module | Frame |
| --- | --- | --- |
| Timeline | `js/views/batch-timeline.js` | `.vframe` |
| Gantt | `js/views/batch-gantt.js` | `.vframe.gt-frame` |
| Kanban | `js/views/batch-kanban.js` | its frame and control bar |
| Batch graph, Batch page and Batches page | `js/views/batch-graph-view.js` | `.gframe` and its `.vbar` |

Each of these views has one control group built by `panControls()` (`js/ui/pan.js`).

- **The full-page button.** `panControls()` gains one button for every view that zooms, in the same
  `tag off` style as the group's other buttons, last in the group. It is a real `<button>` with
  `aria-pressed`, and an `aria-label` and `title` that say what a press does: "Show the view on the
  whole page", then, once pressed, "Back to the page".
- **Full page.** The view's frame (its control bar and its box) covers the whole window, above the
  sidebar, the breadcrumb bar, the phone's top bar and bottom bar, the page's title, the figures,
  the tabs and the PR column. These stay where they were, under it. The shell's height rule still
  holds: the frame is `100dvh`, never `100vh`. The view keeps its zoom and its scroll place, and the
  box takes the new size the way it takes a resize today. Each view's own means keep working
  unchanged: pan, zoom, the CR column, selecting runs, the read-out, and the tooltips. A click that
  opens a CR's folder opens the file panel above the full page.
- **Leaving the full page.** The same button, pressed again, or Escape. In `closeInnermost()`
  (`js/main.js`) Escape closes the menu, the journal, the selection, the panel and the help topic
  first, as today, and leaves the full page after them. Where it falls relative to the Timeline's
  picked runs is question 2 below. A change of tab, view, project or batch leaves the full page too.
- **The browser's full screen.** In the full page only, a second button, "Browser full screen", next
  to the full-page button, calls the Fullscreen API on the view's frame. Browser full screen is
  only reached from the full page. Leaving it (the browser's Escape, or the same button, then
  labelled "Leave browser full screen") returns to the full page, not to the normal page. The
  button follows `document.fullscreenchange`. It is hidden where the browser offers no full screen
  (`document.fullscreenEnabled` false, as on an iPhone's Safari). A refused request leaves the page
  in the full page, with no error shown.
- **Widths.** Both buttons show at every width, the narrow touch screen included. On that screen
  the full page also drops the thin "back to the top" bar (`leaveBar()`), which has no use there.
- **Words.** The four labels are new i18n keys in `js/i18n/en-batch.js` and `js/i18n/fr-batch.js`.
- **Look.** No new colour, size or token. The full-page frame's ground is `--panel`.

### 2. The zoom in the address

`js/core/router.js` is the one module that writes the address, with the store. It gains one key,
**`z=`**, the shown view's zoom, written only when it differs from the view's default. The key is
read and written for:

| Page | Tabs | Value |
| --- | --- | --- |
| Batch | `t=timeline` | the factor of `js/views/batch-timeline-zoom.js` (1 = 12px a minute) |
| Batch | `t=gantt` | the factor of `batch-gantt.js`'s `zooming`, 1 to 4 |
| Batch | `t=kanban` | the percentage of `js/views/batch-kanban-zoom.js`, 50 to 150 |
| Batch and Batches | `t=graph` on Batch, the single view on Batches | the column width step of `js/model/graph-widths.js` |

The values are written as short decimals.

- **Writing.** A zoom change, from a button, Ctrl and the wheel, a pinch or Safari's gestures,
  updates `z=` with `history.replaceState`, never a new history entry, so Back does not step through
  zoom levels. It also updates `href()` for that place, so a copied link carries it.
- **Reading.** On load, and on Back or Forward (`resolve`, `listen`), a valid `z=` sets the view's
  zoom. A value out of the view's range is brought inside it. The Timeline's lowest zoom depends on
  the box's width (`least()`), and a value under it is raised to it. A value that is not a number is
  ignored, and the view opens at its default as today.
- **Moving.** A change of tab, view, project or batch drops `z=` from the new address. A tab opens at
  the zoom it holds today: for the Timeline and the Gantt, the level kept for the page load; for the
  Kanban and the graph, the kept preference. How `z=` ranks against the preferences kept on the
  device (`kanbanZoom`, `batchGraphWidthMany`, `batchGraphWidthOne`) is question 1 below.
- **Docs.** The router's header comment lists `z=`, and `DESIGN.md`'s "Zoom" paragraph of "The Batch
  views: height, navigation and zoom" no longer says "kept for the page load" alone.

### 3. A vertical arrow's origin: dot and pill

The board's only vertical dependency arrows are the Gantt's. In `arrow()` of `js/views/batch-gantt.js`
each one runs at the waiting CR's start, from the row it waits for to its own. The intent says
"Timeline", but the Timeline draws no dependency arrow (its curves join the lead to the lanes).
Question 3 below confirms the target.

- **The dot.** Each arrow starts with a small filled circle at its origin, on the row of the CR it
  waits for, at the arrow's x. It is drawn in the arrow's ink, with no new colour, and sits in the
  same SVG (`svg.gt-svg`), lit and dimmed with its arrow by the existing row light (`relight`,
  `bindLight`).
- **The pill.** Next to the dot, a pill holds the origin CR's number (`CR-512`), in the look of the
  board's CR chip (`.tag.cr`), with no new colour. The number goes through `whole()`, so it is never
  cut in two (DESIGN.md, "Links").
- **Off screen.** When the origin row is above or below the box's visible part while some of the
  arrow is in view, the pill moves to the visible end of the arrow, on the origin's side, and stays
  inside the box. It is placed again on every scroll, zoom and redraw, the way the Gantt's tooltip is
  placed today (custom properties, never a `style` attribute: the CSP). The pill is not hidden by the
  sticky left column (`.gt-labels`). When the arrow's x is off screen sideways, the arrow is not in
  view, and neither is its pill.
- **The pill's tooltip and its reading.** The pill carries a `title` that says the dependency
  ("CR-519 waits for CR-512"), a new i18n key in both languages. The SVG stays hidden from assistive
  tools, as today; the row remains the keyboard's reading of a CR.
- **Scope.** A live batch only, as today: a closed batch's Gantt draws no arrow, so no dot or pill.

## Out of scope

- A hover or focus highlight of an arrow beyond the existing row light (Q3: none asked).
- The Batch graph's arrows. They already leave the right edge of their CR, in their own lane, and
  are not vertical lines across the page.
- Zoom on views that do not zoom (the time cards, the Graph on a phone where it is the page's
  scroll), and a full-page button there.
- Keeping the full page or the browser's full screen in the address or across a reload (see
  question 4).
- Any change of zoom range, step or anchor of a view.

## Evidence

The Verifier proves at the PR's head:

1. **Full page, each view.** For each view (Timeline, Gantt, Kanban, the Batch page's Graph, the
   Batches page), the full-page button turns the frame into the whole window: no sidebar, no
   breadcrumb bar, and at 375px no bottom bar visible. The same button and Escape each bring the
   normal page back, with the zoom and scroll place unchanged. This is checked in a real browser on
   the demo (`docs/demo/`), on desktop (1400x860) and on a phone (375x812).
2. **Escape order.** With the file panel open over a full page, the first Escape closes the panel
   and the second leaves the full page. Checked in the browser.
3. **Browser full screen.** From the full page, the second button enters the browser's full screen.
   Leaving it returns to the full page. The button is absent when `document.fullscreenEnabled` is
   false. A probe stubs the API in a node probe, like the existing `tests/web_*.mjs` probes run by
   `tests/test_web_*.py`, and a desktop browser run does the real check.
4. **The zoom in the address.** A node probe of `js/core/router.js` checks:
   - `resolve()` reads `z=` for each tab and page in the table above, and `href()` writes it only
     when it differs from the default;
   - an out-of-range value is brought inside the range, a non-number is ignored, and a change of
     tab drops `z=`.

   In the browser: zoom a Timeline, reload, and the zoom is the same; copy the address into a new
   tab and the zoom is the same; Back after three zoom steps leaves the Batch page, not the zoom.
5. **Arrow origins.** A node probe of the Gantt's drawing on a batch with a dependency checks that
   every arrow has a dot at its origin row's y and a pill with the origin's CR number. With the box
   scrolled so the origin row is out of view, the pill sits at the box's visible edge on the
   origin's side. In the browser on the demo, a scrolled Gantt shows each arrow's pill.
6. **Rules kept.** `just check` is green, `tests/test_board_design.py` included (tokens only, no new
   colour, i18n keys in every language file), and `scripts/web_narrow_audit.py` finds no cut box.
   `DESIGN.md` describes the full page, `z=` and the dot and pill: the sections "The Batch views:
   height, navigation and zoom" and "The Batch Gantt", and the router's address keys.
7. **Screenshots.** Following `.agents/guidelines/screenshots.guidelines.md`, the PR carries a
   before and an after of the Gantt with dependency arrows, the after showing the dots and pills,
   one with an origin off screen. It also carries a full-page Timeline on desktop and on a phone.

## Questions for the Chief of Staff

1. **The address against the device's preference.** The Kanban's zoom and the graph's width are
   already kept on the device (`kanbanZoom`, `batchGraphWidthMany`, `batchGraphWidthOne`). When the
   address has a `z=`, does it win for this page load only, leaving the device's preference
   unchanged, or is it also written as the new preference? The proposal is that the address wins
   for the page load and a zoom change by hand writes both, as today.
2. **Escape and the Timeline's picked runs.** On a full-page Timeline with runs picked, does the
   first Escape clear the picked runs and the second leave the full page (the proposal: innermost
   first), or the reverse?
3. **Which view gets the arrow origins.** The user said "Timeline", but the vertical dependency
   arrows with bars are the Gantt's, and the Timeline has none. Is the Gantt the right target, as
   this specification writes it?
4. **The full page across a reload.** Should the full page itself also be kept in the address (for
   example `fs=1`), so a reload or a shared link opens the view on the whole page? The answers ask
   this only for the zoom.
