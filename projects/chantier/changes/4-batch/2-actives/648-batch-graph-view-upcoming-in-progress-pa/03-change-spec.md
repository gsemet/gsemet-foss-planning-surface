# Batch Graph: one view for one or many projects, in aligned bands

Destination: running batch `batch-36`. Written from `01-intent.md` and `02-answers.md` (2026-12-16), against
the code at `d0979f60` on `main`, which holds CR-644 (the Batches page, merged). Code paths are under
`skills/chantier/scripts/cli/src/chantier/clients/web/`, called WEB here, unless they start with another root
folder. Tests are under `skills/chantier/scripts/cli/tests/`.

The reference picture is `work/prototypes/D-multi-project-page.html` in this CR's folder, approved by the user
(Q17). Its data are invented and it stays there. Where the picture and this text differ, this text rules.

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
| Q19 | A closed batch's Graph tab is the new view with the Finished band only, opened at its top, its recorded dependencies dashed. |
| Q20 | "All dependencies" means every declared one, even when a chain of others implies it. |
| Q21 | On a phone or a narrow screen the Graph tab keeps today's page: it is not made full-screen, and the PR list stays below the graph. The Batches page keeps what it does there today. |
| Q22 | The chosen width is kept in the browser after a reload. |
| Q23 | The legend lists the states present in the view. Today's line "Hover a CR to see what it waits for…" goes. |
| Q24 | A column with nothing to draw says why in its In progress band. An open batch with no CR yet shows three empty bands on the Batches page, and today's sentence on the Batch page. |
| Q25 | No column head with one project. |
| Q26 | An arrow is dashed only once its first CR is merged or done. From a cancelled or abandoned CR it stays solid. |
| Q27 | On hover, only the arrows that start or end at the hovered CR stand out. |
| Q28 | With one project, `−` and `+` skip the widths that change nothing and grey at the real limit. `‹` and `›` are hidden, as on the Timeline. |

## What changes

### 1. One view, two pages that use it (Q11)

A module of its own, `js/views/batch-graph-view.js` (the Coder may pick another name), holds everything the two
pages share: the scroll box, the columns, the bands and their alignment, the centring and "Recentre", the
shadows, the drag, the width and its buttons, the legend, the hover and the redraw of the arrows. It takes a
list of columns, each with its project, its rows, its batch and what its head shows. It knows nothing of where
the rows come from.

- `js/views/batches.js` keeps only what belongs to "All projects": which projects have an open batch, the
  `project` subscriptions (at most 20), the columns' heads, and opening a CR in its own project's panel.
- `js/views/batch.js` gives the view one column for its Graph tab, live (`graphTab`) or closed (`recorded()`).
  Its own scroll on opening (`openOnProgress`, `viewTop`, `viewBottom`, `opened`) goes: the view centres itself,
  in its box or in the page (sections 2 and 4).
- `js/views/batch-graph.js` keeps the cards, the bands' markup and the arrows. Its `badge`, its arrow marker and
  its light functions stay shared with the Gantt, which must look and behave as before.
- No second implementation of the bands, the centring, the drag or the legend remains in either page.

The data the board sends do not change. No file outside the web client, its tests, its docs and its screenshot
script changes.

### 2. Where the view scrolls

**The Batches page, at every width, and the Graph tab on a wide screen.** One box scrolls both ways and holds
every column (Q9). The per-column boxes (`.bbody`, `data-colbox`) go.

- With several projects the column heads stay in view at the top of the box while the bands move under them,
  and move sideways with their columns. A head keeps what it shows today, except its "Recentre". With one
  project there is no head (Q25).
- "Wide" is a page of more than 960px (`pageNarrow(WIDE)`) that is not on the narrow touch screen
  (`NARROW_TOUCH` in `js/views/batch-touch.js`). There the Graph tab fills the window's height as the Timeline
  does, with the PR column beside it, capped at the view's height. A closed batch's Graph tab does the same, with
  no PR column. Its other tabs do not change.

