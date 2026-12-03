## Summary

What a run of a batch of agents costs, and how well it did, was worked out by hand with throw-away scripts: an eval run printed only its dollars and the steering share. The eval kit now prints a cost scorecard from a run's transcripts, the same way for every run, beside named baseline runs and checked against cost targets, and this repository's rules ask for that eval at the end of every batch.

## Deliverables

```mermaid
flowchart LR
  W[sandbox workspace] --> S[cost_scorecard.py]
  T[cost-targets.json] --> S
  B["baseline cost-*.json"] -- "--against" --> S
  A["audit.py --sandbox"] --> S
  S --> M["Cost scorecard block (stdout)"]
  S -- "--save / --save-cost" --> J["evals/results/cost-*.json"]
```

Run 8 (the fixed reference) beside run 7, from the committed files. The full block is posted as a comment on this pull request. Neither run counts toward a release, and run 7 ran a stale CLI build.

| figure (whole run) | run 8 | run 7 |
| --- | --- | --- |
| model calls | 1064 | 791 |
| dollars | 30.04 | 14.45 |
| chantier commands | 923 | 487 |
| help requests | 311 | 122 |
| help and card characters read | 1054222 | 308433 |
| usage errors / refusals | 50 / 19 | 23 / 14 |
| workers started as threads | 5 | 2 |
| audit checks passed (given from the report) | 495 of 497 | 30 of 33 |
| judge fails (given from the report) | 0 | 0 |

Run 8 against the cost targets: missed `help-requests`, `usage-errors`, `instruction-chars`, `driver-commands`, `driver-calls`, `worker-threads`, `driver-effort` and `driver-first-call`; `first-call-tokens` and `audit-judge` take run 8 as their baseline, so on run 8 they only show that the baseline is usable. A missed target is reported and fails nothing.

Run 8's figures beside the earlier hand-made study:

| figure | this script | study | cause of the difference |
| --- | --- | --- | --- |
| model calls | 1064 | 1064 | none |
| chantier commands | 923 | 859 | the study misses calls made through other shell function or variable names (+71); it also counts calls after `do` in a loop and text in here-documents (-7) |
| help requests | 311 | 297 | the same missed names; the study counts every `--help` string of a shell command, the script only the CLI's |
| usage errors | 50 | 68 | the script counts at most one usage error per shell call's result; the study's method could not be checked |
| workers started as threads | 5 | 4 | the script counts the retrospective critic as a worker |

## Blast radius

The eval kit, its docs, one recipe, one repository rule and three result files; no shipped plugin or CLI file. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- Agents mostly call the CLI through a shell function, which the existing behaviour measure does not read; the scorecard rewrites those calls before classifying them (a Driver otherwise read 5 commands instead of 61). The behaviour measure is unchanged.
- The kept workspaces of runs 4, 7 and 8 were already closed, so the scorecard also reads a closed batch's record, and takes the audit's and judge's results from the run's committed report. Agreed by the batch's steering session, not by the user.
- A closed record names no steering session, so the script finds it from the `foreman transcript` calls in the workspace's own transcripts.
- A task or session id inside a saved refusal or usage message is written `<id>`.
- The full scorecard is a comment, with the run-level figures here, to keep the description readable.
- Cautious defaults taken while the work was specified, not the user's own words: run 8 is the baseline and runs 4 and 7 further points; a figure that cannot be computed reads unknown, never estimated; no home path or user name is committed; the rule is this repository's only and the eval starts on the owner's go; the eval is the existing five-change campaign in stack mode on the batch's host, compared with run 8 and with the previous batch's closing eval; the batch's cost targets are checked and a missed one fails nothing; quality verdicts and wall-clock time sit beside the cost; model calls of each agent that drives one change at most 45; characters read are compared with run 7, its stale CLI build said beside it.

## Known gaps

- Departure from the specification (its sections on the scorecard's input and on the baselines): the scorecard also reads a closed record, and the three baseline files were made by the script, not by the audit with `--save-cost`.
- The audit and judge results of runs 4, 7 and 8 are given from each run's committed report, not computed by an audit run; each saved file's note says so. The script checks the report's name only; the numbers were typed from it.
- In the three baseline files these figures read `unknown`, never estimated, because closing the batch removed its record files: inspection rounds per CR, `NOT VERIFIED` verdicts, and wall-clock minutes.
- A closed batch steered in direct mode is refused by the scorecard.
- A `help` call over a loop variable counts under the topic `other` (9 in run 8), and refusals include git `error:` lines printed in a call that also ran the CLI.
- Run 4's file reads 528 model calls; its report says 526 at the audit.
- Run 7's committed report says its cost was not measured (the steering session was not found); the scorecard finds that session another way and prices the run at 14.45 dollars.
- In run 8's file the fifth sandbox change costs 4.72 dollars, while the run's report says at least 4.27; the run totals agree at 30.04.

<details>
<summary>Details</summary>

## Changes

- `evals/kit/cost_scorecard.py` (new) and `evals/kit/cost-targets.json` (new).
- `evals/kit/audit.py`: prints the block on a sandbox run; `--against`, `--save-cost`, `--note`; no check added, no exit code changed.
- `evals/kit/dry_run.py`: the `cost-scorecard` case.
- `justfile`: the `cost-scorecard` recipe.
- `AGENTS.md`, `evals/README.md`, `evals/real-foreman/RUNBOOK.md`: the rule and how to report it.
- `evals/results/cost-*.json`: the baselines of runs 4, 7 and 8.

## Human decisions

- Cost is now followed closely in the evals: every batch ends with an eval that concentrates on the agents' start cost, the size of the cards they read and the overall efficiency.
- An eval compares before and after this batch's cost changes; no desktop-host run.
- Lower the cost without losing precision; a somewhat longer run is acceptable.

## Impacts

Whoever runs an eval sees a `## Cost scorecard` block after the audit's cost lines. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): the dry run's new `cost-scorecard` case
- [x] Local gates at `4f6c355`: `just check` (3730 passed, 39 skipped); `just eval-dry-run`, quoted below
- [x] Evidence: the three result files come from the kept workspaces of runs 4, 7 and 8, and regenerated byte for byte on the reviewed tree; a case-insensitive search of them for the home folder's path and the login name finds nothing
- [x] Review: approved at `4f6c355`
- [x] Verified at `4f6c355`: the three result files regenerate byte for byte from the kept workspaces; the live audit path is proved by the dry run's case only, no kept workspace being open
- [x] CI green at `4f6c355`

```text
ok cost-scorecard: claude: 88 calls, the Driver's counts, 0 worker thread(s); t3code: 90 calls, the Driver's counts, 1 worker thread(s); the audit's block, `--against`, the targets, the privacy refusal, the closed record
dry run: 35 of 35 cases as expected
```

## Internal references

CR-572 cost-eval.

</details>
