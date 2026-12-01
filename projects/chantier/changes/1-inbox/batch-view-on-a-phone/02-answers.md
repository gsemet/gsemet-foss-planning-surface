Short name: `batch-phone`

# Context (the Griller, 2026-12-01)

The owner's words are verbatim in `intake/request.md`. Read before the grill: the web client's
`DESIGN.md` (the Batch page's title row, the graph's arrows and layout) and `js/views/batch.js`,
`js/views/batch-graph.js`. Today the Batch page shows, in order: the title row (batch name, mode
pill, legend pill), four figure tiles (Slots, Working, Handed ready, Spent) in a 2×2 grid on a
phone, then the central view with four tabs (Kanban, Graph, Gantt, Time cards) and the PR column.
The graph's levels run left to right (each level a column of cards, 180 to 300 px wide), the ended
CRs folded behind an "N merged" chip; on a phone the box scrolls sideways.

# batch-phone-Q1: what the Batch page shows first on a phone (the owner, 2026-12-01)

Answer B: the four figures stay as tiles, made smaller, in one row of four, and the central view
(the open tab, the graph) comes right below them. Not the single compact line (A), not today's
order with tighter margins only (C).

# batch-phone-Q2: where the PR column goes on a phone (the owner, 2026-12-01)

Answer B: on a phone the PR column stays on the Batch page, below the central view (the graph or
the open tab), never between the figures and the central view as today. Not a tab of its own (A),
not removed (C).

# batch-phone-Q3: how the vertical graph orders the CRs (the owner, 2026-12-01)

Answer A: three bands by state, top to bottom: Finished (merged, cancelled, abandoned), In progress
(in development, in review, blocked), Coming (queued, not started). Within a band the CRs follow the
dependency order and the arrows go downward. This holds in every batch mode (stack, series,
parallel). Not today's dependency levels turned vertical (B), not a plain list without arrows (C).

# batch-phone-Q4: how the vertical graph opens on the CRs in progress (the owner, 2026-12-01)

Answer B: the Finished band is drawn unfolded, and on opening the page scrolls by itself, once, to
the In progress band; it never scrolls by itself again (no scroll on a live update, a resize or a
fold), so it adds no viewport jump (the sibling CR `the-web-board-is-hard-to-use-on-a-phone-` fixes
the jumps' root). Not the Finished band folded to one line (A), not Finished and Coming both folded
(C).

# batch-phone-Q5: how a CR reads in the vertical graph on a phone (the owner, 2026-12-01)

Answer B: today's card, lightened: the folder chip (`1-pending`, `2-actives`, `3-done`, which the
band already says) and the footer (rounds, PR, cost) are removed on a phone; the rest stays (number,
state badge, title, step line), about three lines. A tap opens the CR as today. Not the two-line
compact card (A), not today's card unchanged (C).

# batch-phone-Q6: which arrows the vertical graph draws on a phone (the owner, 2026-12-01)

Answer A: only the open waits are drawn, between CRs that are not finished (In progress and Coming
bands); no arrow leaves a finished CR. A tap on a CR still lights all its waits, the met ones
included. Not every arrow turned downward (B), not no arrow at all (C).

# batch-phone-Q7: the Batch page's default tab on a phone (the owner, 2026-12-01)

Answer A: on a phone the Graph is the default tab; the last tab chosen on the device is still kept
as today, and the other tabs (Kanban, Gantt, Time cards) stay. Not Kanban unchanged (B).

# batch-phone-Q8: what changes on desktop (the owner, 2026-12-01)

Answer B: the vertical graph in state bands replaces the horizontal graph by dependency levels on
desktop too: one graph at every width. Not a phone-only change (A). What else of the phone answers
holds on desktop: batch-phone-Q9.

# batch-phone-Q9: which phone answers hold on desktop too (the owner, 2026-12-01)

Answer A: the graph is the same at every width: the state bands (Q3), the one scroll to the In
progress band on opening (Q4) and the open waits only as arrows (Q6) hold on desktop too. The page
layout stays phone-only: on desktop the four tiles, the PR column on the right, the full card
(folder chip, footer with rounds, PR and cost) and Kanban as the default tab stay as today. Not
everything everywhere (B), not the bands alone with every arrow and no scroll (C).

# Restatement and close (the owner, 2026-12-01)

The full restatement was given to the owner: one vertical graph at every width, in three state
bands (Finished unfolded, In progress, Coming; dependency order within a band; the "N merged" fold
chip goes), one scroll to the In progress band on opening and none after, arrows for open waits only
with a tap lighting every wait; on a phone only: one row of small tiles, the open tab right below,
the PR column below the tab, the card without folder chip or footer, Graph as the default tab; on
desktop: only the graph changes. `DESIGN.md` is kept true (the graph's layout and arrows sections).
Out of scope: the viewport jumps' root and the other pages (sibling CR
`the-web-board-is-hard-to-use-on-a-phone-`).

Grilled enough: yes.

Destination: running batch (batch-33).

# Spec-writer's open questions (the owner said "Stop les questions": cautious defaults, taken for the owner by the Chief of Staff, 2026-12-01)

- batch-phone-Q10 (desktop width): the one column is centred at a reading width (about 720 px maximum), never full width or left-aligned; on a phone it fills the width.
- batch-phone-Q11 (phone tiles): "smaller" keeps the label and the value only; the sub-line and the meter are hidden on a phone, shown as today on desktop.
- batch-phone-Q12 (phone card): the strict reading of "the rest stays": only the folder chip and the footer (rounds, wait count, PR mark, cost) go; the "next" tag, the burst, and a merged CR's "merged N ago" and gate stay.
- batch-phone-Q13 (arrows between CRs that are not neighbours): drawn in a lane beside the column; the DESIGN.md line "no routing around cards" is rewritten, no other line of it.
- batch-phone-Q14 (the one scroll): once per page load, the first time the Graph is shown, never on a tab re-entry; with no CR in progress it does not scroll.
- batch-phone-Q15 (band membership): the writer's reading: In progress is any open state except queued, Coming is queued; an empty band is not drawn.
- batch-phone-Q16 (open waits): the `after` dependencies of CRs that are not finished; an upward wait is drawn as is, no reordering.
- batch-phone-Q17 (order with CR-545): the Chief of Staff declares `after CR-545` (same DESIGN.md and batch.css); no `depends.json`.
- batch-phone-Q18 (band words): English, as the rest of the board: Finished, In progress, Coming.
