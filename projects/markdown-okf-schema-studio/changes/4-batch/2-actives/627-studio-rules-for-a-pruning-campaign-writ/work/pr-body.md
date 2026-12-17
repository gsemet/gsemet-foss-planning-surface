## Summary

A test pruning campaign on `src/core` removes tests, but the rules for it lived only in an archived note that no contributor or agent reads. This adds them to `CONTRIBUTING.md` and links them from `AGENTS.md`, so whoever starts a campaign finds which test may be removed, which always stays, how far the figures may fall and which commands to run.

## Deliverables

A new section, "Rules of a pruning campaign", right after "Mutation testing of src/core":

| Rule | What it says |
| --- | --- |
| Candidate | Only a test that kills no mutant ("Tests that kill nothing" in the report) may be removed. A redundant test is never removed, and a test the report does not judge is never removed. |
| Whole run | A sample never decides a removal: the whole sub-folder is run. |
| Stays | Regression and boundary tests stay. A test with `@tests_req` stays unless a test that stays carries the same requirement in the same commit, with no loss in `just requirements-update`. |
| Merge | Near-duplicate tests may be merged when every assertion is kept. |
| Figures | Sub-folder under 80 % mutation score: no fall of the score or of the coverage, tests are only added. At 80 % or more: a fall of at most 1 point each, never under 80 % without the maintainer's agreement. |
| Commands | `just mutation-core [SAMPLE]`, `just check-markers`, `just requirements-update`, `just check`. |

`AGENTS.md` gets one entry in its "Guidelines" list that points at the section.

## Changes

- `CONTRIBUTING.md`: the new section, with its three tables.
- `AGENTS.md`: one guideline entry linking to the section.

## Impacts

No visual change. Documentation only; no test, script or configuration is touched.

## Blast radius

Grade: **1**. Two documentation files; a plain `git revert` restores the previous state.

## Autonomous decisions

- The sub-folder run counts as a whole run for the "sample never decides" rule, even though the mutation report still calls it a sample.

## Known gaps

- No command measures the code coverage of `src/core`: the plan of each campaign says how it is measured and the maintainer agrees to it before the first removal.
- A removal is judged on the mutants killed inside the run sub-folder; mutants its tests kill in another sub-folder are not seen.
- The rule for a test with `@tests_req` asks for the same requirement, not the same scenario of that requirement.

<details>
<summary>Details</summary>

## Human decisions

- The rules live in `CONTRIBUTING.md`, next to the mutation testing section, with one line in `AGENTS.md`.
- Under 80 % the figures may not fall at all; elsewhere by at most 1 point, never under 80 % without agreement.
- The prudent rule wins: a test is removed only if it kills no mutant, and no redundant test is removed.

## Test plan

- [x] New or changed tests: No behaviour change
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates at `5b76e27`: `just check` passed every step except the unit step, where two Chromium-based tests and one cost-per-block test failed on a loaded machine in files this documentation change does not touch; CI is the judge
- [x] Review: approved at `54e94cb` (carried to `5b76e27` over a clean rebase)
- [x] Verified at `5b76e27`
- [x] CI green at `5b76e27`

</details>

## Internal references

- CR-627, batch-15.