**The Graph tab on a narrow screen (Q21).** Everywhere else the Graph tab keeps today's page:

- The view is as tall as its content, the page scrolls up and down, and the PR list stays where it is today:
  below the graph at 960px of page and less, with its cap and its inner scroll. It is not the folded panel above.
- There is no full-screen frame, no thin "back to the top" bar, no scroll snap, and the breadcrumb bar keeps its
  place. So `.batch.fill`, which brings all of these, is not set on the Graph tab there.
- The bands, the arrows, the legend, the width buttons and the hover are the same as on a wide screen.
- Passing from wide to narrow, or back, redraws the view the right way without a reload.

**The Batches page on a phone (Q21)** keeps what CR-644 does: at 760px of page and less, one column fills the
row's width and the row snaps from one column to the next. The columns' width steps have no effect there, so
`−`, `+` and "Narrow columns" are not shown, and the kept width is not changed. The columns scroll up and down
together there too.

**In both cases** the box can be focused and scrolled with the keyboard, and has a name for a screen reader, as
today's has. A live update keeps the scroll position, both ways, except where the centring below moves it. A
finger scrolls as the browser does, with no drag of ours.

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
- A column that is loading or was refused shows its sentence (`batches.no_graph` and today's loading words) in
  the In progress band, and no counts (Q24).
- An open batch with no CR yet shows its three empty bands on the Batches page. The Batch page keeps today's
  `noCrYet` sentence and shows no graph (Q24).
- A closed batch shows the Finished band only (Q19). The two notes on missing dependencies stay above it, and a
  click on a card opens nothing, as today.

### 4. Centring, following and "Recentre"

- The target is always the middle of the In progress band, empty or not, placed at the middle of what is
  visible: under the column heads in the box or, when the page scrolls (section 2), between the sticky breadcrumb
  bar and the phone's bottom bar. The scroll stops at both ends of the content.
- The rule is one; only the element that scrolls differs. The table of four cases (`targetOf` in
  `js/model/centring.js`) and the per-column `follow` state go. The module keeps what is still used (`signature`,
  `scrollFor`).
- The view centres when it is first drawn with a graph, and, while it follows, when the states of any shown
  column's CRs change, when a column comes or goes, and when the box, the width of the columns or the font
  changes the layout. An update that changes only a cost or an age moves nothing.
- A vertical move by the user (wheel, key, finger, scrollbar or drag) stops the following for the whole view. A
  sideways move does not. A scroll made by the browser or by a resize does not either. When the page scrolls, a
  vertical move of the page counts, so a user who went down to the PR list is never pulled back up.
- The Graph tab follows only while it is the open tab: it never scrolls the page under another tab.
- Once stopped, the view stays where the user put it: when bands above grow or shrink, the In progress band
  keeps its place on the screen, as in the picture.
- One "Recentre" button for the page. It shows only while the view does not follow, and keeps its place when
  hidden so that nothing moves. A press centres at once and follows again. Leaving the page and coming back
  loads centred again.
- A closed batch opens at the top of its Finished band (Q19). It has nothing to follow and no "Recentre".

### 5. The shadows (Q7)

Two soft gradients inside the box, one under the column heads (at the top edge with one project) and one at the
bottom edge, about 34px high. Each shows only while the box has content beyond its edge, and takes no pointer
event. With content that fits, neither shows. So the Graph tab has none on a narrow screen, where the box is as
tall as its content and the page scrolls as it does today.

### 6. Moving and the columns' width

- **Drag** (`js/ui/pan-drag.js`): the view uses the single box on both axes. The mode that moves two boxes at
  once was written for CR-644's page only; it is removed with its test once nothing uses it. The drag of a single
  box, which the Gantt uses, keeps its behaviour and its call.
- **Buttons** (`panControls`, `js/ui/pan.js`): `‹` and `›` move the view sideways, and are hidden when nothing
  scrolls sideways, which is always so with one project (Q28). `−` and `+` step the width, and are disabled at
  the two ends.
- **Steps**, from the picture: 124, 180, 260, 400 (at first) and 540px with several projects; 280, 400, 540, 720
  (at first) and 960px with one. The widths replace `--batches-col-width` and `--graph-width`.
- **One project** (Q28): the column is never wider than its box. Steps that would draw the same width are
  skipped, so each press changes something, and a button is greyed at the real limit. In a box of 600px, for
  instance, the first `−` goes to 540px and `+` is grey.
- **Ctrl + wheel** steps the width too and does not zoom the browser's page. A plain wheel scrolls.
- After a change of width, the column under the pointer (else the one at the middle of the box) keeps its place.
- **"Narrow columns"** jumps to 124px. Pressed again, as "Wide columns", it goes back to 400px. It carries
  `aria-pressed`, and does not show with one project, as in the picture.
- **The width is kept** (Q22) in the browser through the store's `pref` and `setPref`, as the Kanban's zoom is,
  with one value for one project and one for several. The same value holds for every project. An unknown value
  gives the first width, and a storage that refuses leaves the choice to the page's life.
- The buttons and "Recentre" sit on one line above the box, and the legend on one line below it, outside what
  scrolls in the box.

### 7. The cards and heads by width

- 300px and more: today's card, with the lighter variant the phone has today.
- Under 300px: the phase, the folder's name and the cost leave the card, and the title wraps.
- Under 240px: the number, the state's icon and the title on two lines (Q17). The full title and the state's
  word stay available as the card's tooltip and to a screen reader. The head shows the project's name over the
  batch's id, `merged/total` and the state's icon, with no spend.
- At every width a card of a live batch opens its CR's folder, by a click or the keyboard.

### 8. The arrows

- `drawEdges` draws every declared dependency whose two CRs are in the column, finished ones included (Q20). It
  uses `edges` in place of `reducedEdges` over the open rows. `reducedEdges` (`js/model/semantics.js`) is removed
  if nothing uses it any more.
- An arrow whose first CR is merged or done is dashed (3 3) and at half opacity. Every other arrow is solid,
  those from a cancelled or abandoned CR included (Q26).
- A small ring (radius about 3.5px) marks the start of an arrow. The head stays one per waiting CR.
- Arrows keep their lanes at the right of the cards, with room for them at the narrowest width too. An arrow
  that points up starts near the top of its CR's right edge, one that points down near the bottom.
- The arrows are drawn within one column, never between two projects.
- On hover or focus: the CR, every CR it waits for, every CR that waits for it, and the arrows that start or end
  at the hovered CR stand out (Q27). An arrow between two other lit CRs does not. The rest of that column is
  dimmed; the other columns do not change. No word is added (Q16).

### 9. The legend (Q13)

One line at the bottom of the view, with one project or several, live or closed. It wraps on a narrow page.

- "A → B", then "Dependency: B depends on A, A finishes first".
- The dashed arrow, then "A is finished: nothing to wait for".
- The state icons, each with its word: the states present in the view (Q23), in the order of `STATE_ORDER`, then
  cancelled and abandoned. The list follows the live updates.

Every string is a key in both languages (`js/i18n/en*.js` and `fr*.js`). `batch.arrow`, read in the "States and
arrows" tooltip of the title row, says that arrows are drawn only between unfinished CRs: it is corrected. That
tooltip stays, because the other tabs use it. `batch.graph_hover`, the line under today's graph, is removed with
its French pair (Q23).

### 10. Styles, design rules and docs

- `css/views/batch-graph.css`, `css/views/batches.css`, `css/views/batch-views.css`, `css/tokens.css`: the rules
  above. Rules left with no user are removed.
- `DESIGN.md` is read first and kept true: "The Batch graph's arrows", "The Batch graph's layout", "The Batch
  views: height, navigation and zoom" (its first lines say that the Graph and a closed batch's record scroll with
  the page, and "Navigation" names the drag of two boxes), "The Batch page on a phone", "The Batches page" and
  the table of tokens. The one view is described once, and the two pages refer to it.
