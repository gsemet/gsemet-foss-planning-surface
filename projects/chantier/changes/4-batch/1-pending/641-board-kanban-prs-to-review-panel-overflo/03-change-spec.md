# Board: PRs-to-review block fixed and capped; kanban zoom and compact

Read at chantier `main` d0fb8230, after CR-634 merged. Web paths are under
`skills/chantier/scripts/cli/src/chantier/clients/web/`, tests under
`skills/chantier/scripts/cli/tests/`.

## Goal

On the web board's Batch page, in a narrow window, the "PRs to review" block has two defects, met on
a real batch:

1. the draft PRs (the list "PRs in draft, not to merge yet") are drawn below the "PRs to review"
   item instead of inside it;
2. the block has no maximum height: it pushes the kanban columns down.

The Batch kanban also has no zoom, and no way to see many CRs at once.

After this change:

- the drafts are inside the "PRs to review" item wherever the block is shown;
- the block is capped in height and scrolls inside, so it never pushes the page or the columns;
- the Batch kanban zooms, pans like the Timeline, and has a toggle that draws very small cards;
- the browser remembers the kanban's zoom and the toggle.

"(question N)" marks a point the answers leave open. The text gives the recommended reading; the
answer to the question decides.

## Decisions (`01-intent.md`, `02-answers.md`)

| # | Decision |
|---|---|
| Intent 1 | The drafts are inside the "PRs to review" item on every board page that shows the block; the intent lists kanban, graph, timeline, gantt, home, overview and the PRs page. |
| Q1 | The user does not remember the window. The Coder reproduces the defect itself, with test PRs including drafts, at several widths, and fixes what it sees. |
| Q2 | The cap applies always: at every width, on every page showing the block, with an inner scroll. |
| Q3 | Zoom, pan and compact cards are for the Batch kanban only, not for the PR block. |
| Q4 | The kanban already has pan buttons (`js/ui/pan.js`). Zoom and the compact toggle are added; the pan is checked against the Timeline's. |
| Q5 | Zoom and compact mode are remembered per browser. |
| Destination | The running batch (batch-36). |

The request names the Graph page's rendering as the reference for the block, and asks for
consistency between pages.

## What changes

### 1. Reproduce first

Nobody has reproduced the defects: the live board had no PR to review and no draft during the grill.
Before any fix, the Coder draws the Batch page with several PRs to review and several drafts, enough
to overflow, in `stack` mode and in another mode, at page widths on both sides of 760px and 960px.
The captures of the defects are the PR's "before" images.

Leads from reading the code, to confirm or reject:

- **Drafts outside the item.** Above the Kanban, Timeline and Gantt, at 960px of page or less,
  `prsPanel` (`js/views/batch-prs.js`) draws the header `.prtoggle` as one bordered box and puts the
  list in `.prbody`, whose `.prcol` is a second bordered box below it.
- **No cap there.** `.prpanel.open` (`css/views/batch-prpanel.css`) has `flex: 0 1 max-content`, so
  it grows with its content until the view is at its 200px floor.
- **No cap on the Graph and Time cards tabs.** `.prs` is beside the tab, or below it at 960px or
  less, at its full height.

### 2. One item, drafts inside

Files: `js/views/batch-prs.js`, `css/views/batch-prs.css`, `css/views/batch-prpanel.css`.

- The block is one framed item: the "PRs to review" header, the PRs to review, then the drafts under
  their own line "PRs in draft, not to merge yet · n". No part of it is drawn outside its frame.
- It looks the same beside a view, below a view and in the panel above a view. Only the panel's
  header is a button that opens and closes the item.
- Unchanged: the two lists, their order, the stack rail, the cards, their links, the words, the
  header's count (PRs to review only), and the panel closed when the page loads.
- With no PR to review and some drafts, the "nothing" line and the drafts are both inside the item.

### 3. The cap

Files: the two sheets above, `css/views/batch.css`, `css/views/batch-views.css`.

- The block has a maximum height on every tab of the Batch page that shows it, at every width, touch
  screens included. The recommended value is 40 % of the window's height (question 1).
- Past the cap the list scrolls inside the item, with one scrollbar, not two nested ones. The header
  stays visible. The last draft can be reached by wheel, touch and keyboard.
