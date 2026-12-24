# Verification of CR-662

Result: VERIFIED
Head: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b
Failed: none
UNVERIFIED: claim 8, the whole `just scenario` on Windows with `surface-board` green (not run; the stack's top CR owes it)

Base of every before: 312e962ae20e305a9d48601b5ddefb156d367c37 (origin/main). Files are in `verifier/evidence/`.

## 1. The new test fails on the base and passes at the head

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. Run here because the CR adds what this check covers.

`pytest skills/chantier/scripts/cli/tests/test_watch_foreman.py -k hubs_read_is_stale`

- Base sources with the head's test file (one import pointed at `chantier.forge.lines`): `4 failed, 10 passed`.
  The failures are `in 4th` and `past 4th`, stream and plain: the base asks at 60 s where the fourth
  field says 600 s (no ask) or 90 s (`net-test-base.log`).
- Head: `14 passed, 28 deselected` (`net-test-head.log`). `3 fields` passes on both sides, as "today".

## 2. A slow forge, before and after

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. A 5 s sleep in the `api graphql` branch of
`scenario/fake_gh.py`, uncommitted, on one detached worktree, base then head.
`just scenario --unit surface-board --verbose`.

- Base: `399/413 checks, 1179.0 s`, FAIL (`slow-base.txt`).
  - "two merges within the quiet give one end with both lines" fails with `watch: forge check` lines.
  - "the watcher wakes on the board's line" fails the same way.
  - "A's watcher, its batch paused, ends on the board's line, ..." PASSED at the base. This run does
    not confirm its cause, which the specification already calls probable, not proved.
- Head: `413/413 checks, 1370.5 s`, exit 0; no line names `watch: forge check` (`slow-head.txt`).
  The three named checks pass. The unit's over-budget line (780 s) is a warning only.
- The other checks failed at the base, all passing at the head: "A's watcher ends with the `forge saw
  merged` line and its cursor"; "a ready PR's failing checks end the watcher ..."; "observed again, the
  forge reader read ..."; "its first block ..."; "a second merge gives a second block ..."; "paused with
  a PR open, the watcher runs on ..."; "the forge reader reads the paused batch's open PR ..."; "another
  session's `seat take` ends the streaming watcher ..."; "on its batch's merge ..."; "a `blocked`
  message wakes it ..."; "paused with one PR open merged on the forge ..."; "a record naming another
  Foreman ...". Full labels in `slow-base.txt`.
- Another worktree's whole `just scenario` was running when each of the two runs started.

## 3. No check weakened

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. Every `check(...)` call of `scenario/run_scenario.py`
parsed at base and head (`check-calls.txt`): `base 1344, head 1344`, `labels identical, in order: True`.
Five conditions differ, each only by the timeout of an `until(...)` dropping to the 120 s default
(from 45, 10, 60, 45, 60). No expected value and no detail changes. None of the five labels states a
time in seconds.

## 4. The test seam

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. `forge/times.py` run at base and head on 15 values of
`CHANTIER_FORGE_TEST_TIMES` (`test-seam.txt`): unset, empty, two and three fields, and every bad value
give the same cycle, quiet, idle end and stale bound. Only the four-field values differ: the base
ignores them whole, the head takes the fourth as the stale bound. A fourth field of 0, -1 or `x` is
ignored whole. `git diff origin/main...HEAD`: `stale_at` and `Net.due` both call `times.stale_s()`;
`STALE_CYCLES` moved to `times.py` and no reference to `lines.STALE_CYCLES` is left (Grep). The package
docstring and the `FIELDS` comment describe the field.

## 5. The scenario's changes

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. Diff read, and `timeouts.txt`.

- One constant `WATCH_STALE_S = 600`, used through `watch_times()`. Every `watch` process of the unit
  gets it; the two literals `"1:4"` left are on `board --forge-always`, not on a watcher.
- The two-merges watchers run with `quiet=20`; the step waits for journal line 2, merges, waits for line 3.
- One shared `ended()`: process exit, reader thread joined, queue drained; the three copies and the
  2 s silence are gone. It still drops only `state:` lines.
- Start line, journal and end waits default to `EVENT_WAIT_S = 120`. The waits that stay short expect
  nothing (`line(0.5)`, `line(2)`, `line(4)`, `line(12)`). Some board-only waits of 10 to 30 s in other
  cases of the unit are unchanged; they are not among the waits the specification lists.

## 6. Tests and README

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. The parametrized net test gains the cases of claim 1,
on a fake clock, with no sleep. `scenario/README.md` adds the line on the 600 s stale bound under the
two-merges entry, which stays.

## 7. The forge's checks at the head

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. `gh pr view 707` gives that head; `gh pr checks 707`:
8 of 8 pass: `just check` ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2; `just eval-dry-run` ubuntu and
windows; `just scenario (ubuntu-latest)` (8m38s).

## 8. Under load: the whole `just scenario` on Windows. UNVERIFIED

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. Not run here (the brief). The local gate at this head,
log `work/gates/20261224-001104.log`, first line `gate CR-662 branch
chantier/batch-37/cr-662-watcher-wake-checks-of-the-scenario-hold head 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b`,
ended `result: FAIL just scenario (exit 1)`: all seven units listed timed out with 0/0 checks,
`surface-board` among them. So it shows neither a pass nor a failed check. `handoff CR-662` records
that it was not rerun: in this stack only the top CR owes the local run. The `surface-board` unit alone,
under the 5 s delay, is green (claim 2); that is not the whole run.
