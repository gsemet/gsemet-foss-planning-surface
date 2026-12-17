# Foreman fills free slots at once

## Problem

In batch-36, in the night of 2026-12-15/16, at least one slot of two stood free with CRs takeable for 6 h 09 (22:47 to 04:56 UTC), both for 1 h 22 of it, and it happened again at 07:52 UTC. `next` named a CR to take and the Foreman card already says "start every CR `take` accepts, up to the free slots". It was not forgotten: the Foreman and the CLI did not apply the same rules. The Foreman kept a slot for a blocked CR, counted the stack driver as holding one (which also held a `take stack` back for 85 minutes), followed an order of CRs the Chief of Staff gave in chat and nobody recorded, guessed a dependency, feared rebases, and waited for the Chief of Staff's go. Drivers did not wait after their hand-back: the four checked ended their run 2 to 3 seconds after it.

## Outcome

- A free slot with a takeable CR is filled at once by the Foreman alone. Only the record keeps a CR back: an unmet `after`, `order hold`, or a park; never the Foreman's own judgment, a chat message, a guessed dependency or the wish to avoid rebases.
- What holds a slot is said where the Foreman decides: a working CR and an open QA order do; the stack driver and the demo driver do not. A due `take stack` starts at once, even with every slot held.
- `order hold` and `order unhold` act on a queued CR too (refused today). The Chief of Staff records a wait before it speaks of it: a real dependency (`order after`) on its own, a hold only on the user's word. A Foreman's doubt goes by `chain <cr> after <cr>: <reason>`, and it takes the next takeable CR meanwhile; when the doubted CR is the only one, it waits for the answer.
- The user's chat "hold" for the whole batch is recorded (`order slots --note 0`), so `next` and the alarm are silent. The user's priority note on a CR wins over the order `next` prints.
- The Griller writes in `depends.json` every dependency a CR's own files state; `order add` records it.
- No slot is reserved for a blocked CR. One the user cleared (a round granted, a wait cleared) takes the first free slot, before any queued CR; the cap is never exceeded.
- `next` lists every takeable CR in order, the cleared blocked ones first, and says the rule; the Foreman card says it in one sentence.
- After 20 minutes of a free slot with a takeable CR, one watcher line, `watch: slot idle since HH:MM: <crs> takeable`, told once per episode, wakes the Chief of Staff.
- When the surface's limit (CR-642) holds the project back, there is no take line and no alarm.
- `retro draft` prints the batch's idle-slot time per episode, from the slot history CR-642 adds.

## Depends on

CR-642 (the surface limit, the slot history, the same files).

## Not in scope

- A Driver waiting after its hand-back: not observed; no Driver card text.
- The user's merge and round decisions stay the user's.
- Idle time in `status` and the mini status line (not chosen).
- The demo driver itself (its own CR).
