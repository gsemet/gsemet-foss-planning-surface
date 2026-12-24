# CR-671 description check, PR 718
Result: VERIFIED
Head: 1e52a7c583e40235d19aed215d2706605ac79771
open: none

## The item that failed (the Verified box's reason)
- Posted now: "carried from the pass before the restack, the later commits leaving the reminder's own code unchanged".
- True at 1e52a7c: `git diff --stat f214b49a 1e52a7c5` on `stack_upkeep.py`, `commands/stack_rows.py`, `commands/watch*`, `commands/driver.py`, `forge/watch.py`, `forge/watch_stack.py`, `declare/watch.py` is empty. `forge/watch_net.py` changed (spacing of the forge check), not the overdue reminder (previous pass).

## As posted
- `gh pr view 718 --json body` equals `work/pr-body.md` (line endings and outer blank lines aside); head 1e52a7c.
- `gh pr checks 718`: all 6 pass.
- `git diff --no-index work/scratch/pr-body.checked-2.md work/pr-body.md`: that one reason only; the rest is carried from that check (same head, same text).
