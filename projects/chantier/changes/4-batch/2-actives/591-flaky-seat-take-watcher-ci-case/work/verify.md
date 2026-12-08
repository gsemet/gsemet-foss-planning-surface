# CR-591 verification

Head: 57ef230d661f05a8f93a0013dcab2a160de4648a

Base: `99d463ebf37c3118f08e0aebf7eef09e6cbe1448` (origin/main). PR 592. Windows. Every claim below
was judged at 57ef230; nothing is carried from an earlier judgment. Outputs are in
`verifier/evidence/` (pairs listed in `before-after.md`). `git status --short` was empty and
`git rev-parse HEAD` was the head before and after the runs.

## 1. The new test fails on the base's watcher and passes at the head: proved (57ef230)

Test: `skills/chantier/scripts/cli/tests/test_watch_stream.py::test_a_net_ask_that_fails_once_the_seat_moved_holds_no_line`.

- Before: the head's test file over the base's `src` (`import-base.txt`: the imported `watch.py` is
  the base's, no `_ask`). `python -m pytest -p no:cacheprovider -q --tb=line <test>` gave
  `5 failed in 0.51s`, exit 1, each on an extra `watch: forge check not made: ...` line
  (`test-base.txt`).
- After: `python -m pytest -p no:cacheprovider -v <test>` gave `5 passed in 0.52s`, exit 0
  (`test-head.txt`).

## 2. The watcher drops the line only as spec part 1 says: proved (57ef230)

Reading: `hub/watch.py`, `_ask` reads `seat_moved` after `Net.ask` and, only with a `failed` line,
a watcher that is not the Foreman's and a moved seat, puts back the line held before the ask. The
three asks (`_wake`, `tell`, the `IDLE` end of `lines`) go through it; `grep -rn 'net\.ask' hub/`
finds only the one inside `_ask`. `net.held` (the merge lines) is not touched. `watch_net.py`,
`watch_lines.py` and the 10 s clocks are not in the diff. The module docstring says when the line
is dropped.

Run: `probe_ask.py`, 13 cases at the head and on the base (13 passed each;
`probe-ask-head.txt`, `probe-ask-base.txt`). `forge check` lines at the `IDLE` end:

| Case | base | head |
| --- | --- | --- |
| own seat; no seat file; unreadable seat; session keyed `none` (refused ask) | not made kept | not made kept |
| Foreman's watcher, seat another's (refused; no recorded server) | not made kept | not made kept |
| moved: refused; timeout; no live recorded server; server refused | not made | none |
| moved: merge found | merge | merge |
| moved: merge and a link no connector reads | merge, not made | merge |
| own seat: merge and a link no connector reads | merge, not made | merge, not made |

A line held from an ask made before the move: the test of claim 1, cases `[False-True-False]` and
`[True-True-False]`, passed (only `refused 1` is told). The end through the lost link
(`[False-False-True]`) passed: seat line alone, exit code 0.

Note, not a failure: with the seat moved, the `not made` line of a link that no connector reads is
dropped too, although the server answered. It is a `forge check not made` line, read by a session
that lost the seat; the merge lines of that answer are told.

## 3. `surface_entry` misses no server PID; the base's helper misses some: proved (57ef230)

The Coder's `evidence/probe_surface_entry.py`, judged before use: it imports `surface_entry` from
each `run_scenario.py` by path (no copy of the function), rewrites `server.json` in a second
process through chantier's own `hub.state.modify`, keeps the `server` entry in the file throughout,
works only in the scratch folder it is given, and prints the writer's exit code. The base's misses
show the rewrites overlapped the reads. Used as it is.

`python probe_surface_entry.py <scratch>/probe head=<worktree run_scenario.py> base=<base run_scenario.py>`
(`probe-surface-entry.txt`):

```text
platform win32, 20 s of reads against one writer process
writer exit code: 0
head surface_entry: 57861 reads with the server PID, 0 missed
base surface_entry: 57420 reads with the server PID, 441 missed
```

## 4. The `surface-board` unit is green at the head: proved (57ef230)

`python scenario/run_scenario.py --unit surface-board` (`scenario-surface-board.txt`):
`surface-board (github): 395/395 checks, 609.5 s`, status `ok`, exit 0. Its transcript marks both
formerly flaky cases `[x]`: "another session's `seat take` ends A's watcher with the seat line" and
"one process serves the surface: ...". One green run does not prove the flakes gone: claims 1 and 3
are that proof.

## 5. No check's text or expectation changed in the scenario: proved (57ef230)

`python scenario_ast.py <base run_scenario.py> scenario/run_scenario.py` (`scenario-ast.txt`):

```text
check() calls: base 1294, head 1294
check texts identical, in order: True
plain server.json reads rewritten in base: 13; left in head: 0
syntax trees identical once the reads are normalised: True
```

So the only code changes are how `server.json` is read (the reads of spec part 2 and the others in
`remote_board`), the `read_text` imports and `surface_entry`'s docstring. The reads of section 16e
go through `surface_entry`.

## 6. The PR description (as posted, head 57ef230): no false claim found

`gh pr view 592 --json body,headRefOid,baseRefName`: head 57ef230, base `main`; the body matches
the diff (4 files). Watcher and scenario claims: claims 2 and 5. Foreman's watcher keeps the line
and an earlier line is kept: claim 2. "Human decisions": `02-answers.md`, Q1 "Corriger le watcher".
Gates: `work/just-check.log` line 71 `3870 passed, 39 skipped`; `work/eval-dry-run.log`
`dry run: 35 of 35 cases as expected`; the Driver's notes `before first push at 57ef230: ... pass`
(`chantier log CR-591`); not repeated, as the brief says. Review box: note
`r1 approved ..., committed as 21224b96`, and `git range-diff 21224b96~1..21224b96 57ef230d~1..57ef230d`
shows `=`. No `STALE` mark. The unchecked boxes (tests, evidence, verified, CI) are the Driver's to
fill; claims 1 and 3 are the before and after for them. Rendering was not looked at in a browser.

## Not judged here

The long gate is the pipeline's job. `gh pr view 592 --json statusCheckRollup` at the head, as seen
at the end of this pass: `just scenario (ubuntu-latest)`, `just check (ubuntu-latest)` and
`just eval-dry-run (ubuntu-latest)` success; `just check` on macOS and Windows still running.

## Housekeeping

The detached base worktree was removed (`git worktree list` names none under this CR). The one
background task (the scenario run) completed with exit code 0; nothing of mine is left running.
My evidence is under `work/verifier/evidence/` (the card's place), not the CR folder's `evidence/`.

VERIFIED
