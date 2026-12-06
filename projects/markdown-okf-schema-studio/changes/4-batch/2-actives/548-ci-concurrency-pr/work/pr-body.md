## Summary

Each push to a pull request used to leave the CI run of the previous head running. It used runner minutes and held the queue for a result nobody reads. A new push to a pull request now cancels the CI run of its older head, and only that one. A push to `main`, a manual dispatch (heavy or not) and a re-run of either always run to the end.

## Deliverables

`.github/workflows/ci.yml` gets one workflow-level `concurrency` block:

```yaml
concurrency:
  group: ci-${{ github.event_name == 'pull_request' && format('pr-{0}', github.event.pull_request.number) || format('run-{0}', github.run_id) }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```

| Event | Group | Cancels an older run of the group |
| --- | --- | --- |
| `pull_request` for PR 42 | `ci-pr-42` | yes |
| `pull_request` for PR 43 while PR 42 runs | `ci-pr-43` | PR 42's run is untouched |
| `push` to `main` (run id 100) | `ci-run-100` | no; a later push to `main` neither queues nor cancels it |
| `workflow_dispatch`, run id 200 | `ci-run-200` | no |
| re-run of `main` run 100 | `ci-run-100` (same run id) | no |

Outside pull requests every run gets a group of its own, keyed by its run id. A shared `main` group would not be safe: GitHub keeps one pending run per group and drops the older pending one even with `cancel-in-progress: false`. That could drop the run of the version push, the only one that can tag its version.

## Changes

- `.github/workflows/ci.yml`: the block above; no job, `if:` or `concurrency` of a job changes.
- `test/build/test_ci_concurrency.py` (new, added to `just release-tests`): reads the shipped workflows and evaluates the group for the cases of the table; checks that no head SHA is in the group, that no job has its own `concurrency`, that `pages.yml` has none and that `release.yml` keeps `cancel-in-progress: false`. It is a new file because `test_workflows.py` is at the size limit.
- `requirements/`: scenario S13 "Superseded pull request runs" in SwRS-MDOKFSTUDIO-CORE-076, with the generated files and a log entry.
- `.agents/guidelines/ci.guidelines.md` (rule 13) and `docs/how-we-test.md`: one addition each.

Known limit, accepted: "Re-run jobs" on the run of a superseded head joins `ci-pr-<n>` again and cancels the newest head's run if it is still in progress. Re-run the newest head instead. The group is keyed by the pull request number and not by the head SHA, because a SHA key would stop cancelling superseded runs.

## Impacts

No visual change and no user-facing change. Fewer wasted runner minutes on pull requests.

## Blast radius

Grade: 3 (CI workflow). A mistake in the expression could cancel runs that must finish, or leave old runs going. The test evaluates the expression for every event of the table. Rollback is a plain `git revert` of the block.

## Test plan

- [x] New or changed tests (they fail on the previous code): 8 of the 10 new tests fail on the previous `ci.yml` (no `concurrency`); the other 2 guard what must stay true and pass on both.
- [x] Requirements: SwRS-MDOKFSTUDIO-CORE-076 updated (scenario S13), tests marked `@tests_req SwRS-MDOKFSTUDIO-CORE-076#S13`, `just requirements-update` run, `okfreq validate --check-links` passes
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed at 2097059 (includes the security scan and `just release-tests`)
- [x] Review: inspector approved the change at 4ac6ce7 (round 1) and the test fix at 4ac6ce7 plus working tree (round 2), committed as 2097059
- [x] CI green: all checks pass or skipped by design at 2097059 (run 47679635873)
- [ ] On GitHub, a second push while the first run is in progress shows the first head's run `cancelled`: not exercised yet (see Known gaps)

## Known gaps

- Not verified: the real cancellation of a superseded run. The first run (head 4ac6ce7) had already ended when the second head was pushed, so no run shows `cancelled`. The expression and its cancel flag are proved by the tests for every case of the table; the first push to this branch while a run is in progress will show it.
- The re-run limit above is accepted and not guarded.
- The new tests live in `test/build/test_ci_concurrency.py`, not `test_workflows.py`, which is at the size limit.
