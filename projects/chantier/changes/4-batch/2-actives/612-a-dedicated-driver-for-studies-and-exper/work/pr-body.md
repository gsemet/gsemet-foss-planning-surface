## Summary

A study or an experiment is a change request whose result is a report, never a PR. Until now it went through the whole code flow (rounds, review, proof, ship), which is costly for work whose code is thrown away. This adds a study Driver of its own, and a read-only reviewer for its report.

## Deliverables

- A `kind: study` line in a specification, asked at the grill and recorded as the CR's kind when it joins a batch.
- A **study Driver**: it works in a detached worktree of its own, writes `04-study-report.md` and hands back with `--no-pr`. No rounds, gate, ship, push or PR.
- A **study reviewer**: when a study reads findings ready, the user is asked whether another model reviews the whole report, with each offered model's price.
- `round`, `ship`, `gate`, `push` and `handback ready` without `--no-pr` are refused on a study with one line naming its way.

```
kind: study ─► joins as study ─► take: study Driver ─► 04-study-report.md ─► findings ready
                                                              │
                       review? (user picks a model or none) ◄─┘ ─► order accept ─► findings filed
```

Proved at `4dbf79f` (carried from `2e70693`) through the CLI on a scratch project: the join as a study, the refusals, the study Driver's brief, the no-PR hand-back and acceptance, the reviewer's brief and the stack and series order.

## Blast radius

Several features share the changed code (CR joining, stack ordering, hand-back, brief, host rows). A plain revert restores the previous behaviour; a batch already holding a study would need its kind handled by the reverted CLI.

Grade: 2

## Autonomous decisions

- The study Driver's card also says to restore what it changed and delete what it added before `git worktree remove`, which refuses a dirty tree.
- The study reviewer's card carries the same `Shell:` line as every worker card.
- The CR-folder lookup moved out of `brief.py` into `commands/brief_folder.py` to keep the file under the size limit.
- Brief and help-topic size figures are raised to take the new text.
- The study Driver ships with the QA Driver's model lists, and the study reviewer with the retro critic's.
- On a host where `--offered` is refused (all but T3 Code), the review ask offers only the list's first model, or no review.

## Known gaps

- **UNVERIFIED:** no real run on a host. The start rows of the study Driver and the study reviewer are marked untested; the first study taken in a batch proves them.
- No scenario step for a study: the refusals are covered by in-process tests.
- The local run of the long gate on Windows did not run at this head: the change on top of the stack owes it; `just scenario` ran in CI on Linux only.
- In a series batch, a CR declared `after` a parked or held study makes the CRs above it wait too, where a parked code change would be passed over.

<details>
<summary>Details</summary>

## Changes

- CLI: the kind is recorded at the join (`commands/joining.py`) and refused for a release or a fix; a study holds no place in a stack (`stacks.py`) while a CR listed `after` it still waits; the no-PR hand-back records no verdict or worktree warning for it.
- Roles: `study-driver` and `study-reviewer` in `roles.yaml`, with their cards, agent files for both hosts, default model lists and host rows.
- Cards: the grill, the specification writer, the Foreman, the Chief of Staff, the no-PR acceptance topic.
- `AGENTS.md`: the two rules on model choice name the user's pick at a study's review ask.
- Eval kit: the audit and role lists know the new roles.

## Human decisions

- The grill decides with the user that a CR is a study; the Foreman then starts the study Driver by itself.
- The study Driver may code prototypes or mocks but does not follow the code flow; that code is thrown away and only the report stays.
- The user is asked whether another model reviews the whole report, with each model's cost; the findings the user keeps are filed as change requests.
- A CR declared `after` a study waits for it; only the stack's chain skips a study.

## Impacts

- A study reads "no verdict" nowhere: not at findings ready, not in its status files nor in the batch history.
- The board's excerpt of a specification skips a `kind:` line.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates: None: the PR's CI is the pre-push gate
- [x] Evidence: after at `4dbf79f` (carried from `2e70693`), in-process tests and a CLI run on a scratch project; there is no before, the roles being new
- [x] Review: approved at `4dbf79f` (carried from `2e70693`)
- [x] Verified at `4dbf79f` (carried from `2e70693`)
- [x] CI green at `4dbf79f`

</details>

## Internal references

CR-612, batch-35.
