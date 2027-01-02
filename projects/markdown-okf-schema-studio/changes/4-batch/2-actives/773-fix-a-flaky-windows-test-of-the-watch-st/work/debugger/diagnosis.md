# CR-773 diagnosis
Cause: a fault of the test. `wait_for_state` (test/build/test_review_skill.py:529) opens the state entry
while the watcher's `os.replace` has renamed it but not yet closed its handle: Windows sharing violation
(winerror 32), seen by Python as `PermissionError` errno 13. Its size check does not prevent this.
Fix there. The shipped watch.py is not at fault for this failure, but has a related Windows weakness.
Not proved: original run cannot be replayed (Original failure); watcher killed by the test's poll never
seen in the suite (Second flake); comment.py same weakness by reading only (Shipped script).

## Reproduction

`<wt>` is the worktree, run from this folder. Output: `../../evidence/773-proof.txt`.

- Deterministic: `uv run --no-project --python 3.12 --with pytest python repro_window.py <wt>`
  holds the rename handle open and calls the real `wait_for_state`: same errno, same line 529.
- Real `write_atomic` of watch.py raced against the test's check: `uv run --no-project --python 3.12 python hammer.py <wt> 15`
- Fix direction and the other polls: `... python hammer_others.py <wt> 15`
- Script behaviour: `... python script_weaknesses.py <wt>`

## Original failure

CR-759 archive, `work/just-check.log`: line 595 `wait_for_state` -> line 529 `entry.read_bytes()` ->
`PermissionError: [Errno 13]` on `state/<hash>`. So `stat()` had already given the new size (17) and the
open then failed. That is what the reproduction does. That run itself cannot be replayed, so another holder
of the file (antivirus) is not excluded by the log, only unnecessary.

## Second flake, same helper

Even `entry.stat()` on an existing entry can make the watcher's `os.replace` fail (winerror 5); the watcher
then dies with an unread traceback and the test would end after 20 s on "the state entry does not hold".
Race, 15 s each: no reader 0 writer errors; stat only 1944 of 16960 writes; the test's check 5815 of 17560.
`stat()` also raised `FileNotFoundError` transiently (591 of 456605). The comment at line 528 is incomplete.
Retrying in the test only (mode `retry`) does not stop the writer errors: a retry alone is not enough.

## Place to fix

`wait_for_state`, test/build/test_review_skill.py:523-532. Two parts:

1. Take the size from the directory listing (`os.scandir(state)`, match `entry.name`, `DirEntry.stat()`),
   which opens no handle on the entry: 0 errors on both sides over 190986 polls.
2. Once the size matches, read inside `contextlib.suppress(OSError)` and poll again: the watcher may not
   have closed its handle yet. Its replace is done by then, so the read cannot stop it.

Limit: this holds while old and new content differ in size (true for both callers: 16 then 17 bytes).
With equal sizes the read could open the old entry and stop the watcher. Keep that in the comment.

## Other tests of the file

- Same weakness (both use `wait_for_state`): `test_watch_stream_reports_each_change_against_the_last_report`
  (line 544) and `test_watch_stream_killed_after_a_report_loses_nothing` (line 595). Fixing the helper fixes both.
- Not affected: `settle` and the loop of `..._prints_nothing_for_a_touch_or_a_reverted_change` poll only for the
  entry's first creation, with no replace of an existing file; `..._deleted_file_then_its_new_content` polls
  `exists()` across an unlink (0 errors, 398148 polls). The other state reads happen after the process ended.

## Shipped script (skills/review/scripts), not this failure

- watch.py `write_atomic` (line 59) does not retry `os.replace`: any holder of the entry (a second watcher on the
  same file, possibly an antivirus; neither observed) makes it exit with a traceback, not a documented exit code.
- watch.py `read_state` (line 69) takes any `OSError` as "no state": one busy read at start overwrites the
  baseline and the change saved between two waits is never reported (shown by script_weaknesses.py).
- comment.py `write_atomic` (line 370) replaces the user's Markdown file the same way (by reading only).

Hardening these changes shipped content and is beyond "fix a flaky test": a follow-up item, the steering
session's call. A retry in `write_atomic` would also cover the second flake, but the test-side fix does too.

## Checks run

`pytest test/build/test_review_skill.py -k watch` on Python 3.12: 24 passed. `just check` not run.
Worktree unchanged.
