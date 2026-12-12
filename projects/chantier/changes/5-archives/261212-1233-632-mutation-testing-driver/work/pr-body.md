## Summary

Test suites grow redundant tests that cost run time and maintenance but guard nothing. This adds a Pruning Driver: a new kind of change request (`kind: pruning`) whose Driver runs one mutation-testing campaign on a project's test suite, removes or merges the useless tests, adds the obvious tests for surviving mutants, and keeps the mutation score and coverage within a threshold, each lot proved by a Verifier.

## Deliverables

- A `pruning` CR kind, read from `kind: pruning` under the specification's title, recorded by `open` and `order add`, opening its PR on the default branch and standing in no stack's chain (as a study does).
- The Pruning Driver role on Claude Code and Copilot (same wrapper bodies), with the CR Driver's default models on each host, in the role data and the help topics.
- Its card `pruning-driver.md`: generic, naming no project's rules. Default threshold of 1 point per touched scope for mutation score and coverage, never below 80 % without the user's agreement, a plan the user approves before the long run, runs that fit one lease hold, one round per lot, standing removal rules, holes added as tests or filed as findings, and a report `04-pruning-report.md`.
- The Verifier's card reads the threshold from the run's raw report between lots, and runs the scope's measure itself at the final head.
- `validate` flags a specification with both `kind: pruning` and `kind: study`, and `pr: yes` beside `kind: pruning`; `judge` names the pruning report.

## Blast radius

Grade: 1. New kind and role beside the study's; existing kinds are untouched. A `git revert` restores the previous behaviour.

## Known gaps

- No real campaign was run on a project; the first one is a pruning CR filed in the target project.
- The docs and diagrams that count the Drivers follow in a docs-only change.

<details>
<summary>Details</summary>

## Changes

Kind and roles in `core/no_pr.py`, `core/driver_roles.py`, `commands/joining.py`, `brief.py`, `brief_closing.py`, `playbook/context.py`, `stacks.py`, `status/judge_words.py`, `commands/validate.py`; role data and wrappers; the card, the Verifier card, concepts, spec-writer and no-PR topics; tests in `test_pruning.py` and the brief, model-list, plugin-file and context tests.

## Impacts

Start briefs of other roles do not grow except by the lines the change names.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_pruning.py` and the updated brief, role-data, model-list, plugin-file and context tests
- [x] Local gates at `04d3e10`: the long gate `scenario` passed on Windows (recorded); otherwise none: the PR's CI is the pre-push gate
- [x] Evidence: after at `04d3e10`: open, take, hand-back, judge and validate run on a scratch project
- [x] Review: approved at `61c21db` (committed as `04d3e10`)
- [x] Verified at `04d3e10`
- [x] CI green at `04d3e10`: all 8 jobs pass

</details>

## Internal references

CR-632, batch-35.
