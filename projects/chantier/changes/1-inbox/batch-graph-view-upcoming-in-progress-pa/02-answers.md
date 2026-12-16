# Answers

Grilled with the user in French, 2026-12-16. Answers recorded in English.

Prototypes first (the owner's request): three standalone mocks in `work/prototypes/`, light theme, tokens
copied from `css/tokens.css`, invented batch data (5 finished, 3 in progress, 4 coming): A, vertical with
full-width background bands; B, vertical with In progress as a raised "stage"; C, horizontal, three columns.

## Q1. Which prototype

- Prototype **A**: vertical, Coming on top, In progress in the middle, Finished at the bottom, each zone a
  full-width background band (the dotted grid for Coming, the teal tint for In progress, flat grey for
  Finished), with its heading (word, count, short sub-line) at the top of the band.
- The mock is `work/prototypes/A-vertical-bands.html`; it is the reference picture for the spec.

## Q2. Centring on In progress on the Batch page's Graph tab

- **Once, at opening**: the Graph is centred on the middle of the In progress zone when the tab is
  opened, then it is free for good. No following of live changes, no "Recentre" button, no suspension
  state on this page.
- It keeps today's rule that the Graph never scrolls by itself again after that (no scroll on a live
  update, a resize, a tab re-entry or another batch). What changes is the target: the middle of the
  In progress zone, instead of its heading at the top.
- This differs on purpose from CR-644's Batches page, whose columns follow the CRs in progress until the
  user pans (the owner chose "once at opening" for the Batch page when offered both).

## Q3. The overlap with CR-644 (the Batches page)

- The Batches page's columns take the **same order** as the Batch page: Coming, In progress, Finished.
  One graph, one order, bands included (the graph is one shared component).
- CR-644 keeps its own centring (follow until the user pans, "Recentre" per column). Its "nothing in
  progress" table (the Finished/Coming boundary, else the last finished CR's bottom, else the first
  queued CR's top) is read in the new order: the table's targets stay the same facts, only their place
  (top or bottom) swaps. CR-644's spec is the Chief of Staff's to amend or to sequence around; this
  CR does not edit it.

## Assumed from prototype A, to confirm in the restatement

- Within a zone the order is reversed too, so that the whole column reads in one direction: a CR that
  waits for others sits above them (today it sits below them), and its arrows run upward. Ties stay in
  the record's order.

## Q4. Dependency on CR-644

- The user: "so this CR will depend on 644". It waits for CR-644 (`multi-project-batch-view-one-graph-per-b`,
  the Batches page): `depends.json` says so. It lands after CR-644, changes the shared graph's order for
  both pages, and reads CR-644's centring in the new order.
- Status of "grilled enough?": the user said "not yet" and that something is missing (not named yet);
  they also asked for a full-page mock of the multi-project view (see Q5).

## Q5. A full-page mock of the multi-project view

