# Batch view: the whole top block stays in sight while the rest scrolls

Amended 2026-12-31, after the user's second message: the block that stays was the column head under
the line of buttons; it is now the title, the figures, the line of buttons and the column head.

## Goal

On a project's Batch page in a narrow window, the user scrolls down the Graph and loses what the page
is about: only the line of buttons stays. On the multi-project Batches page, the whole top block stays.
After this change the project's Batch view does the same, in the Graph and in the DAG: the title, the
figures, the line of buttons and the column head stay in sight, and only what is under them scrolls.

- `intake/multi-project-header.png` is the visual reference: the red frame on the Batches page holds
  the title, the counts, the line of buttons and the column heads.
- `intake/batch-view-scrolled.png` is the defect: under the page's bar and the line of buttons, the
  cards start at once.

## Decisions (`02-answers.md`, 2026-12-31)

- **D1**: The scope is a project's Batch view, Graph and DAG.
- **D2**: The column head is kept in sight under the page's bar and the button line while the page
  scrolls, as on the multi-project Batches page.
- **D3**: It is done now, in the running batch (the user: "fait la tout de suite dans ce batch").
- **D4**: View only, so no spec critic.
- **D5** (Q1, the Site Manager): the head is the Batches page's one: project, batch, state, merged of
  total, spend.
- **D6** (Q2, the Site Manager): no head on a wide window, where the page does not scroll.
- **D7** (the user, with the picture): the whole top block stays in sight, as there: title, figures,
  line of buttons and column head; only what is under it scrolls. This widens D2 and D5.

## What happens today

Paths are relative to `skills/chantier/scripts/cli/src/chantier/clients/web/`. Read in the code at
`main` 4b79d1d5; nothing was measured in a browser.

**There is no head to keep.** `intake/request.md` supposes that the head exists and scrolls away
because `.batch .bhd` has `top: 0`. The code says otherwise:

- `js/views/batches.js` (`head`) is the only place that makes a `.bhd`. It gives it to `graphView` as
  the column's `head`.
- `js/views/batch.js` calls `graphView` with a column that has no `head`, for a live batch and for a
  closed one. `DESIGN.md`, "The Batch graph's layout": "the single view has no head".
- `js/views/batch-dag.js` (`dagView`) has no columns and no head.

**Why the Batches page keeps its top block.** There the page does not scroll: the view is as tall as
the main area leaves it (`.view:has(> .batches)`, `css/shell.css`) and its box scrolls. A project's
Graph and DAG do this on a wide page only (`.batch.fill`, `css/views/batch-views.css`). On a page of
960px or less, or a narrow touch screen (`wideGraph`, `js/views/batch.js`), they are "paged"
(`.gview.paged`): the page scrolls, and only the page's bar and `.vbar` stick. This specification
calls those cases **narrow**.

**What the narrow page holds, top to bottom:** the page's bar (`.head`), a notice if any, the title
row (`.titlerow`: title, batch navigator, mode), the figures (`.bhead`), the paused banner if any, a
closed batch's note if any, the tabs, the line of buttons (`.vbar`), the drawing, the legend, the PR
column.

## What changes

### 1. A head in the narrow Graph and DAG (D5, D6)

Scripts: `js/views/batch.js`, `js/views/batch-graph-view.js`, `js/views/batch-dag.js`, and
`js/views/batches.js` if the head's markup is shared from there.

- The narrow Graph and the narrow DAG draw one head, the same on both tabs, for a live batch and for a
  closed one. The wide ones draw none.
- It shows what the Batches page's head shows, in the same look (`.bhd`, `.btitle`, `.bfacts`): the
  project's mark and name, the batch's id, the state's icon and word, the CRs merged of the total, the
  spend. For the same batch, the figures equal those of the Batches page.
- A closed batch takes them from its record (`mergedOf`, `totalOf`, `cost_usd`) and reads "closed"
  (`costs.receipt_state_closed`). A missing spend reads as `usd` words it elsewhere.
- The project's name is plain text there, not a link: the user is already on the page it would open.
- The markup has one source for both pages, not a copy.
- No new word: the labels exist in English and in French. No new colour: tokens only.
- The Batches page's own heads do not change.

### 2. The whole top block stays in sight (D2, D7)

Styles: `css/shell.css`, `css/views/batch.css`, `css/views/batch-views.css`,
`css/views/batch-graph.css`, `css/views/batch-dag.css`, as the way chosen needs. Scripts: those of
part 1 and `js/views/batch-graph-layout.js`.

- On a narrow Graph or DAG, everything from the page's bar down to the column head stays where it is,
  in today's order, while the user scrolls. That includes what stands between the title and the head:
  a notice, the paused banner, a closed batch's note and the tabs.
- Only what is under the head scrolls: the drawing, then the legend and the PR column, which stay
  under the drawing and are still reached by scrolling.
- No card or arrow shows through the block or between two of its parts. An open menu, a tooltip and
  the file panel are drawn above it.
- No height in the block is a constant: the page's bar and the title row wrap, the banner and the
  notice come and go, `.vbar` is hidden when it has no button. What scrolls starts under the block's
  real end.
- The head does not slide away when the DAG is scrolled sideways, nor change size with its zoom.
- **A low window.** The block takes most of a small phone's height. When less than 200px would be left
  under it (the floor the other Batch tabs use), the title and the figures scroll away with the page,
  and the page's bar, the line of buttons and the head stay (Q3).
- Full page mode: the frame covers the title and the figures, as today. The line of buttons and the
  head stay above the drawing, which scrolls.
- The other tabs do not change, nor does a change of tab leave the page at a wrong place.

