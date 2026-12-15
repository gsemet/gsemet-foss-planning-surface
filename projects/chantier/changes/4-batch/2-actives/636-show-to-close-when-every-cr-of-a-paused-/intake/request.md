# Show "to close" instead of "NOT FINISHED" on the Costs receipt of a paused batch whose CRs have all ended

On the web board's Costs receipt, a batch that is not closed shows a red "NOT FINISHED" stamp. The user saw it on the Studio project's batch-14: paused, every CR ended (26 merged, one done with no PR, one cancelled), waiting for the user's word to close. The user believed the batch closed. The stamp reads as "work not done" when the only thing left is the close, which needs the user's yes.

## The user's words (2026-12-15)

"le batch 14 est bien cloturé pourtant il apparait comme pas fini ? pourquoi et comment le fixer ?" Then, offered the fix: "oui".

## Wanted

When a batch is paused and every CR has ended, the receipt shows a "to close" stamp (not red alarm) instead of "NOT FINISHED". A batch with a CR still running or waiting keeps "NOT FINISHED".

## Where

`css/views/costs-stamp.css`, `DESIGN.md:357`, the Costs view in `js/views/` (web client, which reads its `DESIGN.md` first).

Not grilled yet.
