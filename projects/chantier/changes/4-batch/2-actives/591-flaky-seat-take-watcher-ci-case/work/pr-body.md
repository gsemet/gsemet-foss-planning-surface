## Summary

Two checks of the `surface-board` scenario (the end-to-end test of the web board's server) failed now and then with nothing wrong in the change under test. One of them also showed a user-visible defect: when another session takes the seat (the right to steer the project), the old session's watcher (the process that waits for events) could print `watch: forge check not made: ...` just before saying the seat had moved.

## Deliverables

The watcher no longer prints that line when the failed check is explained by the seat having moved. The session that lost the seat gets the seat line alone.

```mermaid
sequenceDiagram
    participant S as Another session
    participant B as Board server
    participant W as Old watcher
    S->>B: takes the seat (seat.json changes)
    B->>B: sees the move, stops
    W->>B: forge check (prs.get)
    B--xW: no answer
    W->>W: reads the seat: moved, drops "forge check not made"
    W->>W: ends with the seat line
```

The scenario now reads the server's record file (`server.json`) the way the CLI itself does, retrying a read that collides with a rewrite on Windows.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 1. One line of watcher output is withheld in one case, and the rest is test code. A revert restores both.

## Autonomous decisions

- The Foreman's watcher (the watcher of the session that runs a batch) keeps the line: it never ends on a seat move, so the failure still matters to it.
- A `forge check not made` line held from an earlier check, made while the seat was still this session's, is still printed.
- In the scenario's remote-board unit, every read of `server.json` uses the retrying read, not only the one that checks the kept key: the others had the same defect.

## Known gaps

- No test case covers the Foreman's watcher keeping the line.
- One green run does not prove a timing failure gone: the proof is the new test and a read/rewrite probe run on Windows.

<details>
<summary>Details</summary>

## Changes

- `hub/watch.py`: one helper around the watcher's server check drops the `not made` line when the seat, read after the failure, is another session's; the module docstring says so.
- `scenario/run_scenario.py`: the reads of `server.json` go through `chantier.core.files.read_text`. No check's text or expectation changes.
- `test_watch_stream.py`: one parametrized test, five cases, no sleep.
- `scenario/README.md`: the test is named in its coverage entry.

## Human decisions

- Fix the watcher itself, rather than only loosening the scenario check.

## Impacts

A session that loses the seat no longer reads a forge-check failure it can do nothing about. No visual change.

## Test plan

- [ ] New or changed tests (they fail on the previous code): the five cases of `test_a_net_ask_that_fails_once_the_seat_moved_holds_no_line`
- [x] Local gates at `57ef230`: `just check` (3870 passed, 39 skipped) and `just eval-dry-run` (35 of 35) pass
- [ ] Evidence: before and after
- [x] Review: approved at `57ef230` (carried from `21224b9`)
- [ ] Verified
- [ ] CI green

## Internal references

CR-591 flaky-seat-take-watcher-ci-case. Also covers the inbox item flaky-surface-entry-server-json-read.

</details>
