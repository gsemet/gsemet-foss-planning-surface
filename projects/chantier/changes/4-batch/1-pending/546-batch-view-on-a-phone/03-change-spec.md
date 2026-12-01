# The batch view on a phone: less vertical space, one vertical graph

## Goal

On a phone the web board's Batch page wastes its first screen (the title row, four figure tiles in
a 2x2 grid and the PR column all come before any CR shows), and its graph cannot be used: its
levels run left to right, so a phone shows one level and a slice of the next, scrolled sideways.
The owner's words are in `intake/request.md` (« vue batch: pareil, on perd visuellement aussi plein
de place verticalement [...] La vue graphe n'est pas efficace. Je pense qu'il faut la mettre
verticalement et centrer sur les CR en cours de dev, qui normalement sont au centre. En haut les
CR finis, en bas les CR qui arriveront après. »).

After this CR:

- the Batch graph is **vertical, one column of CRs, in three bands by state**: Finished on top, In
  progress in the middle, Coming below; the page opens on the In progress band; it draws an arrow
  only for a wait that is still open; and it is the same graph at every width, desktop included;
- on a phone, the Batch page shows its four figures in **one row of small tiles**, the open tab
  right below them, and the PR column **below** the tab; a CR's card in the graph is lighter; the
  **Graph is the tab the page opens on**;
- on desktop, only the graph changes (the four tiles, the PR column on the right, the full card and
  Kanban as the default tab stay as today).

