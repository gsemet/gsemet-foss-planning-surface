## Summary

A release change request waits for the other change requests of its batch, and `order after` is the command that changes that list. Until now the command refused any change as soon as the release had started, even when the release had only been prepared and had done nothing that cannot be undone. A change request that joined the batch after the release started could then neither be put before the release, nor could the release be held: the only ways left were dropping the release or merging past the warning.

The list of what a release waits for now stays editable until the release has acted: until it has a pull request, a pushed branch, an approval, the procedure word, a `release go` that went through, a publication or a merged release PR. After it has acted, the refusal names what it did and the routes left.

## Deliverables

What `order after <release>` does, by what the release has done:

| The release | Before | Now |
|---|---|---|
| not started | takes `--add`, `--remove`, `--note` | unchanged |
| started, nothing done (no PR, no pushed branch, no approval, no procedure word, no `go`) | refused: "has started" | takes `--add`, `--remove`, `--note`, prints that the steering session relays the new wait to its Driver |
| started, and acted | refused: "has started" | refused: "has started and has acted (<each act>)", with the routes left, each as its own command takes it |
| started and leaving, or ended | refused | unchanged |

Three lines are new, and the refusal for a change request that already stands on the release:

```text
<release> has started: the steering session relays the new wait to its Driver (this command sends it nothing)
<release>'s place and base follow its waits: it now stands on <base>; the stack driver restacks it (`help stack-restack`)
<release> does not wait for <cr> (it has started and has done nothing that cannot be undone): order after <release> --add <cr> makes it wait
```

```mermaid
flowchart LR
    A[order after release --add cr] --> B{release started?}
    B -- no --> E[change the list, as before]
    B -- yes --> C{acts: PR, push, approval, word, go, publication, merged PR}
    C -- none --> D{cr already stands on it in a stack or a series?}
    D -- no --> E2[change the list, print the relay line]
    D -- yes --> R1[refuse, name the CRs standing on it]
    C -- some --> R2[refuse, name the acts and the routes left]
```

Choices made:

- One function, `acts`, answers "has the release acted" and lists what; `order drop`, `order abandon` and `leftover` keep reading what they read before.
- The two tests "a drop is taken once the Driver has handed the release back" and "an abandon is" live in one place, read by both commands and by the refusal, so the refusal never names a command that fails at once.
- The command never adds a wait by itself: `order add` only tells that the release does not wait for the new change request and names the command.
- In a stack or a series, a started release that gains a wait moves above it with no further write; the command says so and who restacks.

## Blast radius

Grade: **1**. Local to the order commands and the cards that quote them; a plain `git revert` restores the previous rule. What a release does once it acts is unchanged.

## Autonomous decisions

- The check that refuses a change request already standing on a started release is bounded to the stack and series modes, as the carry marking is: a parallel batch has no change request standing on a release's branch.
- An act is counted from the record: a recorded pull request, a `push` or `ship` event, an approval, the procedure word, a `go` result. A branch pushed with a raw `git push` is not seen (see Known gaps).
- The scenario's check of the new `order add` line on the release that has acted in the stack case asserts that no `order after` line is printed there: that release has a PR and an approval, so by design it gets no line.

## Known gaps

- A release whose branch was pushed by a raw `git push`, with no `push` or `ship` event, no recorded PR, approval or word, reads as not acted and stays editable: the command reads no remote.
- Until the next change lands, the reading of a change request that a started release does not wait for still says "waits for <release>" and names no way out; the line of `order add` and the refusals name the command meanwhile.
- A release with no PR that a stack or series edit moved has no `restack owed` line of its own: the line `order after` prints and the chain check at `ship` carry it.
- The relay line is a sentence: nothing records that the steering session relayed it, and the command does not know whether the Driver is blocked on a question.
- A paragraph of the foreman use-case page is rewrapped with one short line (`stack or a`): cosmetic, left as is.

<details>
<summary>Details</summary>

## Changes

- `core/releases.py`: `acts(d, c, events)`; `HEAD_EVENTS` moves here; `drop_waits_for_handback` and `abandon_waits_for_handback`, called by `order drop`, `order abandon` and the refusal.
- `commands/orders_after.py`: a release that started and has not acted takes the edit; the refusal of one that acted; the standing-CR refusal; the relay line and the place-and-base line.
- `commands/release_waits.py`: `arrive` tells, for each open release that started and has not acted, that it does not wait for the new change request.
- Cards and docs: "until it starts" becomes "until it acts" in the chain, release, order-verbs and refusals topics, the concepts page, the `--release` help, the foreman use-case page and the scenario readme.
- Tests: a parametrized suite for each act, the routes, the unspent grant and the refused `go`, the `order add` line, the standing change request, the relay line and the stack and series follow; the scenario gains a started-release case.

## Human decisions

- A release stays editable until it has acted; after that the refusal names what it did and the routes left.
- `order hold` of a release stays refused: the fix is the edit of its waits.
- A change request that joins later is told, never added by itself.
- An unspent approval or procedure word counts as an act: the edit never voids the owner's word.
- A raw `git push` is not seen by the record; accepted.
- A started release in a stack or a series follows its new waits, and the command says the stack driver restacks it.
- A change request that already stands on the release is refused.
- The reading of a held change request and the label of a PR in draft are a separate change.

## Impacts

Owners can put a change request before a release that has only been prepared, without dropping it. No visual change.

## Test plan

- [x] New or changed tests (the rewritten test of the old rule failed on the previous code before its rewrite; the new suite covers each act, the routes, the lines and the stack and series follow)
- [x] Local gates at `882959a`: `just check` pass (3440 passed, 39 skipped); `just eval-dry-run` pass (31 of 31) at `9eaf5d0` and in CI at `882959a`; the long gate `scenario` pass on Windows at `882959a`
- [x] Evidence: after at `882959a`, a probe of each claim on prepared stack, series and parallel batches, with commands and outputs kept in the proof file; before is the refusal of the old rule at `8a052bb`
- [x] Review: approved at `8a052bb` on the round's diff, committed as `9eaf5d0` (carried to `882959a` over a clean rebase)
- [x] Verified at `882959a`
- [x] CI green at `882959a`: checks on Linux, macOS and Windows, the scenario job and the eval dry run all pass

## Internal references

- CR-551 edit-what-a-release-waits-for-until-it-has-acted
- Batch batch-33; follow-up change `release-waits-reading`.

</details>
