## Summary

The new Batch views (Timeline, Gantt, Kanban, Batch graph) zoom, but they cannot take the whole window, a reload loses the zoom, and the Gantt's vertical dependency arrows show no origin, so on a long batch you cannot tell which CR an arrow waits for. This PR fixes the three.

## Deliverables

- **Full page.** Every view that zooms has a full-page button (last in its control group, `aria-pressed`). The view's frame then covers the whole window above the sidebar, the breadcrumb bar and the phone's top and bottom bars; the zoom and scroll place are kept. The same button, or Escape, leaves it (Escape closes the menu, the journal, the selection, the panel and the help topic first, then the Timeline's picked runs, then the full page). A change of tab, view, project or batch leaves it too.
- **Browser full screen.** From the full page, a second button goes on to the browser's full screen and back to the full page. It is hidden where `document.fullscreenEnabled` is false, and a refused request shows no error. The request is made on the document element, not on the frame, so the file panel and the tooltips stay visible.
- **Zoom in the address.** `z=` carries the zoom of the Timeline, the Gantt, the Kanban and the Batch graph (both pages that draw it), written with `replaceState` so Back does not step through zoom levels, only when it differs from the default. A value out of range is brought inside it and a non-number is ignored. The address wins for that page load only; a zoom change by hand updates both the address and the device's saved preference.
- **Arrow origins.** Each Gantt dependency arrow starts with a dot on the row it waits for and a pill with that CR's number (`CR-512`), with a tooltip saying the dependency. The pill moves to the visible end of the arrow when its row is off screen.
- No new colour, size or token; four new labels and the pill's tooltip in English and French; `DESIGN.md` describes the full page, `z=` and the arrow origins.


Screenshots on the demo (before at `dfcd170`, after at `fd3abc2`):

Gantt with dependency arrows, before and after (dots and pills at each origin):

![Gantt before](./gantt-1400x860-dfcd170.png)
![Gantt after](./gantt-1400x860-fd3abc2.png)

Gantt scrolled so the origins are off screen, before and after (the pills stay in view, stacked when several meet):

![Gantt scrolled before](./gantt-1400x600-scrolled-120-dfcd170.png)
![Gantt scrolled after](./gantt-1400x600-scrolled-120-fd3abc2.png)

Full-page Timeline at `fd3abc2`, on desktop and on a phone:

![Full-page Timeline, desktop](./timeline-fullpage-1400x860-fd3abc2.png)
![Full-page Timeline, phone](./timeline-fullpage-375x812-fd3abc2.png)

## Blast radius

The web client's router, the pan controls and four views change; no data format and no CLI command.

Grade: 2

## Autonomous decisions

- Browser full screen is requested on `document.documentElement`, not on the view's frame as first planned: only a full-screen element's descendants render, so the frame would have hidden the file panel and the tooltips.
- To let the fixed frame cover the window, the full page switches off the page's size container (`.view`) and the sticky `.main` while it is on; the frame becomes the size container for its own contents.

## Known gaps

- The full page and the browser's full screen are not kept in the address or across a reload, by design.
- iPhone Safari offers no browser full screen, so only the full page is there.

<details>
<summary>Details</summary>

## Changes

The full page is a `fullPage` flag in the store that sets `data-fullpage` on the app and drives `css/views/batch-fullpage.css`; `js/ui/fullpage.js` holds the browser full-screen button. `js/core/router.js` (its keys split into `router-keys.js`) reads and writes `z=`, with the clamping in `js/model/zoom-address.js`; each zoom module reports its changes to it. The Gantt's dot and pill are drawn in `batch-gantt.js` and placed by `batch-gantt-pills.js` through custom properties.

## Human decisions

- All four zoomed views, and the Batch graph on both its pages, get the same buttons and `z=`.
- Two levels: a full page first, then the browser's full screen.
- The origin of an arrow is a dot and a pill, no hover highlight; the target is the Gantt, since the Timeline draws no dependency arrow.
- `z=` wins for the page load only; Escape closes the innermost thing first; the full page is not in the address.

## Impacts

Users get a larger working view, links that keep the zoom, and arrows whose origin can be read.

## Test plan

- [x] New or changed tests (they fail on the previous code): a node probe of the router's `z=` and the zoom clamping (`tests/web_zoom_address.mjs`, run by `tests/test_web_zoom_address.py`)
- [x] Local gates before the commit that became `fd3abc2`: `just check-changed origin/main`: pass
- [x] Evidence: before at `dfcd170`, after at `fd3abc2`
- [x] Review: approved at `f6e2f36`; the later change to the pills approved at `fd3abc2`
- [x] Verified at `fd3abc2`
- [x] CI green at `fd3abc2`

</details>

## Internal references

CR-655, batch-36.