- A short list takes only its own height.
- Opening the panel with many PRs leaves the kanban columns on screen. The views keep their 200px
  floor (`[role="tabpanel"]`) and the page gains no sideways scroll.
- Beside a view, above 960px, the Kanban, Timeline and Gantt tabs already limit the column to the
  view's height; whether the cap applies there too is question 1.
- A redraw of the page keeps the list's scroll position.

### 4. Home, the overview and the PRs page

These pages do not draw this block. Home (`js/views/home-prs.js`) and the overview
(`js/views/overview.js`) each have an "Open PRs" list: one list, drafts and PRs to review together,
with no drafts part to move. The PRs page (`js/views/prs.js`) is itself the list of PRs.

Recommended (question 2): the "Open PRs" lists of Home and the overview get the same cap and inner
scroll (`css/views/home.css`, `css/views/overview.css`), without a change to their rows. On Home the
cap holds the PR list only; the blocked CRs below stay visible. The PRs page is unchanged.

### 5. Kanban zoom

Files: `js/views/batch-kanban.js`, a new module for the zoom (model:
`js/views/batch-timeline-zoom.js`), `css/views/batch.css` or a new sheet linked in `index.html`.

- The kanban's control bar gains the − and + buttons of the Timeline, through
  `panControls({ zoom: true })` and the `zoom` argument of `bindPan`, with the same look, words
  (`batch.zoom_in`, `batch.zoom_out`), step and disabled state at each bound. Ctrl + wheel comes with
  it.
- Zooming out fits more columns and cards in the same box; zooming in enlarges them. The recommended
  reading is that the whole card scales, text included, from 50 % to 150 % (question 3).
- The level applies to the three columns at once. At 100 % the kanban is drawn as today.
- The bar is now always shown on this tab. Today `css/views/batch-views.css` hides it when the
  columns fit; the ‹ › buttons alone stay hidden then.
- Pinch on a touch screen: question 4. A tested rule leaves it to the browser today.

### 6. Kanban pan

The kanban already has the background drag, ‹ ›, Left and Right, and Shift + wheel from
`js/ui/pan.js`. The Coder compares each with the Timeline at several widths and zoom levels, and
fixes any difference; the PR says what was checked. The sideways scroll snap at 760px of page or less
is checked with the zoom, so that it does not undo a pan.

### 7. Compact cards

Files: `js/views/batch-kanban.js`, `js/views/kanban-cards.js`, `css/components/card.css` (or a sheet
of its own: that one is at 300 lines), `js/i18n/en-batch.js`, `js/i18n/fr-batch.js`.

- A toggle button in the same bar switches the three columns between normal and very small cards.
  Like the CR column's button (`js/ui/cr-column.js`) it has `aria-pressed`, and a name and tooltip
  that say what a press does, in English and French.
- A very small card is one line: the CR number and the first letters of the title, cut by the card's
  width. The full title is its tooltip. Whether the state icon stays is question 5.
- A click or Enter on it opens the CR's folder, and the open CR stays marked, as on a normal card.
- The toggle and the zoom work together. Both leave the other tabs' cards as they are.
- `compact` is already the name of the Graph's card variant in `js/ui/card.js`: the new variant takes
  another name.

### 8. Remembered per browser

- The zoom level and the toggle are two preferences kept through `pref` and `setPref`
  (`js/core/store.js`), one value each for every project and batch of that browser.
- With the storage off or full, the choice lasts until the page is closed and nothing fails. An
  unknown or out-of-range stored value gives the default.
- The defaults are 100 % and normal cards, on a phone too.

### 9. Documents and tests that state today's behaviour

- `DESIGN.md`: "The Batch views: height, navigation and zoom" (the kanban's lack of zoom, the PR
  column, the 160px open panel, the hidden bar), "The Batch page on a phone", the card variants, and
  the Home and overview parts if question 2 is a yes.
- `docs/web-board.md`: "Moving around the Kanban, Timeline and Gantt" and the right column's
  paragraph. The pictures `docs/web-board/batch-pc.png` and `batch-phone.png` are made again with
  `scripts/docs_screenshots.py` if they change.
