## Summary

When the surface's writer could not publish, `chantier sync`, `chantier status` and `chantier preflight` still printed `writer: synced, pushed 09:07` for as long as the failure lasted, while changes stayed unpublished. An exception that left a writer cycle outside its git steps (a project folder git could not read, an `OSError` while committing) never changed the writer's reported state, so a batch could start with a writer that published nothing. A failing writer is now reported as failing: since when, how many cycles, the last error; and `preflight` fails on it.

## Deliverables

The writer's line, before and after, for the same failure (an exception raised while building the project list):

| | `writer:` line |
|---|---|
| before | `writer: synced, pushed 09:07` (and `preflight` P13 `ok`) |
| after | `writer: blocked (git-error) since 09:10, 38 cycles: <last error>; for the Chief of Staff: <way out>` (and P13 `FAIL`, `preflight FAILED: start nothing`) |

```mermaid
flowchart TD
    A[Writer cycle] -->|raises before the reads| B[note_error: step kept]
    A -->|raises after the reads| B
    B -->|step below 4| C[blocked git-error at once]
    B -->|step 4 and above| D[pending, then blocked at the 2nd cycle]
    C --> E[failure: step, text, since, cycles]
    D --> E
    E --> F[lines.state_line: since, cycles, last error]
    F --> G[sync / status / seat / preflight P13]
    H[a cycle completes its git steps] --> I[failure cleared, sync-resumed told]
```

Choices:

- An exception before the changes are read blocks the writer at once (it cannot say what is pending); one after the reads waits a second cycle, like any failed git step.
- `failure` gains `since`, the first failing cycle of the episode, kept across cycles and across the `syncing` steps between them; only a cycle that completes its git steps ends the episode.
- P13 fails (not warns) for a blocked or stopped writer; `offline`, `conflict` and no writer stay warnings.

## Blast radius

**1**: local to the writer's failure reporting and to one preflight check; no change to what the writer commits or pushes, to the journal's line types or to `STATUS.json`. A plain `git revert` restores the old behaviour.

Grade: 1

## Autonomous decisions

- The writer's cycle code is split: the failure bookkeeping (`_remember_failure`, `_block_git_error`, the constants) moved to a new `writer/failing.py` mixin, because `cycle.py` would otherwise pass the repository's 400-line limit for code files.
- The new cycle tests live in a new `test_writer_failing.py` for the same reason.
- `Repo._external` reads `--show-toplevel` through `core.git.run` to get git's standard error; the common-dir read stays on the cached `git()` call.
- `_preconditions` no longer resets the "told" mark when a precondition episode ends, so a failure episode that a blocking precondition interrupts still ends with one `sync-resumed@1`.

## Known gaps

- The cause of the 2026-11-27 failure (git answering nothing for a folder inside a repository, in a board process started three days earlier) is not proved. Tried: a `GIT_DIR` that points to a missing folder, a dubious-ownership refusal and a broken git configuration each reproduce the refusal's text; none was shown to be what the old process had. The refusal now carries git's own message, so the next occurrence says why.
- A writer that is alive but hung (a git call that never returns) is not detected: its last-cycle time goes stale with the state unchanged.
- A cycle that raises before any good cycle of the process has no project to tell: no journal line is written, only the `writer:` line and P13 show the failure.
- The forge hub's stale read of that morning is a separate change.
- The conflict-branch cycle between two failures has no test of its own (the early-return precondition case is tested).

<details>
<summary>Details</summary>

## Changes

- `writer/cycle.py`, `writer/failing.py` (new): `Writer.note_error` keeps the step the exception came from; below step 4 the entry is `blocked (git-error)` at once, from step 4 it runs the failed-git-step path; `failure` holds `since`.
- `writer/lines.py`: the `blocked` line for `git-error` and `path-too-long` prints since when, the cycle count and the last error when `failure` holds them; other reasons unchanged.
- `commands/preflight.py`: P13 is a `FAIL` for `blocked` and `stopped`.
- `core/repo.py`: the "not inside a git repository (the surface)" refusal appends `: git said: <git's error>`; condition, exception type and the start of the text are unchanged.
- `skills/chantier/references/topics/writer.md`, `docs/planning-modes.md`: say what P13 and the line now do.
- Tests: `test_writer_failing.py` (new), `test_writer_lines.py`, `test_writer_commands.py`.

## Impacts

`sync`, `status`, `seat` and `preflight` print the failing writer's line with since when, the cycle count and the last error; `preflight` reports not ok while the writer is blocked or stopped.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_writer_failing.py` (new), `test_writer_lines.py`, `test_writer_commands.py`
- [x] Local gates at `2b67758`: `just check` pass (2992 passed, 19 skipped), `just eval-dry-run` pass (26 of 26)
- [x] Evidence: before at `5776b30` (the writer tests fail there: 20 failed), after at `2b67758` (53 passed); the refusal's message with git's own error reproduced in a throwaway folder
- [x] Review: approved at `5776b30` (carried over the commit as `2b67758`; the diff is the reviewed one)
- [x] Verified at `2b67758`
- [x] CI green at `2b67758`: `just check` on ubuntu, macos and windows, `just eval-dry-run` and `just scenario` pass

## Internal references

CR-528 writer-failing-reported-as-synced

</details>
