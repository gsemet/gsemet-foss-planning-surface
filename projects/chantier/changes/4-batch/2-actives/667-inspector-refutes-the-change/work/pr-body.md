## Summary

The Inspector's card says what to judge and what counts as evidence, but not with what stance to review. It now asks the Inspector to try to refute the change, and to approve when it has looked and found nothing blocking.

## Deliverables

One sentence added at the end of the first paragraph of `skills/chantier/references/inspector.md`:

> Your job is to refute the change, not to confirm it: look for what is wrong, and `APPROVE` when you have looked and found nothing `blocking`.

The second half keeps the stance from pushing the Inspector to make up defects.

The sentence takes the card references past their size limit once stacked, so `REFERENCES_TOTAL` in `test_help_topics.py` goes from 726,900 to 727,000 bytes (measured: 726,990).

## Blast radius

One reviewer's card changes; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The sentence goes in the Inspector's card only, not in the Verifier's card nor in added review steps. This is a default taken on the owner's order, for the owner to review on this pull request.
- The sentence is to be removed if the next cost eval shows more review rounds with no real defect found (same default).
- After that eval, the `blocking` items of each extra round are read by hand, for a proposal to keep or remove the sentence; the owner decides.
- Any round caused only by `blocking` items that are not real defects leads to a proposal to remove the sentence, whatever the total number of rounds.

## Known gaps

- The effect on review rounds and cost is not known yet. Only a cost eval after the merge can show it.
- **UNVERIFIED:** the macOS check jobs had not finished when this was written.
- No Windows run of the long gate was made locally: in a stack, only the pull request on top owes it.

<details>
<summary>Details</summary>

## Changes

`chantier brief inspector` opens with this card, so every host gets the sentence with no other edit. What counts as `blocking`, what counts as evidence, the repeat pass and the JSON reply are unchanged.

## Human decisions

- The owner (2026-12-23) asked that defaults be taken for every open point, to be reviewed on this pull request.

## Impacts

The Inspector's brief carries one more sentence. The limit on the total size of the card references is raised by 100 bytes.

## Test plan

- [x] No behaviour change in code: no new test, since a test pinning the wording would not show the Inspector behaves differently
- [x] Local gates at `6a58d65`: None: the PR's CI is the pre-push gate
- [x] Evidence: at `6a58d65`, the diff against the base adds this one sentence, raises the size limit and adds its comment line
- [x] Review: approved at `6a58d65`
- [x] Verified at `6a58d65`
- [x] CI green at `6a58d65` (every Linux and Windows job; the macOS check jobs had not finished)

</details>

## Internal references

CR-667 (batch-37), stacked on CR-662. The defaults under Autonomous decisions were taken on the owner's order of 2026-12-23.

## After the stack restack

Head `a1f1918`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
