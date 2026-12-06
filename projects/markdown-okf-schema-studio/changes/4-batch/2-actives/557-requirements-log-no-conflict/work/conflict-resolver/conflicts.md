# CR-557 rebase conflicts

Rebase: `git rebase --onto chantier/batch-12/cr-552-make-the-slow-autosave-save-tests-determ c190b7fb`
(new base 0f18d935). Replayed: cd63a13b -> 8df8a884, 776a3678 -> d48bfef6. Messages kept; no old base
commit brought back.

## Hunks

One conflicted hunk, in commit 1; commit 2 applied cleanly (range-diff `=`).

1. `justfile`, recipe `release-tests`, the pytest file list.
   - New base: the list has no `test/build/test_perf_workflows.py` (that file is not on the new base).
   - This change: the old base's list plus `test_requirements_log.py` and `test_check_requirement_ids.py`.
   - Choice: the new base's list plus the two new test files. `test_perf_workflows.py` is left out: it
     belongs to the old base only.
   - BOM: none before, none after.

The other justfile edits of the change (`requirements-lint`, `requirements-update`,
`requirements-ids-check`, `ci-static` and its comment) merged cleanly and are present. The other nine
files of commit 1 have the same added and removed lines (or the same new-file blob) as in cd63a13b.

`just --dry-run release-tests` lists `test/build/test_requirements_log.py` and
`test/build/test_check_requirement_ids.py`, and does not list `test_perf_workflows.py`.

## Fast gate

Command: `just check`, in the worktree, at d48bfef6072da11ba036c9dbc0e1aff94b666d9b.

- First run: FAILED, step `unit`, 6 failures of 6018, all from stale compiled files of the old base in
  `out/test/build/` with no source on this branch (`integrationRunEnd`, `perfKpi`, `reportPaths`):
  - CR-550: a launch whose root process is gone on two polls is lost at once and names its last step
  - CR-550: a root process missing on one poll only is not lost, and a deadline names the step
  - the shipped KPIs are in order and their maximums are the numbers of the requirement
  - with STUDIO_PERF_LAUNCH the launcher's files go under the folder of that perf launch
  - a STUDIO_PERF_LAUNCH other than 1, 2 or 3 is refused: it would build a path
  - the first import of the launcher sets STUDIO_PERF_LAUNCH before the report roots load
- Then removed the ignored build output `out/test` (no tracked file touched) and ran `just check` again:
  exit 0, `check: passed`, all 15 steps passed (release-tests, unit and requirements-lint included),
  total 192.8 s. The worktree is clean afterwards.

Not run: `just ci-static`, `just requirements-ids-check`, `just preflight`; nothing pushed.

# Second rebase: onto origin/main

Rebase: `git rebase --onto origin/main 0f18d935` (origin/main 73b10426d4e2f326a090127a1b3c876823a8a6a8).
Replayed: 8df8a884 -> ad33bec3, d48bfef6 -> dbb0da23, c684cda3 -> cf6b9e62. Messages kept, no merge commit.
`git range-diff 0f18d935..c684cda3 origin/main..HEAD`: commits 2 and 3 are `=`; commit 1 differs only in
the `release-tests` line below.

## Hunks

One conflicted hunk, in commit 1.

1. `justfile`, recipe `release-tests`, the pytest file list.
   - origin/main: the list includes `test/build/test_perf_workflows.py`.
   - This change: the previous base's list plus `test_requirements_log.py` and `test_check_requirement_ids.py`.
   - Choice: origin/main's list, unchanged and in its order, plus the two new test files at the end.
     This supersedes the first rebase's choice to leave `test_perf_workflows.py` out: main now has it.
   - BOM: none before, none after.

List check: compared with origin/main, the list at HEAD adds only `test_check_requirement_ids.py` and
`test_requirements_log.py` and removes nothing; every `test/build/test_*.py` in the worktree is listed.

## Fast gate

Removed the ignored build output `out/test` first, then ran `just check` in the worktree at
cf6b9e6230b0226476adf1da42fcafd1c8e387a8: exit 0, `check: passed`, all 15 steps passed (release-tests,
unit and requirements-lint included), total 411.5 s. The worktree is clean afterwards.

Not run at this head: `just ci-static`, `just requirements-ids-check`, `just preflight`; nothing pushed.
