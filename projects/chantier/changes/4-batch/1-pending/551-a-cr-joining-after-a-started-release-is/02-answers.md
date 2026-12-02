# Answers

Short name: `release-waits-edit`

Decided by the Chief of Staff with cautious defaults ("Stop les questions"), taken for the owner, 2026-12-02.

1. release-waits-edit-Q1: **What is wanted.** A: while a release CR has done nothing that cannot be undone (no PR, no pushed branch, no approval, no procedure word, no grant spent), `order after <release> --add|--remove` works on it even when it has started; the refusal stays as today once it has acted. The reading "do not merge: waits for <release>" then follows the release's waits: a CR the release waits for is no longer held by it.
2. release-waits-edit-Q2: **A release that already acted.** A: refused as today, with the refusal naming what it did (PR, push, approval) and the routes left.
3. release-waits-edit-Q3: **`order hold` on a release.** A: unchanged (still refused); the fix is the edit of its waits.
4. release-waits-edit-Q4: **A CR that joins later.** A: `order add` of a CR in a batch whose release has not acted prints, in its line, that the release does not wait for it and the command that makes it wait (`order after <release> --add <cr>`). It does not add the wait by itself: the owner or the Chief of Staff decides.
5. release-waits-edit-Q5: **Scope.** A: the CLI's order commands, the reading `held_reason`, their cards and tests. No change to what a release does once it acts.

Grilled enough: by default (the owner said to stop the questions).

Destination: running batch batch-33.

## Open points of the specification, decided by the Chief of Staff (cautious defaults, taken for the owner, 2026-12-02)

6. release-waits-edit-Q6: **A raw `git push`.** A: acceptable. The record sees a pushed branch only through a `push` or `ship` event and the CLI reads no remote; a release pushed by a raw `git push` would still read as not acted. The specification names it in its Known gaps.
7. release-waits-edit-Q7: **An unspent approval or procedure word.** A: both count as acts: the edit is refused when either is on the entry. The edit never voids an owner's word.
8. release-waits-edit-Q8: **The wording of the reading.** A: it changes, because "waits for <release>" says the opposite of the fact. For a CR that the running release does not wait for, it reads `<release> does not wait for it: order after <release> --add <cr>` (the release's own name and the exact command). The cards that quote the old wording are updated.

## Points of the spec critic, decided by the Chief of Staff (cautious defaults, taken for the owner, 2026-12-02)

9. release-waits-edit-Q9: **The table label of a PR in draft.** A: it takes the same new reading as the `do not merge` line (`<release> does not wait for it: order after <release> --add <cr>`), so one `status` never shows both "waits for" and "does not wait for" for one CR. `draft_waits` and its consumers (the status table, STATUS labels, the board's reading of the label, `judge`) are updated together, and the scope of Q5 widens by that label.
10. release-waits-edit-Q10: **A started release in a stack or series batch.** A: `order after <release> --add <cr>` is allowed in every mode while the release has not acted. In a stack or series batch the line printed says that the release's place and base follow the new wait and that the stack driver restacks it. The Evidence gets a stack case and a series case that prove the release's base follows (the scenario's existing "a CR added to a series once its release has started" case is read and kept true).
11. release-waits-edit-Q11: **A refusal that names a route the next command refuses.** A: the refusal names each route with its precondition: for a release that has acted and is still `working`, `order abandon` is "taken once its Driver has handed it back" and `order drop` is refused while its PR is open; the refusal says so instead of naming a route that fails. One parametrized case (a recorded PR and a live Driver) joins the Evidence.

## Points of the second spec critic, decided by the Chief of Staff (cautious defaults, taken for the owner, 2026-12-02)

12. release-waits-edit-Q12: **A CR that already stands on the release's branch.** A: `order after <release> --add <cr>` is refused for a CR that has started and stands on the release (the CRs `carries.above` names), naming those CRs and the one it would put under the release. Nothing is put under a release that already carries a CR's commits; the owner chooses another route.
13. release-waits-edit-Q13: **One CR or two.** A: two. This CR (`release-waits-edit`) is the edit alone: `has acted`, `order after` on a release that has not acted, the refusal's routes (Q11), the line `order add` prints (Q4), the stack/series line (Q10), the CR of Q12, and the matching cards and tests. It no longer touches the label or the held reading of Q8 and Q9: those move to a second CR, `release-waits-reading`, which follows it and carries the pane's cost (`just mod`, the real-session screenshot, its Known gap). The wording of Q4's line stays in this CR (it prints the command itself and quotes no old reading).
14. release-waits-edit-Q14: **A started release blocked on a question that gains a wait.** A: the line `order after` prints says that the steering session relays the new wait to the release's Driver. The CR's spec does not make the CLI message the Driver.
15. release-waits-edit-Q15: **The mode of Q12's refusal.** A: stack and series batches only, as `carries.mark` is; in a parallel batch `above` reads rank and would refuse legitimate adds. Taken for the owner by the Chief of Staff, 2026-12-02.
