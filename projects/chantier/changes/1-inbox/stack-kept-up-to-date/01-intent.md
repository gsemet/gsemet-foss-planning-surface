# A stack batch keeps its stack up to date as CRs turn ready

## Intent

In a stack batch, the stack follows the deliveries on its own: as soon as two CRs are handed back
ready with a PR they are stacked; the owner may merge that stack while the batch goes on; as soon as
two other CRs are ready a stack driver starts again and makes the next stack; a CR that turns ready
while a stack stands is added on top of it, with the tools that exist (`take stack`, `stack`,
`forge-stack`). Today the owner has to ask for it almost every batch.

## Study (batch-33, its `events.jsonl`, read-only, and the code at `5776b305`)

Who made the stacks: the Foreman, each time (`take stack`, stack drivers with leases 1 to 4); the
Chief of Staff made none.

Timeline:

- 20:40 the first stack driver (CR-527, CR-528), ask A-2; the owner merged; 21:48 a second one
  restacked CR-516, CR-517, ask A-3; the owner merged.
- 23:16 a third one stacked CR-518, CR-519, CR-529, CR-532, CR-534; ask A-4 at 00:00; the driver
  ended at its hand-back.
- 00:27 to 05:50: fifteen CRs were handed back ready with a PR (CR-533, 536, 520, 538, 535, 540,
  521, 539, 537, 542, 543, 547, 544, 545, 546). No stack driver ran for 5 h 50, through about 23
  Foreman heartbeats. Each Driver took its base at its take from the CR then on top, so several
  sat on the same branch (CR-534's): a fan, not a line.
- 05:51 the Foreman took the stack (lease 4) with all of them as joins; at 06:00 that driver was
  still restacking (its `stack-order` lists 23 CRs), so `forge-stack show`'s "15 missing" at that
  time was a stack in the making.

Why it is not kept up to date:

1. The due rule the Foreman acts on is silent after the first stack. `stacks.py`'s `stack_due`
   returns nothing as soon as any CR of the batch is `stacked`, merged ones included; `next --epoch`
   and `status` print `take stack now` from it only. CR-534 of this batch (`take-stack-reminder-
   every-time`) fixes that rule, but its PR is still a draft: the batch runs on main, without it.
2. The only reminder that spoke, the `shape stack: next take stack` line of `status --refresh`
   (`stack_shape.py`), is "a reminder, not the rule" (`help stack`); the Foreman did not act on it
   for 5 h 50.
3. A stack driver ends at each hand-back (`stack-ready-to-merge`); "the top goes on growing
   silently" (`help merge-stack-ready`) needs someone to start a driver again, and nothing names
   that moment but the due rule of point 1.
4. Even with CR-534, a single CR ready beside a standing stack is not due (two are needed): the
   third PR the owner wants added waits for a fourth.
5. Nothing tells the owner or the Chief of Staff that a stack is overdue.

The `after` edges the Chief of Staff removed at 23:36 (file overlap only) are not the cause: they
changed which branch a CR started on, not whether a stack driver was started.

Related, not this CR: CR-534 (the due rule, in this batch); inbox `foreman-s-stack-lease-goes-stale-
with-no` (a stale stack lease) and `next-stack-refused-stack-driver`.
