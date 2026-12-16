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
