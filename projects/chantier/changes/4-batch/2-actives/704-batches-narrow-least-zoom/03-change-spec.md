# Readable narrow Batches page, opened at the least zoom

## Goal

On a phone or in a narrow side pane, the Batches page of "All projects" opens with as many projects in
view as can be read, and everything in view is whole: columns, heads, cards and state icons.

## Scope of every rule below

The Batches page, at 760px of page width or less, with several projects. The page width is the one the
sheets and the script already use (`@container page (width <= 760px)`, `pageNarrow(STACK)`).

Unchanged: the Batches page on a wider page, and the Batch page's Graph tab (one column), which shares
the same view, the same card and the same legend.

## Today

`screenshot-before.png` shows the page at its narrowest step (124px a column). The user's defects, with
what the code says of each. The code was read, not run: the Coder confirms a cause before fixing it.

| Seen | In the code |
|---|---|
| Opens on one column filling the box when no width was chosen | `standard` (`batch-graph-state.js`) and `steps` (`batch-graph-layout.js`) fall back to `FILL` |
| A fourth column half shown | the steps are fixed widths, not shares of the box (`ladderOf`, `graph-widths.js`) |
| One head taller than the others | `.bfacts` wraps when the count is long ("62/84 merged") |
| Bands not lined up | `align` gives the bands equal heights, but a taller head pushes its own column down |
| Project name cut with no ellipsis | in a narrow column `.btitle` becomes a flex column, where its `text-overflow` does not reach `.bpn` |
| Cards off centre | `.gin` has 8px at its left and 24px at its right, where the arrows run |
| State icon clipped | `.card-compact .card-top` does not wrap, and the burst of a recent change takes the icon's room |
| Titles hyphenated mid-word, two lines | `hyphens: auto` and a clamp of 2 (`card.css`, `@container gin`) |
| Cards cut under the head | the centring stops wherever the In progress band's middle falls |

## Visual reference

`mock.html`, approved by the user. It gives the layout only; the page keeps its own tokens and components:

- three columns on a phone;
- a head of three short lines;
- cards with the id and the state icon on one line, then the title;
- below the box, dots and "swipe for the other projects", with "Legend" folded at the right.

## What changes

Paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/`.

### 1. The least zoom by default

- With no width chosen, the page opens at the narrowest step, 124. `−` is then off.
- A width the user chose stays kept (`batchGraphWidthMany`), and an address's `z=` still wins for that
  page load.
- The default the address leaves out (`standard`) becomes 124 here: `z=` says any other width.
- One column filling the box is no longer the default, so it must now be kept and written like any other
  choice. Today it is stored as an empty value, which means "no choice". With the fitted widths of part 2
  the 540 step always draws one filling column at 760px or less, so 540 can stand for it and `FILL` is no
  longer needed. An empty stored value reads as no choice, so it opens at the least zoom.

### 2. Whole columns only

- A step no longer gives the column's exact width on a narrow page. It gives how many columns are in
  view, and those columns share the box's whole width equally.
- That number is the box's width divided by the step, rounded to the nearest whole number, at least 1 and
  at most the number of projects. At the least zoom that is three columns on a 375px phone (a box of about
  349px) and four in a wider sidebar (a box of about 467px, as in `screenshot-before.png`).
- Two steps that give the same number of columns are one step, as `ladderOf` already merges equal widths.
  Each press of `−` or `+` therefore changes what is seen.
- The scroll snap stays. At rest, the columns in view are whole, to the pixel.

Expected number of columns, with at least five projects:

| Box | 124 | 180 | 260 | 400 | 540 |
|---|---|---|---|---|---|
| 349px (a 375px phone) | 3 | 2 | 1 | 1 | 1 |
| 467px (a wider sidebar) | 4 | 3 | 2 | 1 | 1 |
| 676px | 5 | 4 | 3 | 2 | 1 |

### 3. The heads

- Three lines, at every step of a narrow page: the project's coloured mark, small, then its name; the
  batch id; the state icon with the merged count.
- The name is on one line, cut with an ellipsis; its full text stays in the link's `title`.
- The count is on one line. If "62/84 merged" does not fit, the word gives way, never the figures, and
  the full text stays available to a screen reader.
- Every head has the same height, whatever the name, the count or the state.

### 4. Bands and centring of the cards

- The tops of the Finished, In progress and Coming bands are each at the same height in every column. This
  follows from equal heads, with `align` as it is.
- A card has the same space at its left and at its right in its column.
- The arrows, their rings and heads still run at the right of the cards and stay inside their own column:
  `drawEdges` (`batch-graph.js`) fits its lanes in the room left.

### 5. The cards

- The CR number and the state icon are on one line, and neither is ever clipped. What else that row can
  hold (the burst, the next tag) gives way when there is no room.
- The title has up to 3 lines, then an ellipsis. No word is hyphenated. A single word longer than the line
  may break, without a hyphen, rather than be clipped.
- No card is hidden under the sticky head when the page places itself: on opening, when it follows the
  batch, and after **Recentre**, no card of any column is partly covered. The In progress band's middle may
  then be a little off the centre. When the user scrolls, cards still pass under the head.

### 6. Below the box

- One line replaces the open legend: dots and "swipe for the other projects" at the left, a **Legend**
  button at the right.
- There is one dot per project. The dots show which projects are in view among all of them. They and the
  sentence show only when some project is out of view.
- The legend is folded when the page opens. The button is a real `<button>` with `aria-expanded`; a press
  unfolds today's legend, unchanged, and a second one folds it. A live update does not fold it again.
- New words in `js/i18n/` in English and French.

### 7. Files, design notes and docs

- Code: `js/model/graph-widths.js`, `js/views/batch-graph-state.js`, `batch-graph-layout.js`,
  `batch-graph-view.js`, `batch-graph.js`, `batches.js`; styles: `css/views/batch-graph.css`,
  `batch-graph-edges.css`, `css/components/card.css`. A card's style stays in its own sheet, and no new
  colour is added.
- `DESIGN.md`, kept true: "The Batch graph's layout" (**Widths**, **Centring**), "The Batches page"
  (**Head**, **Phone**) and "The zoom in the address" if its text no longer holds.
- `docs/chantier-web.md`, "Batches": the sentence on phones ("one column fills the screen until you choose
  a width"), and the picture `docs/chantier-web/batches-phone.png` retaken.

### Existing tests that change

- `test_board_web_menu.py`, `test_a_narrow_batches_page_steps_its_widths_up_to_one_column_filling_the_box`,
  and its probe `web_batches_probe.mjs`: they pin the old default, the old widths and `FILL`.
- `web_zoom_address.mjs`, if it pins the default width of a narrow page.
- `test_board_graph_arrows.py` pins the clamp of 2 in a narrow column. It stays true for the wide Batches
  page and the Graph tab; the 3 lines are a rule of the narrow page.

## Out of scope

- The Batches page above 760px, and the Batch page's tabs.
- What a card or a head says, beyond what gives way above.
- The page's title, its figures, the control bar and the bottom menu.
- The order of the projects and of the CRs, and the rules that say when the page follows the batch.

## Evidence

Screenshots follow `.agents/guidelines/screenshots.guidelines.md`: before on the base, after at the PR's
head, on made-up data. The demo surface of `scripts/docs_screenshots.py` has two open batches, too few to
show this change. The captures use a made-up surface with at least five open batches, holding a long project
name, a count such as `62/84`, a paused batch, a CR that changed state less than ten minutes ago, a long
title, dependencies, and enough finished CRs to scroll. Measures are taken in the browser on that surface.

- **C1**: with no kept width and no `z=`, the page opens at the narrowest step, `−` off, on a 375px phone
  and on a page of about 700px (the probe, and the captures).
- **C2**: a kept width is used on opening, one filling column included, after a reload; `z=` wins over it
  and does not change it; an empty stored value opens at the least zoom (the probe).
- **C3**: the number of columns at each step is the one of part 2's table, their widths add up to the box,
  and each press of `−` or `+` changes the number (the probe). With two projects, two columns fill the box.
- **C4**: after a swipe and after `›`, no column is cut at either edge of the box (measured to 1px).
- **C5**: every head has the same height and three lines, the small mark before the name on the first; the
  long name and `62/84` are each on one line (measured).
- **C6**: the tops of each band are equal across columns, and each card's left and right spaces are equal
  (measured to 1px). No arrow, ring or arrowhead is outside its column.
- **C7**: on every card the state icon's box is inside the card's, the card with the burst included, and on
  the same line as the number. Titles have at most 3 lines and no added hyphen.
- **C8**: on opening and after **Recentre**, no card's box crosses the lower edge of the heads (measured).
- **C9**: the legend is folded on opening; the button unfolds and folds it by click and by keyboard; it
  stays unfolded through a live update; there is one dot per project and the dots follow a swipe; the words
  exist in both languages.
- **C10**: before and after captures at 375x812 and at a page of about 700px, the after compared point by
  point with `mock.html` and with `screenshot-before.png`.
- **C11**: a wide Batches page and the Batch page's Graph tab, wide and on a phone, look the same before
  and after.
- **C12**: `DESIGN.md` and `docs/chantier-web.md`, read at the head under test, say the new behaviour, and
  `batches-phone.png` shows it.
- **C13**: `just check-changed <base>` passes.
