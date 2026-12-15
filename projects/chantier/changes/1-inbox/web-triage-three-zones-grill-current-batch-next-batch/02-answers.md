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
