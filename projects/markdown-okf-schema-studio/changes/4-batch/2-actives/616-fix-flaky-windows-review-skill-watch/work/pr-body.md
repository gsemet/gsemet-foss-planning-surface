## Summary

The Windows test `test_watch_prints_only_the_changed_file` failed now and then (the watcher exited with code 3, "no change", where the test expects 0). Two causes, both fixed:

- The test saved its second file before the watcher had recorded that file's size and time, so the save was never seen.
- The watcher itself had the same gap for a writer: a save that lands after it read a file and before it recorded the file's size and time was not reported until the next save.

## Deliverables

- The review skill's watcher records each file's size and time before it reads the content, so a save made while it starts is reported like any later one.
- The test helper `settle()` now takes the watched files and waits for the state entry of each one; its failure message names the files without entry, and the flaky test shows the exit code and the watcher's output when it fails.
- A new test saves the file right after the watcher's first read; it fails (exit code 3) on the previous watcher and passes now.

## Changes

- `skills/review/scripts/watch.py`: `signature_of()`; `run()` takes the signature before the read and passes it to `Watched`. Options, messages, exit codes and the state folder are unchanged.
- `test/build/test_review_skill.py`: `settle(process, state, files)`, every caller passes its files; the new test `test_watch_reports_a_save_made_while_it_starts`.
- `SwRS-MDOKFSTUDIO-REVIEW-232`: text and description say a save made after the first read is reported; new scenario S7; `requirements/tiers/log.md` entry.
- `CHANGELOG.md`: one `fix:` line.

## Impacts

No visual change. A writer using the review skill no longer misses a save made while the watcher starts.

## Blast radius

Grade: 1. Local to the review skill's watcher and its tests; a plain `git revert` restores the previous behaviour.

## Known gaps

- The exit-3 failure was not reproduced by looping the unchanged test (42 runs under load, none with exit code 3); the cause rests on the forced order (1 s pause after the first state entry gives exit code 3 on the unchanged test).

## Test plan

- [x] New or changed tests (they fail on the previous code): the new test fails with exit code 3 on the previous watcher, at a66db6d
- [x] Requirements: SwRS-MDOKFSTUDIO-REVIEW-232 updated with scenario S7, marker in the test, `just requirements-update`
- [x] Changelog: one `fix:` line under `## Unreleased`
- [x] Local gates at a66db6d: `just check` passes except one unrelated browser test that timed out under parallel load and passed twice alone; `test/build/test_review_skill.py` 64 passed
- [ ] Review
- [ ] CI green

## Internal references

CR-616, batch-15.
