## Summary

The first visual test job ran close to its 12 minute limit and was sometimes cancelled, which turned checks red and cost a re-run. The work is now spread better across the four visual jobs, without raising any limit.

## Deliverables

The page tests of three PlantUML features (element pick, ties, diagrams drawn by the host) move from the first visual job to the fourth, which had the most room.

| Visual job (limit 720 s) | Before | After: pull request run | After: full run |
| --- | --- | --- | --- |
| 1 | 575 s to over 720 s | 471 s | 535 s |
| 2 | 558 to 591 s | 568 s | 522 s |
| 3 | 384 to 415 s | 388 s | 427 s |
| 4 | 385 to 412 s | 561 s | 518 s |

## Changes

- `package.json`: a new `test:breakout-4` script runs the three test files, removed from `test:breakout`.
- `justfile`: `ci-visual 4` runs it, with Chromium required.
- The build tests that check what each job runs, the visual scope check, the contributor docs and the delivery requirement follow.

## Impacts

No user-facing change. No visual change. Developers who run one visual job at a time find these tests in job 4.

## Blast radius

The change is limited to which CI job runs three test files; a plain `git revert` restores the previous split.

Grade: 1

## Test plan

- [x] New or changed tests (they fail on the previous code): the build tests failed on the previous split
- [x] Requirements: delivery requirement updated, `just requirements-update`
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` passed at b0dbc46
- [x] Review: committed as b0dbc46
- [x] CI green: the pull request run and a full run (real VS Code jobs included) passed at b0dbc46

## Known gaps

The second visual job, unchanged here, and the fourth take up to 568 s and 561 s of the 720 s limit in the two runs at b0dbc46.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