- `docs/chantier-web.md`, every paragraph that says otherwise today:
  - "Batches": its own box per column, the line between finished and coming, "Recentre";
  - the Graph tab: "up to three bands", a band with no CR not drawn, arrows only while neither CR is finished,
    the one scroll on opening;
  - the title row and the tabs, where the legend and the way to move in each tab are described;
  - the closed batch: "with no arrow" becomes the dashed recorded dependencies;
  - the PR column and "On a phone": read again, and changed only where no longer true. The PR list stays after
    the graph on a phone.
- The images `batches-*` and `batch-graph-*` of `docs/chantier-web/` are retaken with `just docs-screenshots`, and
  `batch-closed-*` when it shows the graph.
- `scripts/docs_screenshots.py` waits for `.batches .bcol .graph`: it is kept working with the new markup.

### 11. Other CRs

None is a dependency. Whichever lands second rebases and keeps both intents.

| CR | What it shares with this one |
| --- | --- |
| CR-643, the Gantt's mouse drag (batch-36, PR in draft) | It turned out to add tests only: `test_web_pan_drag.py` and `web_pan_drag.mjs`, which run the real `js/ui/pan-drag.js`. They must stay green, unchanged, when the two-box mode goes. |
| CR-638, the Timeline's slots (batch-36) | Words in `js/i18n/en-batch.js` and `fr-batch.js`, `DESIGN.md`, the docs. Small. |
| CR-646, shadows on the Kanban's columns (batch-36) | It draws the same kind of shadow. The second to land reuses the first one's token or measure when the look is the same. |
| `web-let-the-user-collapse-the-sidebar` (inbox) | `css/views/batch-views.css`, `css/tokens.css`, `DESIGN.md`, `docs/chantier-web.md`. It moves the menu to the bottom at 1000px of window, so the bottom bar's height is read from the page, never tied to 760px here. A sidebar that folds resizes the box, which section 4 handles. |
| `board-timeline-of-an-old-batch-says-its-…` (inbox) | `recorded()` in `js/views/batch.js`, and `DESIGN.md` on closed batches. It changes the other tabs of a closed batch, this CR its Graph tab. |

