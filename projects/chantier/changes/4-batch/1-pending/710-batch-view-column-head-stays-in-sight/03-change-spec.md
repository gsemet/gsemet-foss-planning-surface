# Batch view: the column head stays in sight while the page scrolls

## Goal

On a project's Batch page in a narrow window, the user scrolls down the Graph and no longer sees what
the column is about: only the line of buttons stays. On the multi-project Batches page, the head of
each column stays in sight. After this change, the project's Batch view does the same: while the page
scrolls, the column's head stays under the page's bar and the line of buttons, in the Graph and in the
DAG.

The defect is shown in `intake/batch-view-scrolled.png`: under the page's bar and the line
**Recentre**, −, +, full page, the cards start at once, with no head.

## Decisions (`02-answers.md`, 2026-12-31)

- **D1**: The scope is the column head in a project's Batch view, Graph and DAG.
- **D2**: It is kept in sight under the page's bar and the button line while the page scrolls, as on
  the multi-project Batches page.
- **D3**: It is done now, in the running batch (the user: "fait la tout de suite dans ce batch").
- **D4**: View only, so no spec critic.

## What happens today: there is no head to keep

Paths are relative to `skills/chantier/scripts/cli/src/chantier/clients/web/`. Read in the code at
`main` 4b79d1d5; nothing was measured in a browser.

`intake/request.md` supposes that the head exists and scrolls away because `.batch .bhd` has `top: 0`.
**The code says otherwise: a project's Batch view draws no column head.**

- `js/views/batches.js` (`head`) is the only place that makes a `.bhd`. It gives it to `graphView` as
  the column's `head`.
- `js/views/batch.js` calls `graphView` with a column that has no `head`, for a live batch and for a
  closed one. `DESIGN.md`, "The Batch graph's layout", says it: "the single view has no head".
- `js/views/batch-dag.js` (`dagView`) has no columns and no head.

So a change of `top` alone would change nothing on this page. The head must first be drawn, then kept
in sight. What it holds is not in the answers: this specification takes the Batches page's head, the
one the user points to, and asks for a confirmation (Q1).