- The user asked for a full-page mock of the multi-project view (CR-644's Batches page) with the new
  order: `work/prototypes/D-multi-project-page.html` (sidebar of "All projects" with Batches under
  Notifications, four columns: three running, one paused; each column with its head, its graph in
  prototype A's bands, its own vertical scroll; the row scrolls sideways).
- It shows the three centring cases in one page: columns following In progress, one column panned away
  (its "Recentre" button showing), and the paused batch with nothing in progress, centred on the seam
  between Coming and Finished.
- Waiting for the user's reaction to this mock.

## Q6. Change asked on the multi-project mock (D): aligned bands

- The user: "the In progress band must be aligned, so enlarge it where there are not enough CRs;
  start again". In the Batches page the three bands are aligned across the columns: Coming, In progress and
  Finished each start at the same height in every column, a band being as tall as the tallest one of its
  kind among the columns; a column with fewer CRs in a band gets blank space in it.
- Consequence shown in `work/prototypes/D-multi-project-page.html` (rebuilt): the In progress band is
  drawn in every column, empty or not (a paused batch shows an empty band, "Nothing in progress"), so the
  centring target is always the middle of that band and CR-644's "nothing in progress" table of boundary
  cases is no longer needed on that page. To confirm with the user.
- Placement inside an enlarged band, as in the mock: Coming's CRs sit against the seam to In progress
  (bottom of their band), In progress's and Finished's CRs sit at the top of their bands.
- Applies to the Batches page (several columns). The single Batch page has one graph: nothing to align
  with, an empty band stays undrawn there. To confirm with the user.

## Q6b. Still not aligned: the panned column

- The user looked at the rebuilt mock: "the horizontal In progress zone is still not aligned across the
  3 columns". Cause: the mock showed one column panned away on purpose (to show "Recentre"), so its band
  sat at another height. Rebuilt with every column centred: the three bands now sit at the same height
  in all columns.
- Open: a column the user pans leaves the others, so the bands stop lining up. To ask the user whether the
  columns scroll together (one vertical scroll for the whole row) or each alone.

## Q7. Edge shadows on a scrolling column

- The user, on the aligned mock: "very good, you can add a shadow zone at the top and at the bottom to
  show that the zone goes on beneath the rest of the interface and that one must scroll."
- Each column's scroll box shows a soft shadow along its top edge when there is more content above it,
  and along its bottom edge when there is more below; each shadow fades away when the box is scrolled to
  that end. The shadow takes no pointer events. Done in `work/prototypes/D-multi-project-page.html`
  (shadow in `--shadow`-like ink, `rgb(16 24 40)` at 18 %: no new colour to add, to be checked against the
  tokens).
- Not asked for the Batch page's single graph, which scrolls with the page itself. To confirm.
- The question "do the columns scroll together or each alone" got no direct answer ("very good" on the
  aligned mock): still open, asked again.

## Q8. Correction of the order: Finished on top, Coming at the bottom (supersedes Q1's order, Q3's "new order" and the "Assumed from prototype A" bullet)

- The user, on the mock with Coming on top: "why is Finished at the bottom? take my requests again: I asked
  for the view to be reversed with the finished ones on top and the to-do ones at the bottom, centred at
  load on the In progress zone."
- The order is therefore **Finished on top, In progress in the middle, Coming at the bottom**: the order
  the Graph has today. It contradicts the intake `request.md` ("Coming first, then in progress, then
  past"), which the Chief of Staff wrote from the owner's words: the user's own latest words rule, and
  the intake text is to be corrected.
- Nothing is reversed any more, so: the order of the CRs inside a zone stays today's (a CR below the CRs
  it waits for, arrows downward, ties in the record's order), and CR-644's "nothing in progress" table
  keeps its direction as written. Prototype A is kept with Finished on top (`flip` default).
- What this CR changes, from the user's requests so far: (a) the view is centred at load on the middle of
  the In progress zone (today its heading is brought to the top); (b) the three zones are set apart by
  full-width background bands (prototype A); (c) on the Batches page, the bands are aligned across
  the columns and each column's scroll box has edge shadows (Q6, Q7).
- The user's "whether the columns scroll together or each alone" question is still open.

## Q9. The columns scroll together (closes the open point of Q6b, Q7 and Q8)

- Asked whether the Batches page's columns scroll together or each alone, the user chose **together**:
  one vertical scroll for the whole row, so the bands stay lined up at all times, and a single
  "Recentre" button for the page. The edge shadows (Q7) are the row's, not each column's.
- This contradicts CR-644 as specified (a scroll box, a suspension and a "Recentre" per column), which is
  being coded in batch-36 at this date. This CR comes after it (Q4) and changes it.

## Q10. Dragging the background moves the row sideways

- The user: "and I must be able to scroll horizontally by grabbing the background, as in the other zones
  like the Gantt". A mouse drag that starts on the background moves the row sideways (and vertically, in
  the same gesture), with the rules of the board's other dragged zones: never from a card, a link or a button.

## Q11. One view to maintain, for one project or several

- The user: "refactor the code well so that only one view like this is maintained, be it single or multi
  project". The Batch page's Graph tab and the Batches page are one and the same view: the first shows one
  column, the second several. No second implementation is kept beside it.
- Open: this view has one centring behaviour, while Q2 (once at opening, no "Recentre") and Q9 (follow,
  with "Recentre") differ. To ask.

## Q12. A button for very narrow columns, and a mock to try

- The user: "and put a button to reduce the width drastically, to show many columns. Make me a dynamic HTML
  mock that I can test". A button switches the columns between the reading width and a very narrow one.
- The mock to try is `work/prototypes/D-multi-project-page.html`. What a narrow card keeps (number, state
  icon, title) is the mock's proposal, to confirm.

## Q13. The arrows' direction is not clear

- The user, on the mock: "I no longer understand the direction of the arrows". Their meaning stays today's:
  from the CR that must finish first to the CR that waits for it; only dependencies between CRs not yet
  finished are drawn.
- Proposed in the mock, to confirm: a ring where an arrow starts, a legend "first o-> then" in the page's
  head, and on hover the words "before" and "after" on the linked cards.
- The user then: "aren't these the dependencies? we can put a legend somewhere, at the bottom for example".
  So: **a legend at the bottom of the view** (it replaces the one in the page's head): the arrow, worded as a
  dependency ("B depends on A, A finishes first"). The mock also lists the state icons there, since narrow
  cards lose the state's word: proposed, to confirm.
