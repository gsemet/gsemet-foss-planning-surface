# CR-683 description check (body of PR 735 as posted again)

Result: VERIFIED
Head: 3c30038e8a060078a1e2f6ab2e45a90f9cadf861
open: none
Scope: the failed items (D1, D2, D3) and the Wording lines of the earlier pass; the rest is carried from that pass, at the same head.

Judged: `gh pr view 735 --json body,title,headRefOid` (head 3c30038). The posted body equals `work/pr-body.md`, trailing blank lines aside. `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md` shows only the changes below.

## Failed items

- D1, fixed: the Autonomous decisions bullet now limits the hold to a described main machine (`main: yes`) and says a `take` on the main machine is still due with none marked. Proof: `verifier/desc-nomain.log`, 4 of 4, at 3c30038.
- D2, fixed: Human decisions now has the stack bullet (`02-answers.md` Q52.1, and `topics/remote-driver.md` in `git diff baff619 3c30038`).
- D3, fixed: "Local gates at `3c30038`" is unchecked, "None: the PR's CI is the pre-push gate".

## Wording lines

The four are applied as written: Known gaps (lost Driver bullet), Deliverables (`machine:` line; the surface slot bullet added), Changes (`forge/watch_stack.py`, `stack_upkeep.py`). The changed text brings no new fault.

## Check state at the head

`gh pr view 735 --json statusCheckRollup`: `just check (ubuntu-latest)` FAILURE, the five others SUCCESS, as the body says. `gh pr view 736`: head baff619, the same job FAILURE, as Known gaps says.
