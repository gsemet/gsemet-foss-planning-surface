# Batch Graph: one view for one or many projects, in aligned bands

Destination: running batch `batch-36`. Written from `01-intent.md` and `02-answers.md` (2026-12-16), against
the code at `d0979f60` on `main`, which holds CR-644 (the Batches page, merged). Code paths are under
`skills/chantier/scripts/cli/src/chantier/clients/web/`, called WEB here, unless they start with another root
folder. Tests are under `skills/chantier/scripts/cli/tests/`.

The reference picture is `work/prototypes/D-multi-project-page.html` in this CR's folder, approved by the user
(Q17). Its data are invented and it stays there. Where the picture and this text differ, this text rules.

"(Question N)" marks a point the answers leave open. The questions are at the end, each with a proposal.

## Goal

The owner loves the Graph of a batch and wants it clearer, and the same everywhere: what is finished on top,
what runs in the middle, what comes at the bottom, opened on what runs now. The Batch page's Graph tab (one
project) and the Batches page of "All projects" (several) become one view, with one column or many.

## What the user gets

| Source | Decision |
| --- | --- |
| Q1 | The graph is vertical. Each zone is a full-width background band with a heading: its word and its number of CRs. |
| Q8 | Finished on top, In progress in the middle, Coming at the bottom. This is today's order. The order of CRs inside a band and the direction of the arrows do not change. |
| Q4 | It lands after CR-644 and changes it. |
| Q6 | The bands line up across the columns: a band is as tall as the tallest of its kind. |
| Q17 | Every band is drawn in every column, empty or not, with one project too. An empty band says so ("Nothing in progress"). |
| Q17 | In a band taller than its CRs, Finished's CRs sit at the bottom of the band, In progress's and Coming's at the top. |
| Q7 | A shadow at the top and at the bottom edge says that there is more to scroll to. |
| Q9 | One vertical scroll for the whole row: the columns scroll together. |
| Q10 | Dragging the background moves the view, sideways too, as in the Gantt. Never from a card, a link or a button. |
| Q11 | One view to maintain, whether it shows one project or several. |
| Q12 | A "Narrow columns" button reduces the columns' width drastically, to show many of them. |
| Q15, Q17 | The `‹ › − +` group of the Timeline and the Gantt. `−` and `+` change the columns' width in steps, and so does Ctrl + wheel. With one project they change the cards' width. |
| Q17 | A narrow card keeps its number, its state icon and its title on two lines. |
| Q13 | The arrows are the dependencies, from the CR that finishes first to the one that depends on it. A legend at the bottom of the view says so. It also lists the state icons (Q17). |
| Q17 | All dependencies are drawn and always visible. One whose first CR is finished is dashed and lighter, and the legend says "A is finished: nothing to wait for". A ring marks where an arrow starts. |
| Q16, Q17 | On hover, the linked cards and arrows stand out and the others are dimmed. No "before" or "after" word appears. |
| Q14 | The view loads centred on the middle of the In progress band, everywhere. |
| Q17 | After loading, it follows In progress as CRs move, until the user moves it up or down. Then it stays, and one "Recentre" button shows for the page. A sideways move does not stop the following. |
| Q17 | The shadows, the drag and the legend also apply with one project. |

## What changes

### 1. One view, two pages that use it (Q11)

A module of its own, `js/views/batch-graph-view.js` (the Coder may pick another name), holds everything the two
pages share: the scroll box, the columns, the bands and their alignment, the centring and "Recentre", the
shadows, the drag, the width and its buttons, the legend, the hover and the redraw of the arrows. It takes a
list of columns, each with its project, its rows, its batch and what its head shows. It knows nothing of where
the rows come from.

- `js/views/batches.js` keeps only what belongs to "All projects": which projects have an open batch, the
  `project` subscriptions (at most 20), the columns' heads, and opening a CR in its own project's panel.
- `js/views/batch.js` gives the view one column for its Graph tab. Its `graphTab` listeners, `openOnProgress`,
  `viewTop` and `viewBottom` go away: the view has its own scroll box.
