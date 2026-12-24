## Summary

Today a retrospective is written and criticised at every batch pause (in a factory batch, at its close) without being asked for, and at every release. After this change the user is asked at the pause whether they want one. Nothing is drafted before their yes, and only the points they pick are filed.

## Deliverables

- At the pause, the Chief of Staff gives the completion report and offers the retro (yes or no). On a yes it is written and judged as before, then the kept points are shown with ideas of what could be done with each, none recommended. Only the picked points are filed.
- Factory batches get the same offer at each pause; the close still waits for the user's word.
- The release agent no longer writes a retro file. It records problems as plain notes, from which the retro is drafted on a yes.
- The line the CLI prints at the pause says the retro is offered. No new command, flag or record key.
- Cards, user docs, diagrams and eval runbooks say the same.

### Diagrams, before (`19ec4d0`) and after (`d8243f0`)

**Batch lifecycle: the retro is offered at the pause, written only on a yes**

Before `19ec4d0`:

![batch-lifecycle before](verifier/evidence/batch-lifecycle-before.png)

After `d8243f0`:

![batch-lifecycle after](verifier/evidence/batch-lifecycle-after.png)

**CR lifecycle: the release records problem notes; the user picks what is filed**

Before `19ec4d0`:

![cr-lifecycle before](verifier/evidence/cr-lifecycle-before.png)

After `d8243f0`:

![cr-lifecycle after](verifier/evidence/cr-lifecycle-after.png)

**Simple CR lifecycle: retro only on your yes**

Before `19ec4d0`:

![cr-lifecycle-simple before](verifier/evidence/cr-lifecycle-simple-before.png)

After `d8243f0`:

![cr-lifecycle-simple after](verifier/evidence/cr-lifecycle-simple-after.png)

**Release agent: problem notes instead of a retro file**

Before `19ec4d0`:

![release-driver before](verifier/evidence/release-driver-before.png)

After `d8243f0`:

![release-driver after](verifier/evidence/release-driver-after.png)

**Release folder: no retro file in its work folder**

Before `19ec4d0`:

![cr-folder-lifecycle before](verifier/evidence/cr-folder-lifecycle-before.png)

After `d8243f0`:

![cr-folder-lifecycle after](verifier/evidence/cr-folder-lifecycle-after.png)

**Batch flow: the critic checks a retro you ask for**

Before `19ec4d0`:

![batch-flow before](verifier/evidence/batch-flow-before.png)

After `d8243f0`:

![batch-flow after](verifier/evidence/batch-flow-after.png)

**Batch flow, board variant: the same change**

Before `19ec4d0`:

![batch-flow-server before](verifier/evidence/batch-flow-server-before.png)

After `d8243f0`:

![batch-flow-server after](verifier/evidence/batch-flow-server-after.png)

## Blast radius

Mostly agent instructions and documentation; the CLI change is printed text only. It changes how every batch ends. A plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The release retro's problems are kept as notes on the release item, so that what only the release agent saw is not lost.
- In cost evals the operator answers yes to the retro offer, so that runs stay comparable with the earlier ones.
- In a factory batch, a yes that comes after new work has started waits for the next pause and covers both periods.
- The automatic retro over the whole factory batch at close is removed; the user can still ask for one.

## Known gaps

- **UNVERIFIED:** that a live Chief of Staff really asks and waits. No test proves it; the first pause after the merge shows it.
- Cards load live from the main checkout: a Foreman or Chief of Staff already running keeps the old rules until it reloads.

<details>
<summary>Details</summary>

## Changes

- Steering and Chief of Staff cards, the retro, factory, release and completion-report topics.
- `commands/endpause.py`, `commands/retro.py`, `declare/retro.py`: printed text.
- A new row in `docs/protective-rules.md`; `README.md`, tutorial, use cases, diagrams and eval runbooks.
- Tests: the pause's `next:` line writes no retro file; the shipped cards tie the retro to the user's yes. Byte figures raised in `test_help_topics.py`; the scenario's pause check follows the new line.

## Human decisions

- The owner's own request: at the end of a batch the retro is offered, never run automatically; the kept points are shown with ideas, and only the user chooses what is filed.
- The owner asked for the default on every open point. The defaults, taken as defaults by an agent and **not the owner's own answers**, are to be reviewed here: the retro is offered at the pause (factory batches included), nobody writes it before a yes, kept points are presented with proposals, only the picks are filed, and a release retro follows the same rule.
- The four open questions of the specification were each answered with the proposed default (yes), also by an agent. They are the four bullets under Autonomous decisions.

## Impacts

A retro now costs nothing unless the user asks for it, and the offer says it adds to the batch's cost.

## Test plan

- [x] New or changed tests: the pause prints the new `next:` line and writes no retro file; the shipped cards tie the retro to the user's yes (they fail against the base)
- [x] Local gates at `d8243f0`: None: the PR's CI is the pre-push gate
- [x] Evidence: diagrams before at `19ec4d0`, after at `d8243f0`
- [x] Review: approved at `d8243f0` (carried from `79ffc86`: rebased, same tree)
- [x] Verified at `d8243f0`
- [x] CI green at `d8243f0`

</details>

## Internal references

CR-664 "Retro offered at the pause; the user picks what is filed", batch-37.


## After the stack restack

Head `87f7b15`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
