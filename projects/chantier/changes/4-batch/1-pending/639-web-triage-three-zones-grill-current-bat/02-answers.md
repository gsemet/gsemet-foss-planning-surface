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

## Q7. Answers to the spec-writer's five open questions (2026-12-15)

1. "Waiting for you" (pause banner and fourth counter): only CRs with an open answer or approval
   wait. A blocked CR with no such wait is not named in the banner (it stays in the "blocked" counter).
2. The banner drops "No CR is ready" when a CR is ready to merge or pending, or when every CR has
   ended; it then says only "batch-N is paused" (plus the CRs waiting for the user).
3. OVERRIDES the part of Q4 that kept today's server rule: the server's refusal "the grill is not
   finished: finish it, then drop it here again" (`board/write_api.py`, `running_batch.grilled`) is
   LIFTED. A CR may be marked "→ batch-N" whatever its grill state, even answered but with no
   specification started. This is IN THIS CR: it extends to the server and to the CLI's marking
   (`running_batch`); the spec's scope changes accordingly, and its tests with it. The Chief of
   Staff runs `order add` only once the specification is final.
4. The grill dot: "automatable" is violet (blue already means working); the dot comes after the
   priority chip (DESIGN.md keeps the chip first); the legend and the column counts use the same dot.
5. A card marked for the batch loses "waiting for its spec…" and "spec written: joins soon"; it
   shows the "→ batch-N" chip and the grill dot only.
