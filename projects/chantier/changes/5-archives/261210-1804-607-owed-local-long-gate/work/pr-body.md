## Summary

chantier could show a long gate as `passed` when the pass was only carried over a rebase from a head that did not hold code the new head holds (a lower pull request added or changed below in a stack, for instance). A "ready to merge" question once went out on such a pass. It could also stay silent when a hand-back skipped the local run with `--no-gate` although the project asks for it. Both are now shown as owed until the run has really happened. Nothing new is refused.

## Deliverables

- A carried pass that crossed another change request's commits is recorded as such. The top of each stack part (every change request in a parallel or series batch), releases and change requests with a waived or exempt gate aside, owes a new run: `status`, the status files and the web board read `carried from <sha>; run owed (across <cr>)`, the Driver's facts box is unchecked, `next` asks for the run and `judge --local-gate` reads `not run (carried from <sha> across <cr>)`. A change request lower in a stack only names what it was carried across.
- Where git cannot tell what a carry crossed, a change request that owes the run reads owed and says it could not be read.
- A `--no-gate` hand-back that owes the local run is named in `status`'s owed lists and gets a reminder line; `judge` words the local run as not run only with `--local-gate`.
- A clean rebase that crosses nothing stays carried, as before.

Web board, the long gate cell: before at `232d91e`, after at `391df3e` (carried from `9c1d894`).

A stack top that crossed an inserted change request, desktop:

![before-top-desktop](https://github.com/user-attachments/assets/846cb6e1-1b1d-488a-a9b2-08c3ecba684e)
![after-top-desktop](https://github.com/user-attachments/assets/a5070976-0440-494a-8ae2-e9bfe7b15061)

A stack handed back, desktop:

![before-handback-desktop](https://github.com/user-attachments/assets/50b3005a-d470-4b14-a9ee-771a5d89b378)
![after-handback-desktop](https://github.com/user-attachments/assets/280a1575-0d0e-4966-b59b-08436e808ee1)

The same, phone:

![before-handback-phone](https://github.com/user-attachments/assets/5684bb8c-f583-469d-b519-4da644e365db)
![after-handback-phone](https://github.com/user-attachments/assets/b5381117-3972-4799-93d1-058e20a2099d)

## Blast radius

Several commands and every surface that shows the gate share the changed view. Records written before carry no crossing keys, but an earlier `--no-gate` hand-back now shows as owed in `status` and `judge`. A plain `git revert` restores the previous behaviour, new keys in old event lines being ignored.

Grade: 2

## Autonomous decisions

- A release change request never owes a carried run, and one stacked above another does not take over its local run: a release runs no local gate for this rule.
- A held change request of a stack owes no carried run until `order unhold` puts it back as a top; a fix of a release standing apart in a stack does owe it.
- A head with a real run or a clean carry owes nothing after `--no-gate`.
- A merged change request in a stack shows the changes it was carried across with no "run owed"; in a parallel or series batch it still does.
- The steering session's due list shows one item per ready change request that owes the run, including those held by a release.
- The `gate.*` strings of the web board moved to `en-gate.js` and `fr-gate.js` to stay under the file size limit; the pull request list's gate cell now wraps instead of being cut off.
- Only a change request with a pull request stacked on it takes the local run over from a `--no-gate` one.
- Only the top of each stack part (every change request in parallel or series) reads owed; the others name what they were carried across.
- The new due item replaces the "no question asked yet" item.
- The reminder and owed lists appear only when the project configures a long gate, and the reminder is never printed for a release.

## Known gaps

- In a stack with change requests still to come, the top of the mergeable part may be told the part top's run covers it, while the stack-gate card has it run the gate.
- When a later `ship` of a ready change request at a new head fails to carry the pass, the older hand-back fallback may still show "carried"; this predates the change and is outside its specification.

<details>
<summary>Details</summary>

## Changes

- `commands/crs.py`, `commands/carry.py`: compute the changes a carry crosses and record `gate_across` or `gate_across_unread` on the `carry` and `handback` events.
- `status/gate.py` and its readers (`ready_line.py`, `advice.py`, `due.py`, `judge_words.py`, `steps.py`, `commands/facts.py`, `commands/facts_gate.py`): one view of "run owed".
- `commands/judge.py`, `commands/driver.py`: the `--no-gate` reminder and clause.
- Cards, `docs/gates.md`, the web board's gate model and strings, tests and the scenario.

## Human decisions

- The rule stays; chantier only shows the long gate as owed until it has really run.
- One pull request for both faults.
- A carried pass over code it did not hold reads owed in every project, whatever its rules.

## Impacts

`status`, `next`, `ship`, `handback`, `judge` and the web board show new "run owed" wording in the cases above.

## Test plan

- [x] New or changed tests (they fail on the previous code, shown at `9c1d894`; carried to `391df3e`: only help size figures moved)
- [x] Local gates at `391df3e`: before the push, none: the PR's CI is the pre-push gate. The local long gate `just scenario` passed on Windows at `391df3e`.
- [x] Evidence: before at `232d91e`, after at `391df3e` (carried from `9c1d894`)
- [x] Review: approved at `391df3e`
- [x] Verified at `391df3e`
- [x] CI green at `391df3e`

</details>

## Internal references

- CR-607 (owed-local-long-gate).
