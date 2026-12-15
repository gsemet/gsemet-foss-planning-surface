# CR-634 round 1: audit of the web board on a narrow screen (unchanged base, v0.18.0)

How it was taken: `scripts/docs_screenshots.py --widths 375,600,760,830,900,1100 --lang en|fr` (desktop
mouse windows, 800 px high, the demo `docs/demo/`, clock fixed) and `scripts/web_narrow_audit.py` (same
pages, same widths, Playwright measure: elements past `.main`'s right edge, sideways scroll of
`document`, `.app` and `.main`). 31 views x 6 widths x 2 languages = 186 pictures each in `en/` and
`fr/` (`<view>-w<width>.png`). The measures are in `measure-en.md`, `measure-fr.md` (sidebar shown) and
`measure-en-nosidebar.md`, `measure-fr-nosidebar.md` (sidebar hidden, widths 761, 830, 900, 1100: the
width a page has with the menu at the bottom). No picture shows the user name or the home folder (the
script scrubs the temp folder out of the server's messages and stops if the page text holds either).

Reading the numbers: with the sidebar, `.main` is the window minus 248 px: 830 gives 582, 900 gives 652,
1100 gives 852. At 760 and below the phone layout applies (menu at the bottom, `.main` is the whole
window). The cause of every cut-off below is the same: `shell.css` `.main { overflow-x: hidden }` cuts
off what overflows instead of scrolling or wrapping it.

## Measured table (base, English; the French differences follow)

Only the rows with a defect; every other page and width measured clean (no element past the edge, no
sideways scroll).

| page | width | past the edge | sideways scroll |
| --- | --- | --- | --- |
| config, config-limits, config-timing | 375 | span.tleg +43px | .main 418>375 |
| history, history-all | 375 | div.lfil +200px | .main 575>375 |
| home (All projects), writer | 830 | span.r +13px | .main 595>582 |
| costs | 830 | div.kpi +11..+369px (17 elements) | .main 951>582 |
| costs-open (not finished) | 830 | div.kpi +5..+151px | .main 967>582 |
| triage-selection | 830 | div.selbar +43px | .main 625>582 |
| costs | 900 | div.kpi +65..+299px, b.sp-usd +71px | .main 951>652 |
| costs-open | 900 | div.kpi +34..+315px | .main 967>652 |
| triage-selection | 900 | div.selbar +8px | .main 660>652 |
| costs | 1100 | div.kpi +99px | .main 951>852 |
| costs-open | 1100 | div.kpi +5, +115px | .main 967>852 |

The base finds the Costs 830 px defect (`costs-w830.png`, `costs-open-w830.png`): the page is 951 px wide
inside a 582 px column. It still overflows at 1100 px.

French (`measure-fr.md`), what differs: Configuration 44 px past at 375; History 243 px past at 375 and
now also 18 px past at 600 (`div.lfil`, `.main 618>600`); Home 17 px; triage-selection 61 px at 830 and
26 px at 900; History at 830 and with All batches: `div.kpi +31px` (`.main 613>582`); Costs as in English.

Sidebar hidden (`measure-en-nosidebar.md`): the only pages that still overflow are Costs and costs-open,
at 761 (`.main 951>761`), 830 and 900 (`951>900`); every other page is clean at 761 and above. So the
Costs defect is the page's own width, not the sidebar's.

## Defects, per page

Screenshot paths are under `work/audit/` (`en/` and `fr/` alike).

### 1. Costs, running batch (not finished) and closed batch

- States: `costs-open` (shop-api, batch-03 not finished, the user's case), `costs` (shop-api closed
  view with the recompute done) and the closed batch of mobile-app.
- Widths: 830, 900, 1100 with the sidebar; 761, 830, 900 without it.
- Pictures: `en/costs-open-w830.png`, `en/costs-open-w900.png`, `en/costs-open-w1100.png`,
  `en/costs-w830.png`, `en/costs-w900.png`, `fr/costs-open-w830.png`. At 830 the "NOT FINISHED" stamp
  sits on a 420 px receipt, the right column is a 100 px strip: "Recompute" and "Copy as image" wrap to
  one word per line or are cut, the four figures overflow to the right and are cut off. At 600 and 760
  the receipt keeps its 420 px, left-aligned, with empty space on its right (stacked layout, not cut).
- Cause: `css/views/costs-receipt.css` `.ticket { width: var(--ticket-width) }` (420 px, `tokens.css`),
  sticky, in `css/views/costs.css` `.costs .cwrap { display: flex }` beside `.costs .cside`
  (`.kpis` four columns, `.cwrap` stacks only in `@media (max-width: 760px)`). The page needs about 970 px
  of `.main` to fit (951/967 measured).
- Fix: stack the receipt above the data below a container width of about 1000 px, with the receipt
  `width: min(var(--ticket-width), 100%)` and centred or left in the stacked layout; inside `.cside`
  give `.kpis` `repeat(auto-fit, minmax(150px, 1fr))` (two columns when narrow); wrap the age line
  (`Recompute` + `Copy as image`) with `flex-wrap`.

### 2. Home, All projects (and the Writer panel opened on it)

- Widths: 830 (`.main` 595>582, `span.r` +13 px); 900 is clean but tight.
- Pictures: `en/home-w830.png`, `en/home-w900.png`, `en/writer-w830.png`, `fr/home-w830.png`.
- Visible: the projects table squeezes its columns (a name on three lines, Spent/Intake/Data cut), Recent
  activity and Open PRs are squeezed beside it.
- Cause: `css/views/home.css` `.home .blocks { grid-template-columns: repeat(12, 1fr) }` with
  `.home .wide { span 7 }` and `.home .side` beside it until the 760 step; `overview.css` rows are
  `nowrap`.
- Fix: one column (`.wide` and `.side` full width) below a container width of 640 px, not 760 px of
  window; `span.r` rows allowed to wrap.

### 3. Project Home (shop-api)

- Width: 830 and 900 (no scroll, but cut). Pictures: `en/project-w830.png`, `en/project-w900.png`.
- Visible: Open PRs titles cut, "#14" touching the edge, "batch-03" and "see the batch ->" wrap on
  three or four lines.
- Cause: `css/views/home-project.css` two-column grid kept until 760 px of window.
- Fix: same container step as 2 (640 px).

### 4. Triage

- Widths: 830 and 900 (no measured overflow, but unreadable): the three columns are about 110 to
  190 px wide (`--pi-col` is at most 30 %), card titles keep three letters, the Backlog and 3-ready
  columns are cut on the right. 1100 is fine. At 375 to 760 the swipe layout applies and is fine.
- Pictures: `en/triage-w830.png`, `en/triage-w900.png`, `fr/triage-w830.png`, `fr/triage-w900.png`.
- Cause: `css/views/triage.css` `.tri` three columns; the swipe layout is `@media (max-width: 760px)` on
  the window, though the board already has `container-type: inline-size` on `.tri`.
- Fix: switch the swipe layout by container (`@container (max-width: 760px)`), not by window width.

### 5. Triage, selection bar (a card selected)

- Widths: 830 (`div.selbar` +43 px, `.main 625>582`), 900 (+8 px); FR 830 +61 px.
- Pictures: `en/triage-selection-w830.png`, `en/triage-selection-w900.png`,
  `fr/triage-selection-w830.png`. The bar is wider than the page: cut on both sides and over the sidebar.
- Cause: `css/views/postit.css` `.selbar { display: flex; position: sticky; align-self: center }` with no
  wrap; the fixed bottom form exists only in `@media (max-width: 760px)`.
- Fix: `flex-wrap: wrap; max-width: 100%`, in the same stacked form as the phone one below the menu
  threshold.

### 6. History and History All

- Width 375 (`div.lfil` +200 px, `.main 575>375`; FR 243 px and also 18 px at 600): the filter row
  does not shrink: it scrolls sideways itself (`overflow-x: auto`) but its flex parent grows to its
  content, so the whole page scrolls. At 830 and 900 the six figure tiles are tall and skinny, the
  "Cost of the CRs ended" tile is cut and the filter rows wrap (FR: `div.kpi` +31 px at 830).
- Pictures: `en/history-w375.png`, `en/history-all-w375.png`, `fr/history-w375.png`,
  `fr/history-w600.png`, `en/history-w830.png`, `en/history-w900.png`, `fr/history-w830.png`.
- Cause: `css/views/history.css` `.histview .hfilters .lfil { flex-wrap: nowrap; overflow-x: auto }`
  without `min-width: 0` on `.hfilters` and its parent; the figures use `repeat(5, minmax(0,1fr))`
  and six tiles wrap before 760.
- Fix: `min-width: 0` on `.hfilters` (and the column that holds it); the tiles in `auto-fit`
  `minmax(120px, 1fr)`.

### 7. Configuration (Models, Timing, Limits)

- Width 375, all three tabs (`span.tleg` +43 px, `.main 418>375`; FR +44 px): the head's legend chip
  "set in chantier.yaml" is cut and the page scrolls sideways.
- Models tab, 600 to 1100 (no measured overflow because the table is clipped, not wider than `.main`
  in the probe's sense, but the Escalation column is cut): `en/config-w600.png`, `en/config-w760.png`,
  `en/config-w830.png`, `en/config-w900.png`; at 1100 the second escalation entry is still cut.
- Causes: `css/views/config-timing.css` `.config .ttabs { display: flex }` with no `flex-wrap`, and
  `.tleg { margin-left: auto }` (the legend); `css/views/config.css` `.config table { width: 100% }` with
  `.config select, input { min-width: 140px }`, inside `.main { overflow-x: hidden }`: the table is
  wider than the column and the overflow is cut.
- Fix: `flex-wrap: wrap` on the tabs and the legend; wrap the Models table in a box with
  `overflow-x: auto` (the one place a table may scroll) or lay each role out as a block below a
  container width of 760 px; `min-width: 0` on the selects.
- Limits (`en/config-limits-w*.png`) and Timing (`en/config-timing-w*.png`) are clean from 600 up.

### 8. Batch, Kanban (shop-api, batch-03)

- Widths 830, 900: the three columns scroll inside their own horizontal scroller (arrows at the right):
  the third column ("3-done") is cut at 830 and 900 with the arrows shown; no page overflow. Pictures
  `en/batch-kanban-w830.png`, `en/batch-w900.png`. A layout note rather than a defect: at 830 the board
  shows two and a half columns; it fits at 1100.
- Fix (proposal): keep; or `grid-auto-columns: minmax(240px, 1fr)` so a width step shows two whole
  columns.

### 9. Batch, Gantt

- Widths 830 to 1100: the time axis is cut at the right by design (pan and zoom), the CR column is
  fixed. No defect; the hint line is truncated with an ellipsis at 830 (`en/batch-gantt-w830.png`).

### 10. Notifications, project switcher header (French, 375)

- At 375 the French top bar shrinks the project chip to "sh..." (`fr/triage-w375.png`), beside the
  "Francais" and "+ Nouveau" buttons; the bottom menu (13 items in English, 10 in French) scrolls
  sideways inside itself (`overflow-x: auto`, `shell.css`) so "Dashboard", "Configuration" and "Help" are
  off screen until it is swiped, with no mark that it continues.
- Cause: `css/crumbs.css` and `css/shell.css` `@media (max-width: 760px)` top bar; the menu is a
  one-row scroller.
- Fix: give the project chip `flex: 1 1 auto; min-width: 5ch`, drop the language label to its icon
  below 420 px, and fade the scroller's right edge (the menu's number of entries is the reason to
  move the threshold, below).

## Pages and states with no defect found

Notifications (`inbox`, `inbox-all`: clean at all widths), Help (cards 1, 2 and 3 columns by width),
Dashboard (Productivity, Spending, one project and All projects: charts two per row from 830; clean),
the CR panel (`panel`: a dialog, the file list and the reader side by side, clean from 375), the editor
(`editor`), the New dialog (`new`), the project picker (`picker`), Batch (Graph, Timeline, Gantt, Time
cards, the closed batch `batch-closed`), PRs (see "not audited"), Configuration Limits and Timing from
600 up, and Project Home at 375 to 760. In French the same pages are clean, apart from the ones above.

## Not audited (the demo cannot show them)

- PRs list (`prs`): the demo has no forge, the page shows only "The forge could not be read: ... example/shop-api"
  (`en/prs-w830.png`); the PR cards, the base labels and the PR panel are not audited.
- Griller conversation in the CR panel (and the board Griller's run): the demo has no conversation and
  the run needs the host CLI and network.
- Dashboard with charts of a project with closed batches in shop-api (the demo shows "The charts come with
  the first closed batch"); the All projects dashboard does show charts and was audited.
- Real long names (project names, CR titles of 80+ characters), a CR with many dependencies, a queue of
  many selected cards beyond the demo's.
- Touch-only states (long press, drag on a phone): the audit uses desktop (mouse) windows by design;
  `batch-touch.js` states are covered by the existing phone pictures only.
- The write dialogs' error states, the offline banner and the "newer chantier" banner.

## Recommended menu threshold: 1000 px

One number wider than 760: **1000**. Reasoning from the measures. With the sidebar, `.main` is the window
minus 248 px, and every defect on a page that is not Costs appears at a `.main` of 582 or 652 (windows of 830
and 900): Home, triage columns, the selection bar. With the sidebar hidden (the width the page has with the
menu at the bottom) every page measured clean at 761, 830, 900 and 1100 apart from Costs. A window of
1000 px gives the menu-at-the-bottom layout a page of 1000 px; the first window that keeps the sidebar,
1001 px, gives `.main` 753 px, which is the width at which the phone layout switches today (761 clean). So
1000 keeps every page at a `.main` of 753 or more, never at the 582 to 652 where the defects are.
900 would leave a `.main` of 653 (the selection bar is still +7 px wide and the triage columns still
narrower than 200 px there). The jump is one rule in `shell.css`/`sidebar.css`/`crumbs.css` and in the
four JS pickers (`core/store.js defaultTab`, `ui/cr-column.js PHONE`, `views/batch.js narrow()` 1100,
`batch-touch.js`), which must read the same number.

## Recommended shared container step widths

Three steps, measured: **640, 760 and 1000 px of container**.

- 640: two-column blocks go to one column (Home blocks, Project Home, the Dashboard's charts two to one,
  the Timing cards, the History tiles). Home needs about 600 px, measured clean at `.main` 652 and cut at
  582.
- 760: the three-column Triage swipes, and the board's wide tables become blocks (the Models table).
  Triage was readable at `.main` 753 and not at 652.
- 1000: Costs puts the receipt above the data (it needs 970 px), and the four figures go two by two
  below it; the Batch Kanban keeps three whole columns above it.

Each step is a container width (`@container`), set on `.main`'s content box, so the sidebar, the CR panel
and the menu threshold do not change which step a page takes.

## Proposed fixes per page (spec section 4)

| page | fix |
| --- | --- |
| Costs | stack below a 1000 px container, flexible receipt, figures `auto-fit` |
| Home, Project Home | one column below 640 px container, rows may wrap |
| Triage | swipe by container (760), selection bar wraps and is `max-width: 100%` |
| History | `min-width: 0` on the filters, tiles `auto-fit` |
| Configuration | tabs and legend wrap, Models table scrolls in its own box or stacks |
| Shell | menu threshold 1000, top bar chip keeps room, scroller edge fade |
| Others | no change (listed above as clean) |