- `js/views/batch-graph.js` keeps the cards, the bands' markup and the arrows. Its `badge`, its arrow marker and
  its light functions stay shared with the Gantt, which must look and behave as before.
- No second implementation of the bands, the centring, the drag or the legend remains in either page.

The data the board sends do not change. No file outside the web client, its tests, its docs and its screenshot
script changes.

### 2. The scroll box

- One box scrolls both ways and holds every column (Q9). The per-column boxes (`.bbody`, `data-colbox`) go.
- With several projects the column heads stay in view at the top of the box while the bands move under them,
  and move sideways with their columns. A head keeps what it shows today, except its "Recentre".
- The Graph tab of the Batch page joins the tabs that fill the window's height (`FILL_TABS`), with its one box
  inside. The PR column then behaves as it does beside the Timeline and the Gantt: at 960px of page and less it
  is the folded panel above the view (Question 3).
- The box can be focused and scrolled with the keyboard, and has a name for a screen reader, as today's has.
- A live update keeps the scroll position, both ways, except where the centring below moves it.

### 3. The bands

- Three bands in every column: `finished`, `progress`, `coming`, in this order, with the tests of state of
  today's `BANDS`. An empty band is no longer filtered out.
- The heading holds the word and the count of that column's CRs in the band. Words for an empty band:
  "Nothing finished yet", "Nothing in progress", "Nothing queued", each with its French pair.
- The backgrounds run across the whole width of the content, behind the gaps between columns too, so the eye
  reads one band over many projects. As in the picture: Finished `--band`, In progress `--accent-tint` between
  two `--accent-line` borders, Coming the page's dotted ground. No new colour.
- Each band's height is the tallest of its kind over the columns shown (Q6). It is computed again when a CR
  changes state, a column comes or goes, the width changes, the box is resized or the font is loaded.
