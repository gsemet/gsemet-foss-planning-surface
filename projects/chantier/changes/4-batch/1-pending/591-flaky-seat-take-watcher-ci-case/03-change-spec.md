# Stop two timing flakes in the surface-board scenario

## Goal

Two cases of the `surface-board` scenario unit fail now and then with nothing wrong in the change
under test, so a red long gate or a red CI run costs a rerun. Make both stable:

1. "another session's `seat take` ends A's watcher with the seat line" (ubuntu CI, run
   47238733412, and several local Windows gates);
2. "one process serves the surface: ..." (local Windows gate).

This CR also covers the inbox item `flaky-surface-entry-server-json-read` (flake 2).

## Why they fail

Proof: `changes/5-archives/261204-0702-579-start-drivers-with-less-host-text-on-t3/`,
`evidence/debugger-surface-board-flakes.md` and `work/debugger/` (`diagnosis.md`,
`probe_server_json_read.py`).

1. After another session's `seat take`, both the board (`board/seats.py`) and the watcher
   (`hub/watch.py`) look at the seat every `SEAT_CHECK_S` = 10 s, out of phase. When the board
   stops first, the watcher's net (`hub/watch_net.py`, `Net.ask`) can ask the stopped board before
   its own next seat look. It holds `watch: forge check not made: ...`, and `Watch.lines` prints it
   before the seat line. The check wants the seat line alone. The user sees the same noise.
2. `surface_entry` (`scenario/run_scenario.py`) reads `server.json` with a plain `read_text` and
   takes any `OSError` as `{}`. On Windows, a read during an `os.replace` of the file raises
   `PermissionError`. chantier's own readers retry (`core/files.py`, `retry`, `read_text`); this
   helper does not.

## What changes

### 1. The watcher (`hub/watch.py`, or `hub/watch_net.py`), pending Q1

When a net ask fails and, read just after that failure, the seat is another session's
(`watch_reads.seat_moved`), the watcher drops that `forge check not made` line.

- It applies to every place the watcher asks the net (`_wake`, `tell`, the `IDLE` end of `lines`),
  so one helper around `Net.ask` is the natural form.
- A streaming watcher therefore prints no block made only of that line.
- The watcher then ends as today, on its next seat look or on its lost link
  (`watch_seat.seat_rule`): the same seat line, the same exit code 0.
- Why this order is enough: the board stops for a seat move only after `seat.json` has changed,
  so a seat read made after the failed ask sees the move.
- Kept as today: the line while the seat is still this session's (a real "board unreachable" or
  forge failure); a `not made` line held from an ask made before the seat moved; the
  `watch: forge check: ... merged` lines; the Foreman's watcher, which never ends on the seat.
- No new message, refusal or card rule. `references/topics/watcher-lines.md` stays true. Update the
  module docstring of `watch_net.py` or `watch.py` to say when the line is dropped.

The scenario check itself keeps its exact expectation (the seat line alone).

### 2. The scenario (`scenario/run_scenario.py`)

- `surface_entry` reads `server.json` through `chantier.core.files.read_text` (the Windows retry),
  and still gives `{}` for a missing or unreadable file.
- The other reads of the same file that have the same defect use the same reading:
  `record()` inside `forge_hub`, the read in `SurfaceWorld.writer_up` (which on a failed read
  would write over the file), and the key check of the `surface-board` unit that reads
  `server.json` directly.
- No check's text or expectation changes.

### 3. Tests (`skills/chantier/scripts/cli/tests/`)

One parametrized test with `watch_fakes.FakeBoard`, no sleep, in `test_watch_events.py` or
`test_watch_stream.py`. The board's `prs` raises `ConnectionRefusedError` after the seat has moved
and before the watcher's next seat look:

- plain watcher: it ends on the seat, and its lines are the seat line alone;
- streaming watcher: no block is told for the failed ask, and the end is the seat line alone;
- seat not moved: the `forge check not made` line is still told.

Cover the end reached through the lost link (`seat_rule`) too if the fake can reach it cheaply.
Add the test to the matching coverage entry of `scenario/README.md` if that file's form asks for it.

## Decisions from the answers

- The filed request is the scope (`02-answers.md`, 2026-12-08); implementation detail is the
  agents'.
- Guide, do not constrain: this CR adds no refusal and no card rule.
- It covers `changes/1-inbox/flaky-surface-entry-server-json-read`.

## Out of scope

- The two 10 s clocks (`SEAT_CHECK_S`), the board's stop rule, the net's timing and wording.
- Any change to `core/files.py` or to how chantier writes `server.json`.
- Other flaky cases, and other plain reads in the scenario that are not of `server.json`.
- Closing or moving the inbox item (the Chief of Staff's).

## Evidence

- The new test fails on the base and passes at the head (both outputs kept).
- Flake 2, on Windows: a probe like CR-579's `probe_server_json_read.py` (one process rewriting
  `server.json`, one reading) that calls `surface_entry` imported from
  `scenario/run_scenario.py` at the head under test, not a copy: no missed `server` PID in 20 s.
  The base's helper misses some.
- `just check`; `just eval-dry-run` (a change under the CLI's `src/`).
- The `surface-board` unit green locally
  (`run_scenario.py --unit surface-board`), then the long gate as `AGENTS.md` says: the pipeline's
  `just scenario (ubuntu-latest)` job at the PR's head, and the local `scenario` gate where the
  batch's mode asks it of this CR.
- One green run does not prove a timing flake gone: the new test and the probe are the proof.

## Open questions

**Q1. May the watcher's output change, or only the test?**

- A (recommended, written above): the watcher drops the `forge check not made` line caused by the
  seat having moved. The session that lost the seat can do nothing with it, and the debugger
  judged this the better fix.
- B: the watcher is unchanged, and the scenario check accepts `forge check not made` lines before
  the seat line. Smaller, but the user still reads the noise, and parts 1 and 3 above are replaced
  by that one change to the check.
