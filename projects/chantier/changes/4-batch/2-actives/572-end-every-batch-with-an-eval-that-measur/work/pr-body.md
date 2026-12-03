## Summary

What a batch of agents costs, and how well it did, was worked out by hand with throw-away scripts: an eval run printed only its dollars and the steering share. The eval kit now prints a cost scorecard from a run's transcripts, the same way for every run, beside named baseline runs and checked against cost targets, and this repository's rules ask for that eval at the end of every batch.

## Deliverables

```mermaid
flowchart LR
  W[sandbox workspace] --> S[cost_scorecard.py]
  T[cost-targets.json] --> S
  B[baseline cost-*.json] -- "--against" --> S
  A[audit.py --sandbox] --> S
  S --> M["## Cost scorecard (stdout)"]
  S -- "--save / --save-cost" --> J[evals/results/cost-*.json]
```

## Blast radius

The eval kit, its docs, one recipe and one repository rule; no shipped plugin or CLI file. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- Agents mostly call the CLI through a shell function, which the existing behaviour measure does not read; the scorecard rewrites those calls before classifying them, and the behaviour measure is unchanged.

## Known gaps

- The three baseline files are not made yet.

<details>
<summary>Details</summary>

## Changes

- `evals/kit/cost_scorecard.py` (new) and `evals/kit/cost-targets.json` (new).
- `evals/kit/audit.py`: prints the block on a sandbox run; `--against`, `--save-cost`, `--note`; no check added, no exit code changed.
- `evals/kit/dry_run.py`: the `cost-scorecard` case.
- `justfile`: `cost-scorecard`.
- `AGENTS.md`, `evals/README.md`, `evals/real-foreman/RUNBOOK.md`: the rule and how to report it.

## Human decisions

- The kit prints the scorecard from a run's transcripts, and the report holds it beside the baselines' figures.
- Run 8 is the fixed baseline, runs 4 and 7 further points; a figure that cannot be computed reads unknown, never estimated; no home path or user name is committed.
- Every batch of this repository ends with the eval before its release (not a rule for other projects); it starts on the owner's go.
- The eval is the existing five-change campaign in stack mode on the batch's host; every closing eval is compared with run 8 and with the previous batch's closing eval.
- The batch's cost targets are checked; a missed one is reported and does not fail the run.
- Quality verdicts and wall-clock time sit beside the cost, so a saving that lost precision is seen.
- The model calls per CR agent target is at most 45; characters read are compared with run 7, its stale CLI build said beside it.

## Impacts

Whoever runs an eval sees a `## Cost scorecard` block after the audit's cost lines. No visual change.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates
- [ ] Evidence
- [ ] Review
- [ ] Verified
- [ ] CI green

## Internal references

CR-572 cost-eval.

</details>