The view is "paged" (`.gview.paged`: the page scrolls, not the view's box) on a page of 960px or less
and on a narrow touch screen. On a wider page the view fills the window and scrolls in its own box.

## What changes

### 1. A head in the paged Graph and DAG (D1; content subject to Q1)

Scripts: `js/views/batch.js`, `js/views/batch-graph-view.js`, `js/views/batch-dag.js`, and
`js/views/batches.js` if the head's markup is shared from there.

- The paged Graph and the paged DAG draw one head, the same on both tabs, for a live batch and for a
  closed one.
- It shows what the Batches page's head shows, in the same look (`.bhd`, `.btitle`, `.bfacts`): the
  project's mark and name, the batch's id, the state's icon and word, the CRs merged of the total, the
  spend. For the same batch, the figures equal those of the Batches page.
- A closed batch takes them from its record (`mergedOf`, `totalOf`, `cost_usd`) and reads "closed"
  (`costs.receipt_state_closed`). A missing spend reads as `usd` words it elsewhere.
- The project's name is plain text there, not a link: the user is already on the page it would open.
- The markup has one source for both pages, not a copy.
- No new word: the labels exist in English and in French. No new colour: tokens only.
- The Batches page's own heads do not change.

### 2. The head stays in sight (D2)

Styles: `css/views/batch-graph.css`, and `css/views/batch-dag.css` if the DAG needs it.

- While the page scrolls, the head is directly under the line of buttons, which is itself directly
  under the page's bar (`.main > .head`), with no gap where a card or an arrow shows through.
- Neither height above it is a constant: the page's bar has its real height as `--head-height`
  (`bindHeight`, `js/ui/header.js`), and the line of buttons (`.vbar`) may grow, or be hidden when it
  has no button. The head follows both.
- Its ground is opaque and as wide as the view's box. It is above the cards, the arrows and the
  shadows, and below the page's bar, the menus, the tooltips and the file panel.
- At the top of the page it sits between the line of buttons and the drawing, with no jump when it
  starts to stick. It leaves with the view once the view has scrolled past.
- **The trap**: `position: sticky` holds to the nearest scroll container. The paged Graph's box is
  `overflow: clip`, which is safe. The paged DAG's box is `overflow: auto hidden`, so a head inside it
  would not stick to the page; there the head must be outside the box. It also must not slide away
  when the DAG is scrolled sideways or change size with the DAG's zoom.
- One way that covers all of this is a single sticky block, outside the box, that holds the line of
  buttons and the head. The Coder chooses.
- In the full page, opened from a paged view, the box scrolls in itself: the head stays above the
  drawing there too, and no offset for the page's bar applies.

### 3. Centring counts the head

Script: `js/views/batch-graph-layout.js`.

`regionOf` starts a paged view's readable region under the page's bar and the stuck line. It now
starts under the head as well, so that opening the page, **Recentre** and the kept place of the
In progress band work on what is really visible. The region of a view that scrolls in its box, and
the Batches page's, do not change.

### 4. Texts

- `DESIGN.md` (read first, kept true): "The Batch graph's layout" (the sentence "the single view has
  no head", and the "Paged" point, with the centring), and "The Batch DAG" (its paged view).
- `docs/chantier-web.md`, "The Graph tab": the head stays with the line of buttons, on the DAG tab too.
- The header comment of `js/views/batch-graph-view.js` ("one column, no head").
- A docs picture that shows a changed view is retaken.

## Out of scope

- The wide Batch page, where the view fills the window: it draws no head and does not change (Q2).
- The Kanban, Timeline, Gantt and Time cards tabs.
- The headings of the bands (Finished, In progress, Coming): they scroll with their band, as on the
  Batches page.
- The Batches page, the page's title row, the four figures, the tabs line and the bottom bar.
- The zoom steps and the widths; the CLI, the server and the cards.

## Evidence

Browser checks run on the demo folder. Tests are in `skills/chantier/scripts/cli/tests/`: few,
parametrized and fast. A check that guards a shipped file reads that file at the head under test, not
a copy.

- **C1**: In a browser, on a project's Batch page, for the Graph and the DAG, at 375x812 touch, 700x800
  and 900x700 with a mouse, with the page scrolled to its middle: the top of `.vbar` is at the bottom
  of `.main > .head`, the top of the head is at the bottom of the line of buttons (each within 1px or
  overlapping with no gap), and `elementFromPoint` at the head's centre returns the head or a child of
  it. Before the change there is no head.
- **C2**: A closed batch's Graph and DAG pass C1 at 375x812, with "closed" and the record's figures.
- **C3**: For the demo's running batch, the head's project, batch, state, merged count and spend are
  those of its column on the Batches page.
- **C4**: At 375x812, with a DAG wider than its box: the head keeps its place and size after a
  sideways scroll and after each zoom step.
- **C5**: With the head stuck, no card or arrow shows through it or between it and the line; an open
  menu and the file panel are drawn above it.
- **C6**: At 375x812, after opening the Graph and after **Recentre**, the middle of the In progress
  band is in the middle of the area between the bottom of the head and the top of the bottom bar
  (within 2px), when the page can scroll that far.
- **C7**: In the full page, from the paged Graph and DAG at 375x812 and 900x700: the head is in sight
  with the box scrolled to its middle, and −, + and the way out of the full page work.
- **C8**: At 1400x860 the project's Graph and DAG, and at 375x812 and 1400x860 the Batches page, are as
  before the change.
- **C9**: Automated tests on the shipped files: a check beside `_phone_paged_graph_keeps_its_buttons`
  in `test_board_phone.py` that the paged head sticks under the line; and, in the Node probes
  (`web_dag_probe.mjs`, `web_batches_probe.mjs` or the like), that the paged Graph and DAG draw one
  head and that the wide ones draw none.
- **C10**: `scripts/web_narrow_audit.py` finds no new fault at its widths.
- **C11**: `DESIGN.md` and `docs/chantier-web.md` at the head say the new behaviour, and `DESIGN.md` no
  longer says that the single view has no head without the paged case.
- **C12**: Before and after screenshots in the PR, per `.agents/guidelines/screenshots.guidelines.md`:
  the project's Graph and DAG scrolled down in a narrow window, and the Graph on a phone. No image
  shows the username or the home folder.
- **C13**: The project's gates of `AGENTS.md` pass for this change, at the PR's head.

## Questions for the Site Manager

- **Q1**: The project's Batch view has no column head today, so there is none to keep in sight. Is the
  wanted head the one of the Batches page (project, batch, state, merged of total, spend)? This
  specification is written so. The other reading of "l'entête" is the heading of the band being read
  ("Finished", with its count) staying in sight; the Batches page does not do that, and it would be
  another change.
- **Q2**: On a wide window the page does not scroll, and the title row and the four figures stay in
  sight above the view. Is it right that no head is drawn there? This specification is written so.
