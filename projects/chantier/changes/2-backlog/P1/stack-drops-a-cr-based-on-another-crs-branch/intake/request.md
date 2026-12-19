# The stack chain silently drops a CR whose PR is based on another CR's branch (P1)

Owner's word (2026-12-19): file a P1 ticket for chantier. Found by the CoS and the Foreman of markdown-okf-schema-studio, batch-15 (stack shape), night of 2026-12-18/19.

## What happened
Four CRs in one chain, PRs based on one another on the forge: #753 (CR-647, on main) ← #750 (CR-645, on main with CR-647's commit below it) ← #751 (CR-646) ← #752 (CR-640, the release).

- `stack CR-647 CR-645 CR-646 CR-640 --lease 16` prints `stack order: CR-647 → CR-645 → CR-646 → CR-640`, but the next `stack --batch batch-15` / `next stack` reads `CR-647 → CR-645 → CR-640`: CR-646 is gone, with no error. It also records CR-640's base as CR-645's branch while the forge has #752 on CR-646's branch.
- CR-646's hand-back is recorded `PR in draft` even when its Driver hands back `ready` and the PR is out of draft on the forge, CI green. `help stack` says: "a CR based on another CR's branch hands back `PR in draft`".
- `forge-stack create` then sends only PR #750 to the forge: `error: gh api -X POST repos/<owner>/<repo>/stacks -F pull_requests[]=750: gh: Invalid request. Invalid property /pull_requests: 2 items required; only 1 was supplied (HTTP 422)`.
- `push --unit stack` refused: `CR-646 is not in the chain of a stack batch; push it with its own lease (no --unit)`.
- `ship` of CR-645 refused: PR #750 is on main and out of draft but its head carries CR-647's commit (PR #753); the CLI offers to put the PR back to draft or to rebase without CR-647's commits.
- The watcher kept saying "stack overdue: take stack due" while no stack could be formed.
Result: no forge stack object; the owner got four base-chained PRs to merge by hand, bottom-up. Nothing was worked around (no manual `gh api`, no `gh pr edit --base`).

## Expected
A chain of 3+ CRs made of PRs based on one another is one stack: every member stays in the chain whatever its hand-back kind (`ready` vs `PR in draft`), the forge stack is created with all its PRs (the 422 shows only one was sent), and the hand-back kind of a CR on another CR's branch does not remove it from the chain. A CR that joins below the chain (a fix on main, here CR-647) re-bases the others without breaking `ship`.

## To do
Reproduce on a scenario (a 4-CR stack where one CR's PR is based on another CR's branch and one fix is added below), find why `stack` drops the CR (hand-back kind filter? chain built from `ready` hand-backs only), fix it, and add a scenario test. Related: the overdue-stack nag must not repeat when the stack cannot form.