Phone width is the board's own breakpoint, 760px or less (`@media (max-width: 760px)`), tried at
375 x 812 (the size of `scripts/docs_screenshots.py`'s `phone`).

Out of scope: the viewport jump's root (the page going back to the top-left after a refresh) and
every other page: they are the sibling CR `the-web-board-is-hard-to-use-on-a-phone-` (CR-545,
`4-batch/1-pending/545-the-web-board-is-hard-to-use-on-a-phone`), which fixes the jump once, in
`js/core/paint.js`. This CR adds no scroll-restoring code of its own.

## Decisions of `02-answers.md`

Each one is in force; the section named after it says where it lands.

- **Q1 (the owner, 2026-12-01).** On a phone the four figures stay as tiles, made smaller, in one
  row of four; the central view (the open tab, the graph) comes right below them. Not one compact
  line, not today's order with tighter margins only. → "The page on a phone", 1.
- **Q2.** On a phone the PR column stays on the Batch page, **below** the central view, never
  between the figures and the central view as today. Not a tab of its own, not removed. → 2.
- **Q3.** Three bands by state, top to bottom: **Finished** (merged, cancelled, abandoned), **In
  progress** (in development, in review, blocked), **Coming** (queued, not started). Within a band
  the CRs follow the dependency order and the arrows go downward. This holds in every batch mode
  (stack, series, parallel). Not today's dependency levels turned vertical, not a plain list
  without arrows. → "The graph", 1 and 2.
- **Q4.** The Finished band is drawn unfolded. On opening, the page scrolls by itself, once, to the
  In progress band; it never scrolls by itself again (no scroll on a live update, a resize or a
  fold), so it adds no viewport jump. Not the Finished band folded to one line, not Finished and
  Coming both folded. → "The graph", 4.
- **Q5.** On a phone a CR's card is today's card, lightened: the folder chip (`1-pending`,
  `2-actives`, `3-done`, which the band already says) and the footer (rounds, PR, cost) are
  removed; the rest stays (number, state badge, title, step line), about three lines. A tap opens
  the CR as today. Not the two-line compact card, not today's card unchanged. → "The page on a
  phone", 3.
- **Q6.** On a phone only the open waits are drawn, between CRs that are not finished (In progress
  and Coming bands); no arrow leaves a finished CR. A tap on a CR still lights all its waits, the
  met ones included. Not every arrow turned downward, not no arrow at all. Q9 makes this hold on
  desktop too. → "The graph", 3.
- **Q7.** On a phone the Graph is the default tab; the last tab chosen on the device is still kept
  as today, and the other tabs (Kanban, Gantt, Time cards) stay. → "The page on a phone", 4.
- **Q8.** The vertical graph in state bands replaces the horizontal graph by dependency levels on
  desktop too: one graph at every width. Not a phone-only change. → "The graph".
- **Q9.** The graph is the same at every width: the state bands (Q3), the one scroll to the In
  progress band on opening (Q4) and the open waits only as arrows (Q6) hold on desktop too. The
  page layout stays phone-only: on desktop the four tiles, the PR column on the right, the full
  card (folder chip, footer with rounds, PR and cost) and Kanban as the default tab stay as
  today. Not everything everywhere, not the bands alone with every arrow and no scroll.
- **Q10 to Q18 (cautious defaults, taken for the owner by the Chief of Staff, 2026-12-01, after
  "Stop les questions").** Q10: the one column is centred at a reading width, about 720px at most,
  never full width nor left-aligned; on a phone it fills the width. Q11: a phone tile keeps its
  label and value only; its sub-line and meter are hidden on a phone, shown as today on desktop.
  Q12: on a phone only the folder chip and the footer (rounds, wait count, PR mark, cost) go; the
  "next" tag, the burst, and a merged CR's "merged N ago" and gate stay. Q13: an arrow between CRs
  that are not neighbours runs in a lane beside the column; `DESIGN.md`'s line "no routing around
  cards" is rewritten, no other line of it. Q14: the one scroll happens once per page load, the
  first time the Graph is shown, never on a tab re-entry, and not at all when no CR is in progress.
  Q15: In progress is any open state except queued, Coming is queued, an empty band is not drawn.
  Q16: the open waits are the `after` dependencies of CRs that are not finished; an upward wait is
  drawn as is, no reordering. Q17: the Chief of Staff declares this CR `after CR-545` (same
  `DESIGN.md` and `batch.css`); no `depends.json`. Q18: the band words are English, as the rest of
  the board: Finished, In progress, Coming. → each in the section it names.
- **Close of the grill.** The "N merged" fold chip goes. `DESIGN.md` is kept true: its graph's
  layout and arrows sections.

## What changes

All paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/` (the web client).
`DESIGN.md` is read first and kept true in the same PR. Every colour, size and spacing is a token
of `css/tokens.css`; a value with no token is added there, with its row in `DESIGN.md`'s token
table (`tests/test_board_design.py` fails when they disagree). A component is styled in its own
sheet only; a page's sheet only lays components out.

### The graph (every width: Q3, Q4, Q6, Q8, Q9)

Today `js/views/batch-graph.js`'s `graphBlock` cuts the CRs into dependency levels
(`model/semantics.js`'s `levels`, then `orderLevels`), draws each level as a `.lvl` column left to
right (`css/views/batch-graph.css`: `.graph` a flex row, `.lvl` 180-300px, 250px fixed on a phone,
`.gscroll` scrolling sideways), folds the ended CRs behind the `.gbar` chip on a live batch, and
draws an arrow for every reduced dependency, from a card's right edge to the next card's left edge.

1. **One column, three bands.** `graphBlock` draws one column of CRs, top to bottom, in up to three
   bands, each with a short heading: **Finished** (a CR whose state is merged, cancelled or
   abandoned: `!isOpen(c)`), **In progress** (an open CR that is not queued: working, handed back,
   blocked), **Coming** (a queued CR: `c.state === 'queued'`, held by dependencies or not: Q15). A
   band with no CR is not drawn. The three headings are i18n keys in `js/i18n/en.js` and `fr.js`,
   replacing `batch.no_dep` and `batch.level`; the English words are Finished, In progress and
   Coming (Q18), and `fr.js` carries the board's French for them ("Terminés", "En cours", "À venir"). Within a band the CRs follow the dependency order: a CR comes after the CRs it
   waits for (`levels()` computed over all the batch's rows, then each band sorted by that level,
   ties in the record's order). The barycentre pass `orderLevels` has no use left, and goes with
   its export. The same markup draws a closed batch's record (`recordedNode`, `recordRows`): its
   CRs are all in Finished, and the graph, the bands and the card lightening below apply to it too.
   The mode (stack, series, parallel) changes nothing in the bands.
2. **The Finished band is always drawn unfolded.** The `.gbar` chip, `toggleFold`, the `unfolded`
   flag, the `data-fold` handler in `js/views/batch.js` (`graphTab.mount`) and the keys
   `batch.fold_merged`, `batch.fold_cancelled`, `batch.fold_show`, `batch.fold_hide` go, in both
   languages. `batch.fold_abandoned` stays: `batch.js`'s `droppedSub` uses it.
3. **Arrows: the open waits only.** The open waits are the `after` dependencies of CRs that are not
   finished (Q16), not the typed waits of `open_waits`, which have no CR at their other end.
   `drawEdges` draws only the reduced waits (`reducedEdges`) among the CRs that are not finished, so
   no arrow leaves a finished CR. An arrow runs from a card to the card that waits for it and ends
   with its head on the waiting card; it normally goes downward, and a wait that points upward (a
   CR in a higher band waiting for one in a lower band) is drawn upward as is, with no reordering
   and no special case. An arrow between two cards that are not neighbours in the column runs in a
   lane beside the column, so it never crosses the cards between (Q13); one head per waiting CR (`path.head[data-to]`), unlit arrows behind
   the cards, lit arrows drawn again above them in `svg.edges.top`, as today. A tap, hover or
   focus on a CR still lights every wait of it, the met ones included: `related()` is unchanged, so
   a finished CR it waited for is lit as a card, with no arrow. The Gantt keeps every declared
   wait and its own markers, and still uses `bindLight` and `badge` from this module.
4. **One scroll, on opening.** The first time the Graph tab is shown in a page load (Q14), the page
   scrolls by itself once so that the In progress band is in view; after that it never scrolls by
   itself again: no scroll on a live update, a repaint, a resize, a fold, a tab re-entry, a change
   of batch or of project. With no CR in progress it does not scroll and keeps its place. The code runs once from the graph's `after` hook, keeps its
   "done" mark, and does nothing else to the scroll. It uses no scroll-restoring logic of
   `js/core/paint.js` (CR-545's).
5. **Layout.** `.gscroll` no longer scrolls sideways. The graph is one column centred at a reading
   width, about 720px at most, on desktop (a token, added to `css/tokens.css` and `DESIGN.md`'s
   table if none fits: Q10); on a phone it fills the width, with the lane of arrows (item 3) beside
   it. The levels' sheet rules (`.lvl`, `.lvlh`, the `graph-level` container in
   `css/components/chip.css` that shortens the state badge on a narrow level) are replaced by the
   bands' own, and the state badge shows its word whenever the column is wide enough for it. The
   canvas stays measured from zero at each draw (`drawEdges`).

`DESIGN.md`'s "The Batch graph's arrows" and "The Batch graph's layout" sections are rewritten for
this: arrows go from a CR to the CR that waits for it, in a lane beside the column when the two are
not neighbours; only open waits are drawn; the light still shows all of them; one column in three
bands, centred at about 720px on desktop, the Finished band unfolded; no fold chip; no levels; the
one scroll on opening. The line "No routing around cards" (Q13) and the line "An arrow goes from
the right edge of a CR ... and arrives level" no longer hold as written, and are what those two
sections rewrite for arrows; no other line of `DESIGN.md` changes but the layout lines the bands
replace.

### The page on a phone (760px or less: Q1, Q2, Q5, Q7)

1. **The figures: one row of four small tiles** (Q1). `css/views/batch.css`'s `@media (max-width:
   760px)` turns `.batch .bhead` into four columns (today `1fr 1fr`) and makes the tiles smaller
   (`.kpi`'s padding, label and value scale in `css/components.css`, scoped to `.batch .bhead` so
   Home, Costs and History keep theirs). A small tile keeps its label and its value only: its
   sub-line (`.kpi .sub`) and the Spent tile's meter are hidden on a phone and shown as today on
   desktop (Q11). The same row holds `figures` (a live
   batch), `recordFigures` (a closed record) and the figures of a batch with no CR yet; the
   markup of `js/views/batch.js` does not change.
2. **The PR column below the tab** (Q2). `.batch .gcol { order: 1 }` at 760px or less is what puts
   the PR column first today; the column follows the central view instead, and the title row, the
   figures, the tab bar and the open tab come before it. Desktop keeps its right-hand column (380px).
3. **A lighter card in the graph** (Q5). On a phone the node of the graph drops its folder chip
   (the `priority: c.stage` chip) and its footer (`meta` and `end`: rounds, wait count, PR mark,
   cost); nothing else goes (Q12). It keeps the number, the "next" tag, the folder label, the burst,
   the state badge, the title and the step line (`.np`), and a merged CR's "merged N ago" and gate
   (`foot`, `mergedBand`), and a tap opens the CR as today (`opener`). Done in CSS at the
   phone breakpoint, in the sheet that owns the card (`css/components/card.css`'s compact variant)
   or the way `test_board_design.py`'s rules allow, so that rotating a phone or resizing needs no
   new markup; the desktop card is untouched.
4. **Graph as the default tab** (Q7). `js/core/router.js` takes its "default tab" from the width:
   Graph on a phone, Kanban otherwise; `TABS`' first entry stays Kanban (the tab order on screen
   does not change). The rule of an address stays: a `t=` in it wins, else the tab kept on this
   device (the `batchTab` preference), else the width's default. Every use of `TABS[0]` as "the
   default tab" in `js/core/router.js` (`keptTab`, `resolve`, `keep`, `apply`, `tabOf`) and the
   store's initial `batchTab` in `js/core/store.js` read that one rule, and the comment saying the
   first tab is the default is corrected. The other tabs and `arrows()`' keyboard move in
   `js/views/batch.js` are unchanged.

### Words, tests, documentation

- Every new word is an i18n key in `js/i18n/en.js` and `fr.js` (the three bands' headings, and any
  tooltip or `aria-label` the bands need).
- Tests are the existing files', parametrized and few. `tests/test_board_graph_arrows.py`'s
  `test_the_graph_draws_the_reduction_folds_the_done_and_fits_the_column` guards `orderLevels`, the
  fold chip, the `.lvl` sheet and the fold keys: it is rewritten to guard what ships (the bands,
  `reducedEdges` over open CRs only, no fold, no `.lvl`). `tests/test_board_design.py` keeps
  passing (tokens, no side border, no raw length, the batch view's folder chip).
  `test_a_batch_view_draws_the_batch_folder_chip_not_a_priority` still reads `priority: c.stage` in
  `js/views/batch-graph.js`: the chip is kept in the markup and hidden on a phone, or the test is
  changed with the choice made in the PR, and the PR says which.
- `DESIGN.md`: the two graph sections above, plus the page's phone rules (one tile row, the PR
  column below, the lighter card, the default tab) in the Batch page's own section.

## Out of scope

- The viewport's jump to the top-left, its root in `js/core/paint.js`, and every other page
  (Triage, Home, History, Costs, PRs, the file panel): CR-545.
- The Batch page's title row (the mode and legend pills, the mode switch) and the Gantt, the time
  cards, the Kanban and the PR cards: unchanged.
- The Gantt's arrows and `drawEdges` as the Gantt uses it.
- The server, the CLI, the record's fields and the cards of the roles: nothing changes there.
- The documentation's screenshots under `docs/` (`board-mod-batch*.png`): retaken by hand before a
  release, not by this CR.

## Evidence that proves it

- `just check` passes (the web client's Biome, `tests/test_board_design.py`,
  `tests/test_board_graph_arrows.py` and the rest) at the rebased head, and, the web client being
  under the CLI's `src/` (`skills/chantier/scripts/cli/src/`), `just eval-dry-run` too, before the
  first push (AGENTS.md); the long gate `scenario` is green at the PR's head as for any change to
  the CLI, and, before the PR is called ready to merge, it also passes locally
  (`chantier gate <cr> scenario`) where AGENTS.md's Windows rule owes it.
- The structure tests above read the shipped files at the head under test: the bands in
  `js/views/batch-graph.js`, the absence of `orderLevels`/`.gbar`/`.lvl`/the fold keys, both
  languages' band headings, the phone rules in `css/views/batch.css`, the one default-tab rule in
  `js/core/router.js`.
- A run of the board at the PR's head in a browser at 375 x 812 and at a desktop width, with a
  batch that has at least two finished CRs, two in progress (one blocked) and two coming, one
  waiting for another, shows, with screenshots in the PR's Deliverables (they hide the user name,
  the home folder, the network address and any key, floor 8): on the phone, the figures in one row
  of four, the Graph tab open, the page opened on the In progress band, the PR column below the
  graph, the card without folder chip or footer; at both widths, the bands in order with the
  Finished band unfolded, arrows only between unfinished CRs, a tap lighting a CR's waits and the
  finished CR it waited for; on desktop, the column centred at about 720px; an arrow between two CRs that are not neighbours in
  the lane beside the column, crossing no card; the phone's tiles with no sub-line or meter, and
  the card still showing its "next" tag, folder label and burst; and that a refresh of the board's data (a CR changing state), a resize
  and a rotation do not scroll the page by themselves.
- The Gantt tab and the closed batch's record still draw, with the graph's markup changes.

## Questions for the Chief of Staff

None open: Q10 to Q18 of `02-answers.md` answer each point the first draft raised, as cautious
defaults taken by the Chief of Staff for the owner (2026-12-01). One residue: Q18 names the English
band words only; the French ones ("Terminés", "En cours", "À venir") are the writer's wording, and
the Chief of Staff may change them.
