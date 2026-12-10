# Make the board Griller's moved-folder test independent of timing

## Goal

The test `test_a_folder_moved_by_another_session_ends_the_turn_and_leaves_no_stray_folder`
(`skills/chantier/scripts/cli/tests/test_board_griller.py`) failed on windows-latest in CI run
48160927054 (attempt 1, job 147812904285, PR #587, CR-586) and passed on re-run. The owner asks to
find the cause of that flaky case and fix it (flaky-griller-Q1: « Oui, batch-35 »).

## The cause

The failure, read from the job's log of attempt 1, is the test's first assertion:

```
assert (w.tmp / "confirm").is_file()  # the old path was made again before the cleanup
AssertionError: assert False
```

The stand-in host (`tests/griller_standin.py`, `_move`) does, in order: `move_item(...)` (moves
`1-inbox/idea` to `2-backlog/P1/idea`), `folder.mkdir()` at the old path, writes `stray.md` there,
then writes the `confirm` file. Meanwhile the engine (`src/chantier/board/griller.py`, `_drive`)
looks at the CR's path every `MOVE_CHECK_S`, which the test sets to 0.4 s, through
`griller_files.has_moved`: the first look that finds the path gone only sets `gone`, and the next
look stops the turn (`end_tree`) when the path is still gone, or when it was made again holding
none of the turn's starting files (empty, or `stray.md` alone). So the stand-in has at most one
check interval, from the first look after the rename, to finish the rest of `move_item` (its
`clear_mark`, `write_dashboard` and the release of `changes_lock`, all after the rename),
`mkdir`, `stray.md` and `confirm`; a look that falls after `mkdir` and before `confirm` stops it at
once. On a slow Windows runner that tail outlasts the window: the stand-in is killed before it
writes `confirm`. The engine behaves as specified (the turn ends `failed` with the moved line, and
the cleanup runs); the defect is the test's race with the check's timing, not the product.

The cause is read from the code and the log; no local run reproduced the flake.

## What changes

One area, the test; no product code changes.

- `tests/test_board_griller.py`, the moved-folder test: the engine's move check judges only once
  the stand-in has finished its writes. The test wraps `griller_files.has_moved` (patched with
  `monkeypatch` on the module the engine calls, `chantier.board.griller_files`, which
  `griller.py` imports as `files`) so that, until the stand-in's `confirm` file exists, it returns
  `False` without calling the real function; once `confirm` exists, every call goes to the real
  `has_moved`, unchanged. The real check, the stop, `_settle`'s message and `clean` are still what
  the test proves; only the moment the first judgement is made stops depending on the runner's
  speed.
- The test's assertions stay as they are (the `confirm` file, the `failed` state and its
  `idea is now in 2-backlog/P1` text, no folder at the old path, `request.md` at the new path,
  `wrote == ["02-answers.md"]`, one `board@1` line ending `; cut` that wakes).
- `tests/griller_standin.py`: unchanged, but for its docstring if the Coder finds that it then
  misstates the `[move]` case.
- The other cases of the file are left alone: the stop and time-limit case already waits on the
  stand-in's `pids` file before it acts; the others do not use the move check.

## Decisions of the grill (02-answers.md)

| Answer | Decision | Where it lands |
|---|---|---|
| flaky-griller-Q1 | Find the cause of the flaky case on windows-latest and fix it, in batch-35; no spec critic, the tests prove it. | The cause; What changes; Evidence |

## Out of scope

- Any change to the engine's move detection (`has_moved`, `MOVE_CHECK_S` = 1.0 s, the
  two-look rule for a gone path) or to `move_item`.
- Raising the test's `MOVE_CHECK_S` or adding sleeps or retries in the test or the stand-in: they
  narrow the race, they do not remove it.
- Other flaky tests, and the CI workflow.

## Evidence

1. The race is shown, then gone: a temporary `time.sleep(1.0)` placed in
   `griller_standin._move` between `move_item(...)` and `folder.mkdir()` makes the moved-folder case
   fail on any system before the change (the `confirm` assertion) and pass after it. The sleep is
   removed before the round ends and is not committed; the Coder reports both runs' outputs.
2. With that temporary sleep still in place, the case is run 20 times in a row on Windows
   (`pytest skills/chantier/scripts/cli/tests/test_board_griller.py -k moved` in a loop) with no
   failure; without it, the case's run time stays within 0.5 s of its time before the change.
3. `just check-changed <base>` passes, and the PR's `just check` jobs pass on ubuntu, macOS and
   Windows at the PR's head.

## Questions for the Chief of Staff

None.