## Out of scope

- The order of CRs inside a band, and the data read (the intent).
- The Kanban, the Timeline, the Gantt and its arrows, the time cards and the PR cards.
- The place of the PR list on a narrow screen, and a full-screen Graph tab there (Q21).
- Reversed bands, horizontal bands (prototypes B and C) and arrows between projects.
- "Before" and "after" words on hover (Q16).
- Any write from this view, and `chantier live`.
- Rebuilding the dependencies that an old closed batch did not record.

## Evidence

**Tests**, reading the shipped files at the head under test, never a copy, few and fast:

1. `web_batches_probe.mjs` and `test_board_web_menu.py`: the view run under Node gives three bands per column, in
   order, with their counts and empty words, for one column and for several, and one band for a closed batch; the
   centring target is the middle of In progress, full or empty; the scroll stops at both ends; a cost changes no
   signature. Existing tests that change:
   - `test_centring_targets_follow_the_spec_table`: the old table goes, replaced by the one target;
   - `test_the_batches_page_centres_by_the_table_and_follows_until_the_user_moves`: it reads the shared view, and
     no longer asks for `targetOf`;
   - `test_the_columns_are_the_open_batches_in_picker_order`: one "Recentre" for the page, not one per column.
2. The same probe: the width steps and their two ends, the steps skipped with one project, and the narrow toggle.
3. `test_board_graph_arrows.py`: an arrow from a merged or done CR is drawn and marked as met, one from a
   cancelled or abandoned CR is drawn and is not; an implied dependency is drawn. Existing assertions that change:
   - in `test_the_graph_draws_one_column_in_bands_and_the_open_waits_only`: `reducedEdges(` with no bare `edges(`,
     `rows.filter(isOpen)`, the `max-width: var(--graph-width)` of `.graph` and the `overflow-x: hidden` of
     `.gscroll`;
   - in `test_the_batch_page_on_a_phone_opens_on_the_graph_with_one_row_of_figures`: `let opened = false;`, the one
     `scrollIntoView`, `viewTop()` and `viewBottom()`, and the `scroll-margin-top` of the In progress heading. Its
     assertions on the phone's default tab, on the PR column below at 960px and on no `order:` stay (Q21);
   - `test_the_graph_draws_one_head_per_cr_and_the_lit_arrows_on_top` stays true.