- `ordered` (a CR after those it waits for, ties in the record's order) does not change.
- A column with no record yet, or refused, and an open batch with no CR: Question 6.

### 4. Centring, following and "Recentre"

- The target is always the middle of the In progress band, placed at the middle of the part of the box that is
  visible under the column heads. The scroll stops at both ends of the content.
- The table of four cases (`targetOf` in `js/model/centring.js`) and the per-column `follow` state go. The
  module keeps what is still used (`signature`, `scrollFor`).
- The view centres when it is first drawn with a graph, and, while it follows, when the states of any shown
  column's CRs change, when a column comes or goes, and when the box, the width of the columns or the font
  changes the layout. An update that changes only a cost or an age moves nothing.
- A vertical move by the user (wheel, key, finger, scrollbar or drag) stops the following for the whole page. A
  sideways move does not. A scroll made by the browser or by a resize does not either.
- Once stopped, the view stays where the user put it: when bands above grow or shrink, the In progress band
  keeps its place on the screen, as in the picture.
- One "Recentre" button for the page. It shows only while the view does not follow, and keeps its place when
  hidden so that nothing moves. A press centres at once and follows again. Leaving the page and coming back
  loads centred again.

### 5. The shadows (Q7)

Two soft gradients inside the box, one under the column heads and one at the bottom edge, about 34px high. Each
shows only while there is content beyond its edge and takes no pointer event. With content that fits, neither
shows.

### 6. Moving and the columns' width

- **Drag** (`js/ui/pan-drag.js`): the view uses the single box on both axes. The mode that moves two boxes at
  once was written for CR-644's page only; it is removed with its test once nothing uses it.
- **Buttons** (`panControls`, `js/ui/pan.js`): `‹` and `›` move the view sideways. `−` and `+` step the width,
  and are disabled at the two ends.
- **Steps**, from the picture: 124, 180, 260, 400 (at first) and 540px with several projects; 280, 400, 540, 720
  (at first) and 960px with one. The widths replace `--batches-col-width` and `--graph-width`. A column never
  gets wider than the box with one project.
- **Ctrl + wheel** steps the width too and does not zoom the browser's page. A plain wheel scrolls.
- After a change of width, the column under the pointer (else the one at the middle of the box) keeps its place.
- **"Narrow columns"** jumps to 124px. Pressed again, as "Wide columns", it goes back to 400px. It carries
  `aria-pressed`, and does not show with one project, as in the picture.
- Whether the width is kept after a reload: Question 4.
- The buttons and "Recentre" sit on one line above the box, and the legend on one line below it, outside what
  scrolls.

### 7. The cards and heads by width

- 300px and more: today's card.
- Under 300px: the phase, the folder's name and the cost leave the card, and the title wraps.
- Under 240px: the number, the state's icon and the title on two lines (Q17). The full title and the state's
  word stay available as the card's tooltip and to a screen reader. The head shows the project's name over the
  batch's id, `merged/total` and the state's icon, with no spend.
- At every width a card opens its CR's folder, by a click or the keyboard.

### 8. The arrows

- `drawEdges` draws the dependencies over all the rows of a column, finished ones included. Today it keeps only
  the rows not finished. Which of the declared dependencies are drawn: Question 2.
- An arrow whose first CR is finished is dashed (3 3) and at half opacity.
- A small ring (radius about 3.5px) marks the start of an arrow. The head stays one per waiting CR.
- Arrows keep their lanes at the right of the cards, with room for them at the narrowest width too. An arrow
  that points up starts near the top of its CR's right edge, one that points down near the bottom.
- The arrows are drawn within one column, never between two projects.
- On hover or focus: the CR, every CR it waits for, every CR that waits for it, and the arrows between them stand
  out; the rest of that column is dimmed; the other columns do not change. No word is added (Q16).

### 9. The legend (Q13)

One line at the bottom of the view, with one project or several. It wraps on a narrow page.

- "A → B", then "Dependency: B depends on A, A finishes first".
- The dashed arrow, then "A is finished: nothing to wait for".
- The state icons, each with its word. Which states: Question 5.

Every string is a key in both languages (`js/i18n/en*.js` and `fr*.js`). `batch.arrow`, read in the "States and
arrows" tooltip of the title row, says that arrows are drawn only between unfinished CRs: it is corrected. That
tooltip stays, because the other tabs use it. The line under today's graph, `batch.graph_hover`: Question 5.

### 10. Styles, design rules and docs

- `css/views/batch-graph.css`, `css/views/batches.css`, `css/views/batch-views.css`, `css/tokens.css`: the rules
  above. Rules left with no user are removed.
- `DESIGN.md` is read first and kept true: "The Batch graph's arrows", "The Batch graph's layout", "The Batch
  views: height, navigation and zoom", "The Batch page on a phone", "The Batches page" and the table of tokens.
  The one view is described once, and the two pages refer to it.
- `docs/chantier-web.md`: the Batches paragraph, the Graph tab, the closed batch and the phone paragraphs. The
  images `batches-*` and `batch-graph-*` of `docs/chantier-web/` are retaken with `just docs-screenshots`.
- `scripts/docs_screenshots.py` waits for `.batches .bcol .graph`: it is kept working with the new markup.

### 11. Other CRs of the batch

- CR-643 (the Gantt's mouse drag) may change `js/ui/pan-drag.js`, `js/ui/pan.js` and `css/views/batch-views.css`,
  which this CR changes too. The one that lands second rebases on the other, and the Gantt's drag must still work.
- CR-638 (the Timeline's slots) adds words to `js/i18n/en-batch.js` and `fr-batch.js` and edits the docs. The
  overlap is small.

Neither is a dependency.

## Out of scope

- The order of CRs inside a band, and the data read (the intent).
- The Kanban, the Timeline, the Gantt and its arrows, the time cards and the PR cards.
- Reversed bands, horizontal bands (prototypes B and C) and arrows between projects.
- "Before" and "after" words on hover (Q16).
- Any write from this view, and `chantier live`.
- Rebuilding the dependencies that an old closed batch did not record.

## Evidence

**Tests**, reading the shipped files at the head under test, few and fast:

1. `web_batches_probe.mjs` and `test_board_web_menu.py`: the view run under Node gives three bands per column, in
   order, with their counts and empty words, for one column and for several; the centring target is the middle of
   In progress, full or empty; the scroll stops at both ends; a cost changes no signature. The test of the old
   table is replaced.
2. The same probe: the width steps and their two ends, and the narrow toggle.
3. `test_board_graph_arrows.py`: an arrow from a finished CR is drawn and marked as met; one head per waiting CR.
   Its assertions on `rows.filter(isOpen)`, `scrollIntoView` and the hidden sideways overflow are replaced.
4. `test_board_pan_web.py`: the drag on one box both ways, the touch exception, and no two-box mode left.
5. Both languages hold every new key. The design tests (`test_board_design.py`) pass with no new colour.
6. A check that `batch.js` and `batches.js` both use the one view.

**In a real browser**, by the Verifier at the pushed head, on the demo with two projects and on one project:

1. Both pages open with the middle of In progress at the middle of the visible box, also when it is empty.
2. The tops of each band are at the same height in all columns (measured, within 1px), before and after a CR
   changes state.
3. A CR that changes state while the view follows re-centres it. After a vertical wheel and after a vertical
   drag it does not, and one "Recentre" shows. After a sideways drag it still follows. "Recentre" works.
4. A drag from the background moves the view both ways. A press on a card, a link or a button does not.
5. Each shadow shows and hides as the scroll reaches an end.
6. `−`, `+`, Ctrl + wheel and "Narrow columns" at every step: no card cut, arrows on their cards, the column in
   place.
7. Hover and focus: linked cards and arrows stand out, the others are dimmed, in that column only, with no
   "before" or "after" word.
8. The Gantt's drag, badges, arrows and hover are as before.
9. `scripts/web_narrow_audit.py` on both pages at 375, 600, 760, 900 and 1100px: the page itself never scrolls
   sideways.

**Screenshots** in the PR, before and after, by `.agents/guidelines/screenshots.guidelines.md`: the Graph tab and
the Batches page, desktop and phone, plus the narrow columns (after only), on the demo. No image shows a username
or a home folder.

**Gates**: the PR's `check` jobs and `just scenario (ubuntu-latest)` green at its head. The change is in the CLI's
package, so `chantier gate <cr> scenario` also passes on Windows at the head before the PR is called ready.

## Questions for the Chief of Staff

1. **A closed batch's record on the Graph tab.** Today it shows only the Finished band, with no arrow, and no
   click. The answers say "every band in every column" and "all dependencies", but do not name closed batches.
   Proposal: the same view, with its shadows, drag, width and legend, but only the Finished band, opened at its
   top, with the recorded dependencies dashed; the notes on missing dependencies stay. Two empty bands would say
   nothing on a batch that is over.
2. **Which dependencies are "all"?** Today an arrow already implied by a chain of others is not drawn (A → C when
   A → B → C). The mock draws every declared one. Proposal: every declared one, as in the approved mock. The cost
   is more lines in a stack batch whose CRs name several CRs below them.
3. **Phone and narrow pages.** The grill did not cover them. Proposal: at 760px of page and less, the Batches page
   keeps one column per screen with the sideways snap, until the user narrows the columns, which turns the snap
   off; a finger scrolls as the browser does, with no drag; the Graph tab fills the screen as the Timeline does,
   with the PR list in its folded panel above. That last point changes today's phone page, where the PRs come
   after the graph.
4. **Is the chosen width kept?** Proposal: yes, in the browser, as the Kanban's zoom is, with one value for one
   project and one for several. The other choice is the first width again at each load.
5. **What the legend lists, and the hint line.** The mock shows five states (queued, working, blocked, ready,
   merged), but a card can show others: findings, draft, local, waits, done, cancelled, abandoned. Proposal: list
   the states present in the view, in the order of `STATE_ORDER`, then cancelled and abandoned; and remove the
   line "Hover a CR to see what it waits for…" so that only the legend is under the view.
6. **A column with nothing to draw.** Proposal: a column that is loading or was refused shows its sentence
   in the In progress band, and has no counts. A batch open with no CR yet shows the three empty bands on the
   Batches page; the Batch page keeps its sentence "no CR yet" and no tabs.
7. **The column head with one project.** The mock draws it there too (project, batch, state, figures). The Batch
   page already shows all of it above. Proposal: no head with one project.
