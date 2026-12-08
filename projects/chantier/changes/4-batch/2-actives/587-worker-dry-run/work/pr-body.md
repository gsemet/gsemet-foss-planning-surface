## Summary

The whole eval dry run (`just eval-dry-run`, the offline check of the evaluation kit) takes several minutes, and the agents that write, review and prove a change each ran it again. Their instructions now leave it to the agent that drives the change, which runs it before the first push, and to CI.

## Deliverables

Three role instruction files ("cards", shipped to every project, so they name no command of this one) state one general rule: a check the project's rules ask only of the Driver (the agent that drives a change to its pull request) before the first push, or of CI, is not the worker's to run, even when the specification or the evidence plan lists it.

| Role | Runs the whole check | May run a single case of it |
| --- | --- | --- |
| Coder (writes the change) | no, and writes no gate line for it | yes, when the change touches what it checks or adds a case |
| Inspector (reviews the diff) | no; a missing run or record is not blocking | no |
| Verifier (proves the result) | no; cites the Driver's pre-push note, its log and the forge's check list | yes, on the same condition |
| Driver, before the first push | yes, as before | not concerned |
| CI | yes, as before | not concerned |

A check the project's rules ask of every worker stays theirs; the end-to-end run keeps its own rules.

## Blast radius

Instructions and documentation only, no code. The cards are shipped to every project that uses the plugin. A plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- On a change to the evaluation kit, or one that adds a case, the writing and proving agents may still run single cases; only the whole run is left aside. Settled by the coordinating agent and reported to the user, who may change it.
- For an evaluation-kit change, the proof quoted in the pull request is CI's `eval-dry-run` job at the pushed head. Settled the same way.
- The empty-cache run owed when that CI job's steps change is done by the Driver. Settled the same way.
- Other sentences of the three cards are tightened so that each role's brief stays within its size limit; no limit is raised.

## Known gaps

- A failure of the dry run is now found before the push or in CI instead of while the change is being written; it then costs one more round.
- On a head pushed after the first one, the dry run comes from CI only, on Linux: no Windows run of it at that head.
- The time gained is not measured by this change; it is measured on later batches of work.
- The end-to-end `scenario` run was not run on Windows for this change; CI runs it on Linux.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/coder.md`, `inspector.md`, `verifier.md`: the rule, and tighter wording elsewhere in the same card.
- `CONTRIBUTING.md`, "Daily work": who runs the dry run, single cases, and the empty-cache run of the `eval-dry-run` job.
- `evals/README.md`, "Changing the kit": the proof for a kit change, and who does the empty-cache run.

## Human decisions

- The change belongs to a validated program to shorten the time a change takes to be ready.

## Impacts

Agents writing, reviewing and proving a change wait less. No visual change.

## Test plan

- [x] No behaviour change in code; no new test
- [x] Local gates at `cf4a429` (carried from `1f9e568`): `just check` passes (3865 passed, 39 skipped, Windows); `just eval-dry-run` not owed (cards and documentation only)
- [x] Evidence at `cf4a429` (carried from `1f9e568`): the three role briefs carry the rule within their unchanged size limits; no change to the project rules, the CI workflow, the driving agent's instructions or the agent files
- [x] Review: approved at `cf4a429` (carried from `58c3cb4`: judged before the commit, patch unchanged)
- [x] Verified at `cf4a429` (carried from `1f9e568`)
- [x] CI green at `cf4a429` (all five jobs, `just eval-dry-run (ubuntu-latest)` included)

## Internal references

CR-587 worker-dry-run

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
