# Answers

Destination: the running batch (batch-36, factory mode), the user's word via the Chief of Staff.

## Q1. Where does a CR marked for the running batch but still in grill appear?

First answer (a Grill zone with a badge) was overturned by the user at Q2, see below.

## Q2. What does a "Grill zone" hold?

The user changed the idea: "in grill" is not a place. Every CR in grill, wherever it is (inbox,
backlog, ...), is not shown in a separate zone; it only carries a coloured mark (icon or badge)
for its grill state. A card is shown only according to its folder. So the right column's "Current
batch" holds only CRs of `4-batch/`, "Next batch" holds `3-ready`. The user asked for an HTML
prototype with several options, close to the current UI:
`work/prototype-triage.html` (grill mark in 3 options, the right column in 2, the paused-batch text
in 3). Awaiting the user's pick.

## Q3. Picks from the prototype

- Grill mark: 1a, a coloured round dot in the card's top row (label in the tooltip and grey line).
- Right column: 2a, two renamed zones. "Current batch" holds only the CRs of `4-batch/`; "Next batch"
  holds `3-ready`. A CR marked for the running batch but not yet ordered stays in its own column
  (e.g. Inbox) with a destination chip "→ batch-N".
- Paused batch, Batch view: 3b, a banner "batch-N is paused", saying that no CR is ready, and, when
  CRs wait on the user, naming them and why (approval, answer...); with none waiting it says only
  that no CR is ready.

## Q4. Drag onto "Current batch"

Mark only, as today: the drop sets the destination "→ batch-N" and the card stays in its own
column; the Chief of Staff runs `order add` (the board never edits a batch; the `board@1` journal
line, action `running-batch`, already carries it). A CR still in grill may be marked, as today.
(The user first asked whether the card could be moved into the batch's `1-pending`: that is
`order add`, so declined by choice of the mark-only option.)

## Q5. What "Current batch" shows

Option 4c: only the `1-pending` CRs of the open batch (cards), grey sub-line saying how many are
marked and waiting for order. Below the cards, in very small type, batch statistics: the number of
CRs in development, finished, etc. (exact counts: see next answer).

## Q6. The small stats under Current batch

Four counters, in very small type: in development (`2-actives`), finished (`3-done` and merged),
blocked, waiting for the user.

## Defaults recorded without a question (said in the restatement)

- No open batch: the lanes stay greyed as today ("no running batch").
- The Batch view's paused banner shows only while the batch is paused; running or closed: none.
- Every new string goes through the i18n keys in every language file; `DESIGN.md` is updated.
- Overlap to name: `js/triage/columns.js`, `js/model/triage.js`, `js/i18n/*`, `DESIGN.md` with the
  other web CRs (sidebar, to-close stamp, kanban PR panel, old-batches timeline, CR-634).
Destination: running batch (batch-36), confirmed at "grilled enough" 2026-12-15.