4. `test_board_pan_web.py`: its `VIEWS` list (Timeline, Gantt, Kanban) drives both
   `test_each_wide_view_binds_the_pan_and_marks_its_box`, which the Graph view must now pass, and
   `test_each_view_draws_the_thin_bar_and_the_sheet_sizes_it`, which it must not, since it has no thin bar (Q21).
   So the Graph view joins the first test only. `test_the_drag_may_move_a_row_box_and_a_column_box_together` goes
   with the two-box mode; its checks on both axes and on the touch exception are kept.
5. The Graph tab does not take `fill` on a narrow page or a narrow touch screen, and does on a wide one.
6. Both languages hold every new key, and no longer hold `batch.graph_hover`. The design tests
   (`test_board_design.py`) pass with no new colour.
7. A check that `batch.js` and `batches.js` both use the one view.

**In a real browser**, by the Verifier at the pushed head, on the demo with two projects and on one project:

1. Both pages open with the middle of In progress at the middle of what is visible (or at the end of the scroll
   when the content stops it), also when the band is empty.
2. The tops of each band are at the same height in all columns (measured, within 1px), before and after a CR
   changes state.
3. A CR that changes state while the view follows re-centres it. After a vertical wheel and after a vertical
   drag it does not, and one "Recentre" shows. After a sideways drag it still follows. "Recentre" works.
4. A drag from the background moves the view both ways. A press on a card, a link or a button does not.
5. Each shadow shows and hides as the scroll reaches an end.
6. `−`, `+`, Ctrl + wheel and "Narrow columns" at every step: no card cut, arrows on their cards, the column in
   place. With one project, each press changes the width, `+` is grey once the column fills its box, and `‹ ›` do
   not show. The width is the same after a reload.
7. Hover and focus: linked cards and the hovered CR's own arrows stand out, the others are dimmed, in that column
   only, with no "before" or "after" word.
8. The Graph tab at 375px, on a touch screen, and in a desktop window whose page is 960px or less: the page
   scrolls, the PR list is below the graph, with no folded panel, no thin bar and no full-screen frame. It opens
   on In progress. After the user scrolls to the PR list, a CR that changes state does not move the page.
9. The Batches page at 375px: one column per screen, with the snap, and no width button.
10. A closed batch's Graph tab: the Finished band only, at its top, dashed arrows, the note on missing
    dependencies on an older batch, and nothing opens on a click.
11. A refused or loading column says so in its In progress band. A batch with no CR shows three empty bands on the
    Batches page and today's sentence on the Batch page.
12. The Gantt's drag, badges, arrows and hover are as before.
13. `scripts/web_narrow_audit.py` on both pages at 375, 600, 760, 900 and 1100px: the page itself never scrolls
    sideways.

**Screenshots** in the PR, before and after, by `.agents/guidelines/screenshots.guidelines.md`: the Graph tab and
the Batches page, desktop and phone, and a closed batch's Graph tab, plus the narrow columns (after only), on the
demo. No image shows a username or a home folder.

**Gates**: the PR's `check` jobs and `just scenario (ubuntu-latest)` green at its head. The change is in the CLI's
package, so the local Windows run, `chantier gate <cr> scenario`, is owed too. The batch is a stack: only the CR on
top of the stack, or of its part when a release cuts the stack, owes that run. This CR owes it only in that place.

## Questions for the Chief of Staff

None. Q19 to Q28 answered them all.
