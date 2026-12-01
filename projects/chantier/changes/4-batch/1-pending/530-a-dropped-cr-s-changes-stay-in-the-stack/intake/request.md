# A dropped CR's changes stay in the CRs stacked above it

## Origin

Found on 2026-12-01 while specifying `any-cr-leaves-a-batch`. The owner's answer batch-leave-Q22, « A. Bloquer », blocks the merge of the CRs stacked on a release that leaves or is abandoned, and sends the same problem for other CRs that leave a batch to a separate change request: this one.

## What happens today (read by the specification writer; `b600ec4f`)

- A change request dropped from a batch while others are stacked on it leaves its unmerged changes in them.
- Removing them is mostly a card route (`references/topics/stack-drop.md`). `ship` catches them only on a PR out of draft on the default branch, a drop owes no restack, and a CR stacked above can still read "ready to merge".

## Asked

The same rail for any change request that leaves a batch: the CRs stacked on it cannot be merged until its changes are removed.

## Related

- `any-cr-leaves-a-batch` specifies the mark, the route and the rail for a release; this one extends them.
