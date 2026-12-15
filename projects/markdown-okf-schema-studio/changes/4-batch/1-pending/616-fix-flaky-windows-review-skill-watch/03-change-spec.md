# Fix the flaky Windows test of the review skill watch

## Goal

`test/build/test_review_skill.py::test_watch_prints_only_the_changed_file` passes on every Windows run, still proves what it proves today, and stays in the Windows job (`static-windows`, `just ci-static windows`). A red Windows job then means a real problem.

If the proof shows that the same gap hits a writer who uses the review skill, the watcher is fixed too: a save that lands while the watcher starts is reported like any other.

## What is known

Four failure logs were read: two local Windows runs (CR-591 and CR-593, `just check` under parallel load) and two CI runs of `static-windows` (49019669827 and 49042206537). All four show the same failure: the watcher exits with code 3 ("no change") where the test expects 0. It never saw the save.

**Probable cause, read in the code and not reproduced yet:** the test saves the second file before the watcher is ready for it.

1. `run()` in `skills/review/scripts/watch.py` first reads the content of every file. Then, file by file, it creates a `Watched` (which records the file's size and time) and writes the file's state entry.
2. The test helper `settle()` returns as soon as the state folder holds anything. With `[doc, other]`, that is the entry of `doc`, or its temporary file.
3. The test then saves `other`. If the watcher has not created the `Watched` of `other` yet, it records the size and time of the *new* file beside the *old* content.
4. `poll()` reads a file again only when its size or time moves. It never does, so the watcher times out with code 3.

This fits a failure that shows under load and only in this test. The other tests that call `settle()` watch one file, whose size and time are recorded before its entry is written. `test_watch_stream_prints_nothing_for_a_touch_or_a_reverted_change` watches two files but already waits for the entry of the second.

**The same gap for a writer, also to be proved:** a save that lands after the watcher has read a file and before it records the file's size and time is not reported until the next save of that file, or until a restart without `--fresh`. One watched file is enough.

Nothing in the logs or the code points to a path or line-ending difference: the watcher prints the path it was given, and the test writes bytes.

## What changes

### 1. Prove the cause first

Before any fix, on Windows:

- **Loop:** run the unchanged test under parallel load until it fails, and keep the log. If it has not failed after 500 runs, say so and rely on the next step.
- **Forced order:** in a throwaway copy of `watch.py`, pause 1 s after the first state entry is written, and run the unchanged test against it. The probable cause predicts exit code 3 every time.
- **Writer's case:** in a second throwaway copy, pause 1 s between the read of the files and the creation of the first `Watched`. Watch one file, with no test helper, and save it once during the pause. Exit code 3 means that the gap hits a writer. Exit code 0 with the change printed means that the watcher is right.

Name the cause, and the result of the writer's case, in the round's notes and in the pull request. If the proof contradicts the probable cause, drop it, find the real one, and report before changing the test in another way.

### 2. Make the test wait for the right condition

This change is made whatever the writer's case shows. In `test/build/test_review_skill.py`:

- `settle()` takes the watched files and returns only when the state entry of **each** one exists (`state_of(state, path)`). An entry is written after the watcher has recorded the file's size and time, so a later save is always seen.
- Every caller of `settle()` passes its files, so a future test with several files cannot repeat the race.
- When `settle()` gives up, its message names the files that have no entry. When the flaky test fails, its message shows the exit code and the watcher's output.
- The assertions keep their intent: exit code 0, `changed: <other>` printed, `doc` not mentioned.

If the proof shows that a path or a line ending plays a part, normalise it in the comparison. Otherwise add no normalisation.

### 3. Fix the watcher, only if the writer's case fails

If the writer's case ends with exit code 3, do the following, in this order. If it shows that the watcher is right, skip this section: `watch.py` and the requirement stay untouched.

1. **A failing test first**, in `test/build/test_review_skill.py`. It loads the shipped `watch.py` in the test's process and wraps its `read_text` so that the watched file is saved with other content right after its first read. It then calls `run()` with short timings. It expects exit code 0, `changed: <path>` and the diff. It uses no pause and no load, so it fails every time on the unfixed watcher (exit code 3). It carries `@tests_req SwRS-MDOKFSTUDIO-REVIEW-232#S7`.
2. **The fix**, in `skills/review/scripts/watch.py`: `run()` records each file's size and time **before** it reads the content, and gives them to `Watched`. `poll()` already works in that order. A save that lands in between then moves the size or time, and the next poll reads the file again. Options, messages, exit codes and the state folder do not change; a missing file still gives `watch: cannot read <path>: <reason>` and exit code 2.
3. **The requirement**, SwRS-MDOKFSTUDIO-REVIEW-232:
   - The normative text and the `description` say that a save made after the watcher has read the file at its start is reported like any later one.
   - A new scenario S7 (boundary), "A save made while the watcher starts is reported", goes in the body and in `scenarios:`.
   - Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

A save made before the watcher's first read is not part of this: with `--fresh`, or on a first run, it belongs to the starting content, as today.

### 4. CHANGELOG

Under `## Unreleased` in `CHANGELOG.md`:

- Watcher fixed: one `fix:` line, in the writer's terms (the review skill no longer misses a save made while its watcher starts). It also mentions the test.
- Watcher untouched: one `Test-only:` line.

## Decisions

- The cause is reproduced by looping the test on Windows, and named, before anything is changed.
- The fix waits on a condition, not on a delay, and normalises paths and line endings where they matter.
- The test stays in the Windows job. It is not skipped, and not retried to hide the failure.
- The watcher is also fixed if the proof shows that the same gap hits a real user, with a failing test first, the update of SwRS-MDOKFSTUDIO-REVIEW-232 and a `fix` line in the CHANGELOG. If the proof shows that only the test is wrong, the watcher stays untouched.
- It is done when the test passes 200 times in a row on Windows alone, 200 times in a row under load, and in two green `static-windows` runs.

## Out of scope

- Longer timeouts or delays (`FAST`, `SLOW`), added sleeps, retries, and skip or xfail marks.
- The CI workflow and the `justfile`.
- Other flaky tests.
- Any other change to `watch.py` than the one in section 3.

## Evidence

1. The log of the reproduction, with the number of runs it took, the result of the forced order on the unchanged test, and the result of the writer's case.
2. The fixed test passes 20 times out of 20 against the throwaway copy of the forced order. That copy comes from the unfixed watcher, so this proves the test's own fix.
3. If the watcher is fixed: the log of the new test failing on the unfixed `watch.py`, then passing on the fixed one; and the writer's case, replayed with the same pause in a copy of the fixed `watch.py`, now reports the save. If it is not fixed: the diff does not touch `watch.py`.
4. On Windows, against the shipped `watch.py` at the head under test: 200 passes in a row of the fixed test alone, then 200 in a row under parallel load. One failure restarts the count after a new diagnosis.
5. The whole of `test/build/test_review_skill.py` passes on Windows.
6. `static-windows` is green at the pull request's head in two separate runs, and its log shows no skipped test in this file.
7. `just preflight` passes.

The throwaway copies and the loop are not committed.
