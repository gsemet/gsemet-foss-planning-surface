## Summary

Twice a release commit prepared "ready to release" could not finish on its own: attaching screenshots to the version PR, or pushing a branch that holds them, was treated as irreversible, so it waited for the owner's approval or for the merge of the changes under it. Pushing the release branch, opening or updating its PR and attaching its images now need neither. The merge, the tag, the publication and every other step the release procedure names as irreversible still do.

## Deliverables

- The release instructions (the cards the agents read) now say what is irreversible, with the exception: the push of the release branch, its PR and its images.
- The three answers of `release go` that turn a release agent back now say so too, so a needless call does not end in a blocked hand-back. Their existing text is unchanged at the start.

The two reported cases, replayed by reading the instructions:

| Case | Before | After |
| --- | --- | --- |
| Version PR on top of a stack not merged yet, with two screenshots | `release go` refused until the stack was merged | push and PR, images included, with no `release go` |
| Release commit holding three images, everything under it merged | push counted as an irreversible upload, about six hours of waiting for approval | push and PR with no `release go` |

In both, `release go` is left for the procedure's irreversible steps only.

## Blast radius

Several release instructions and three CLI messages; no decision, budget or log of `release go` changes. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- Every step the release procedure names as irreversible still takes `release go`, wherever it sits (a procedure with no release PR included). Only the release branch's push, its PR and its images are carved out.
- An image uploaded as an asset of the published release goes with the publication, which keeps its `release go`.

<details>
<summary>Details</summary>

## Changes

- Release instructions under `skills/chantier/references/`: the release agent's card and the evidence, ship, take and chief-of-staff topics.
- `rails_release.py` and `commands/release.py`: the same clause appended to the three refusals.
- `docs/protective-rules.md` row A25 rewritten; `docs/use-cases-foreman.md` gains half a sentence.
- The size limits the tests set for five of those topics are raised to their new size.
- Tests: the cards say the exception and none calls an upload or a push irreversible; the three answers carry the clause; in a stack, a release over a ready, unmerged change is shipped and handed back with no `release go`.

## Human decisions

- Pushing the branch and opening the version PR no longer needs the owner's word, images included; merge, tag and publication still do.
- This covers both a version PR on top of a stack not merged yet and a release commit asked "ready to release". An image attached to a PR is not irreversible.

## Impacts

A release agent pushes and opens the version PR without stopping, and replaces a picture on it while it waits for its merge. The release agent's start instructions are not longer; some topics it reads on demand are.

## Test plan

- [x] New tests of the card words and of the three answers fail at `e2e8b08` and pass at `40dbe1b`; the stack ship and hand-back test and the size limits pass on both (coverage)
- [x] Long gate `scenario` passed locally on Windows at `40dbe1b`
- [x] Evidence: before at `e2e8b08`, after at `40dbe1b`
- [x] Review: approved at `40dbe1b`
- [x] Verified at `40dbe1b`
- [x] CI green at `40dbe1b`

</details>

## Internal references

CR-600, release branch push and PR, images included, need no go.