The way is the Coder's choice. The Batches page's way, a region under the block that scrolls while the
page does not, fits D7 best. Traps read in the code:

- `.batch.fill` alone is not enough. On a narrow page it moves the PR column above the view
  (`above`, `js/views/batch.js`), and on a narrow touch screen `css/views/batch-views.css` undoes it:
  the page scrolls again and `.head` becomes static.
- With `position: sticky`, the parts have different parents (`.main`, `.batch`, `.gcol`, `.gview`),
  and each stops sticking at the end of its own.
- The paged DAG's box is `overflow: auto hidden`, a scroll container: a head inside it does not stick
  to the page. The head must be outside that box.

### 3. Centring counts the block

Script: `js/views/batch-graph-layout.js` (`scrollerOf`, `regionOf`).

The readable region of a narrow Graph starts under the column head and ends at the bottom of what is
visible (the bottom bar's top on a phone). Opening the page, **Recentre**, the kept place of the
In progress band and the stop of the following on the user's own scroll all work on what really
scrolls. The Batches page's region and the wide view's do not change.

### 4. Texts

- `DESIGN.md` (read first, kept true): "The Batch graph's layout" (the sentence "the single view has
  no head", the narrow case and the "Paged" point, with the centring), "The Batch DAG", "The Batch
  views" and "The Batch page on a phone" where a sentence is no longer true.
- `docs/chantier-web.md`, "The Graph tab": on a narrow window the title, the figures, the line of
  buttons and the head stay, on the DAG tab too.
- The code comments that say otherwise, such as the header of `js/views/batch-graph-view.js`.
- A docs picture that shows a changed view is retaken.

## Out of scope

- The wide Batch page: its top block stays already, and it draws no head (D6).
- The Kanban, Timeline, Gantt and Time cards tabs.
- The headings of the bands (Finished, In progress, Coming): they scroll with their band, as on the
  Batches page.
- The Batches page, and the content or the look of the title row, the figures and the tabs.
- The zoom steps and the widths; the CLI, the server and the cards.

## Evidence

Browser checks run on the demo folder. Tests are in `skills/chantier/scripts/cli/tests/`: few,
parametrized and fast. A check that guards a shipped file reads that file at the head under test, not
a copy. C1 to C13 keep their ids; C1, C2, C5 to C9, C11 and C12 are amended, C14 to C16 are new.

- **C1**: In a browser, on a project's Batch page, for the Graph and the DAG, at 375x812 touch, 700x800
  and 900x700 with a mouse: the title row, the figures, the tabs, the line of buttons and the head are
  at the same place on the screen (within 1px) with the scroll at its top, its middle and its end.
  `elementFromPoint` at the centre of the title, of a figure and of the head returns that element or a
  child of it. If less than 200px is left at one of these sizes, the check is C14's there and the
  report says the height left.
- **C2**: A closed batch's Graph and DAG pass C1 at 375x812, with "closed" and the record's figures.
- **C3**: For the demo's running batch, the head's project, batch, state, merged count and spend are
  those of its column on the Batches page.
- **C4**: At 375x812, with a DAG wider than its box: the head keeps its place and size after a
  sideways scroll and after each zoom step.
- **C5**: With the drawing scrolled, no card or arrow shows through the block or between two of its
  parts; an open menu and the file panel are drawn above it.
- **C6**: At 375x812, after opening the Graph and after **Recentre**, the middle of the In progress
  band is in the middle of the area between the bottom of the head and the top of the bottom bar
  (within 2px), when the scroll can go that far.
- **C7**: In the full page, from the narrow Graph and DAG at 375x812 and 900x700: the line of buttons
  and the head are in sight with the box scrolled to its middle, and −, + and the way out of the full
  page work.
- **C8**: As before the change: the project's Graph and DAG at 1400x860, the Batches page at 375x812
  and 1400x860, and the project's Kanban and Timeline at 375x812 touch and 900x700.
- **C9**: Automated tests on the shipped files: `_phone_paged_graph_keeps_its_buttons` in
  `test_board_phone.py`, kept or replaced by a check that the whole block stays; and, in the Node
  probes (`web_dag_probe.mjs`, `web_batches_probe.mjs` or the like), that the narrow Graph and DAG
  draw one head and that the wide ones draw none.
- **C10**: `scripts/web_narrow_audit.py` finds no new fault at its widths.
- **C11**: `DESIGN.md` and `docs/chantier-web.md` at the head say the new behaviour, and `DESIGN.md` no
  longer says that the single view has no head without the narrow case.
- **C12**: Before and after screenshots in the PR, per `.agents/guidelines/screenshots.guidelines.md`:
  the project's Graph and DAG scrolled down in a narrow window, and the Graph on a phone. The after is
  compared with `intake/multi-project-header.png`: the same parts, in the same order, are in sight. No
  image shows the username or the home folder.
- **C13**: The project's gates of `AGENTS.md` pass for this change, at the PR's head.
- **C14**: At 900x400 with a mouse and at 375x560 touch, for the Graph and the DAG: when less than
  200px is left under the block, the line of buttons and the head stay in sight at the middle of the
  scroll, and the end of the drawing can be reached.
- **C15**: At 375x812 and 900x700, for the Graph and the DAG, the legend and the PR column are under
  the drawing and are reached by scrolling, with their last line whole.
- **C16**: At 900x700, with a paused batch and its banner, C1 holds and the banner stays in the block.

## Questions for the Site Manager

Q1 and Q2 are settled (D5, D6).

- **Q3**: On a small phone the block may leave little room for the graph; the exact height was not
  measured. When less than 200px is left, is it right that the title and the figures scroll away while
  the line of buttons and the head stay? This specification is written so.
