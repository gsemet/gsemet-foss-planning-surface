## Summary

The first pruning campaign on `src/core` could not start: the mutation target's initial dry run runs every `test/core` file and timed out on a busy machine (Stryker's default limit is 5 minutes), and the campaign rules left two cases open (a test that only kills mutants in another sub-folder, and a test that reaches a timed-out mutant). This PR fixes those three gaps so a campaign can run. It removes no test and runs no long measurement.

## Deliverables

The rules a campaign follows now say:

| Case | Rule |
| --- | --- |
| Dry run | `just mutation-core` runs every `test/core` file whatever the sample, with a 15-minute limit; run it on an otherwise idle machine |
| Candidate tests | judged "kills no mutant" in the run of their own sub-folder; before any removal, the test files of other sub-folders that import the candidate's modules are run too, and the candidate stays if it kills a mutant there |
| Timeouts | a test that reaches a mutant counted as timed out stays: the timeout holds the score |

## Changes

- `scripts/stryker.config.mjs`: `dryRunTimeoutMinutes: 15`, with a comment saying why.
- `CONTRIBUTING.md`: one line in "Mutation testing of src/core" (idle machine, 15-minute limit), and two paragraphs in "Rules of a pruning campaign" (judging across sub-folders, timeouts).

## Impacts

No visual change. Contributors running `just mutation-core` get a longer dry-run limit; campaign runners get the two extra rules.

## Blast radius

Grade: **1**. A documentation change and one Stryker option that only affects the manual mutation run; a plain `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests: No behaviour change
- [ ] Requirements: No behaviour change
- [ ] Changelog: No user-facing change
- [ ] Local gates at `3d5a93a`: `just check`: every step passed except `unit`, which stalled on a loaded machine with no failed test; the Stryker config loads with the new option
- [ ] Review
- [ ] CI green

## Known gaps

- No removal and no mutation or coverage run in this PR: the campaign's long runs wait for a free machine, so no before or after figure exists yet. The planned scope (`src/core/edits`) and its steps are in the campaign plan.
- A coverage command with a failing threshold, a reset target between measures and a per-sub-folder time are left to follow-up changes.
- **UNVERIFIED:** the full `just check` at `3d5a93a`: its `unit` step did not finish locally; CI runs it.

## Internal references

CR-628, batch-15; plan: `work/pruning-plan.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