- `test_board_pan_web.py`: the kanban entry of
  `test_a_pinch_goes_into_the_zoom_of_the_views_that_have_one`,
  `test_the_box_contains_its_overscroll_and_takes_the_pinch_except_the_kanban`, and
  `test_the_design_file_names_the_thin_bar_the_pinch_and_the_query` (it asserts "the Kanban has no
  zoom").
  `test_only_the_timeline_and_the_gantt_write_the_column_button` stays true as it is.
- The client's own rules hold: values from `css/tokens.css`, no `style` attribute, a component styled
  in its own sheet, page steps at 760px and 960px only.

## Out of scope

- Zoom, pan or compact cards for the PR block, or compact cards on another tab.
- The zoom and pan of the Timeline, Gantt and Graph; the project's Triage page.
- The content of PR cards, the order of PRs, what the server publishes.
- A closed batch's page, which has no PR block.
- `chantier live`, the terminal client.

## Overlap with other CRs

- **CR-634** (narrow-screen audit) is merged and changed `batch-prpanel.css` and `batch.css`; this
  text is written on top of it.
- **CR-635** (links in the theme colour, PR open) changes `batch-prpanel.css`, `batch.css`,
  `batch.js`, `batch-touch.js`, `home.css`, `home-prs.js`, `overview.css`, `overview.js` and
  `DESIGN.md`. It moves the page-width test into `js/core/page-width.js`: use that module if it is
  in the base.
- Specified beside this one: the sidebar's collapse, which changes the page's width; the Triage
  zones, with a paused banner at the top of the Batch page; the timeline of old batches, in
  `js/views/batch.js`. All touch `DESIGN.md`, the first two the `js/i18n` files.

None is a dependency; a conflict is settled at the rebase.

## Evidence

At the PR's head, on a fictional demo batch with several PRs to review and several drafts:

1. **Before and after** captures of the Batch page on the Kanban and Graph tabs, phone (375px) and
   laptop, by `.agents/guidelines/screenshots.guidelines.md`: the drafts outside then inside the
   item, the columns pushed down then on screen. Plus the kanban zoomed out, and with compact cards.
2. **A browser check** on every tab that shows the block, at page widths on both sides of 760px and
   960px: every draft is inside the item's frame, the item is no taller than the cap, its last draft
   can be scrolled to, and the tab panel is at least 200px high. Each assertion fails on the base
   where the defect was reproduced.
3. **Kanban**: −, + and the bounds; Ctrl + wheel; each pan gesture at a zoomed level; the toggle by
   mouse and keyboard; a compact card opens its folder; the level and the toggle survive a reload and
   a change of project; with the storage off, both still work.
4. **Structure tests**, few and fast, reading the shipped files of the checkout under test: one item
   holds both lists, the cap exists outside any width condition, both preferences go through
   `pref` and `setPref`, and the words exist in both languages.
5. `uv run --script scripts/web_narrow_audit.py --widths 375,600,760,900,1100 --lang en` exits 0.
6. `just check` green, and the long gate by the project's rules: the web client ships in the CLI's
   package.

## Questions for the Chief of Staff

All five were answered by the user on 2026-12-15, each as the recommended reading below (see `02-answers.md`): none is open.

1. **How tall may the block be?** Q2 fixes a cap, not its value. Recommended: 40 % of the window's
   height wherever the block is above or below a view. Beside a view (wide page), recommended: the
   view's height on the Kanban, Timeline and Gantt, as today, and the window's height on the Graph and
   Time cards. The alternative is 40 % everywhere, which leaves empty space under the block on a wide
   page.
2. **Home, the overview and the PRs page.** The intent lists them, but they do not draw this block
   (part 4). Recommended: cap the "Open PRs" lists of Home and the overview, leave the PRs page
   unchanged. Should the drafts also be a separate part of those two lists?
3. **What does the kanban's zoom scale?** Recommended: the whole card, text included, 50 % to 150 %.
   The alternative is the columns' width only, with the text at its size.
4. **Does a two-finger pinch zoom the kanban on a touch screen?** Recommended: yes, as on the
   Timeline. It replaces today's rule that leaves the pinch to the browser on this tab.
5. **What does a very small card show besides the CR number and the title's first letters?**
   Recommended: the state icon only, so that a blocked CR is still seen. The answers name only the
   number and the letters.
