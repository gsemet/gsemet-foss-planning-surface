## Summary

On the Costs page, the receipt of a batch that is not closed carries a red "NOT FINISHED" stamp. On a paused batch whose CRs have all ended, that reads as unfinished work, although only the close is left. Such a batch now shows a green "READY TO CLOSE" stamp ("PRÊT À CLORE" in French).

## Deliverables

- A paused batch with at least one CR and none open (every CR merged, done, cancelled or abandoned) shows the green stamp, on the ticket and on the "Copy as image" PNG. Every other batch not closed keeps the red stamp; a closed batch has none.
- The green variant changes only the stamp's colour (`--ok-ink`); shape, tilt and phone rule are inherited.
- `DESIGN.md` and `docs/web-board.md` name both stamps.
- Tests: a Node-rendered test of which stamp shows in each case, and a check of the stamp stylesheet.

## Blast radius

Grade: 1. Local to the Costs receipt; a plain `git revert` restores the red stamp.

## Autonomous decisions

None.

## Known gaps

- **UNVERIFIED:** screenshots of the green stamp (laptop, phone, copied image) are not yet taken.
