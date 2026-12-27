# Remote status scenario check: flake already fixed on main by CR-682

## Goal

The scenario's check "a remote `status` prints what `status --profile local` prints, less the
`watch:` line" (unit `surface-board`, case `remote_cli`) must not fail because a planning sync runs
between its two reads, and must still prove what it proves today.

## Finding: the requested fix is on main

The request was filed on 2026-12-25 at 10:42, when CR-682's Driver did not plan to fix the check
itself. CR-682 then fixed it in its round 3, the same day: commit `f9cd5534`, "test(scenario):
steady the status compare and the parallel gate order", an ancestor of `origin/main` (read at
`2bcd9780`).

- `scenario/run_scenario.py`, `remote_cli`: `steady()` replaces the number in `N paths changed` and
  `N min ago` on both sides, then compares. These are the two figures the request names.
- `scenario/README.md`, the remote commands bullet (CR-458): says these figures are left out of the
  comparison.

Cause, from CR-682's diagnosis: the planning sync stores its path count once per 30 s cycle, and
`status` prints the stored count. On a slow run a cycle falls between the two reads.

## What changes

Nothing in the repository: no code, test or documentation change, and no PR.

## Decisions

- "Fix it tonight in batch-37", in the running batch: the fix is already in batch-37, through CR-682.
- "Make the named check or test reliable without weakening what it proves": met by `f9cd5534`. Only
  the two numbers are masked. The rest of each line, the number of lines and their order are still
  compared, and the exit code and `watch:` line conditions are kept.

## Out of scope

- The other `surface-board` and `gates` failures of CR-695's red long gate (a board slow to start, a
  batch lock held over 30 s): other causes, described in CR-695's diagnosis.
- The other inbox item on a flaky Windows test (the default port held).

## Evidence

- **C1**: the fix is on main: `git merge-base --is-ancestor f9cd5534 origin/main` exits 0.
  Seen on 2026-12-27.
- **C2**: the check passes when a sync cycle falls between the two reads. CR-682's
  `work/debugger/repro_remote_status.py <checkout> --cycle` forces that cycle and runs the
  checkout's own `remote_cli`. Seen on 2026-12-27 at `2bcd9780`, on Windows, without `--fixed`: the
  count went from 9 to 10 between the reads, 12 passed, 0 failed. On the base before the fix
  (`819fd0a`) the same command gave 11 passed, 1 failed.
- **C3**: the check holds in a loaded run: in CR-695's red long gate of 2026-12-26 (9 of 10 units
  over budget), `surface-board` failed on other checks and this one passed
  (`work/debugger/red-run/surface-board-github.md`).

## Questions for the Chief of Staff

1. Close this item as already done by CR-682 (`f9cd5534`), rather than add it to batch-37? As
   ordered, a Driver would have nothing to change. If the check failed again after `f9cd5534`, that
   run's output is needed: it would be another cause, and this specification would be rewritten.
