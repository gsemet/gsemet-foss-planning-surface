# Watcher-wake checks of the scenario hold on a loaded machine

## Goal

On a loaded machine the `surface-board` unit of `just scenario` fails checks on what a watcher
prints when it wakes, with nothing wrong in the change under test. Each failure costs a gate rerun
of about 30 minutes. Make these checks depend on the event they wait for, not on how fast the
machine is.

The three checks that failed (`forge_hub` in `scenario/run_scenario.py`):

1. "two merges within the quiet give one end with both lines": gates `20261212-174948` (CR-630),
   `20261215-225650` (CR-636) and `20261218-073722` (CR-657);
2. "the watcher wakes on the board's line": `20261218-073722` only;
3. "A's watcher, its batch paused, ends on the board's line, with the restart of its batch":
   `20261218-073722` only.

## Why they fail

**Check 1, proved by a kept transcript** (the CR-630 worktree,
`scenario/results/scenario-20261212-174955-41496.md`). The watcher did end once, with both merge
lines and the right cursor. The check failed on two extra lines between them:
`watch: forge check: CR-101 ... not recorded` and the same for CR-103. They come from the watcher's
net (`forge/watch_net.py`, CR-535), which asks the board for a read when the forge reader's last
read is older than 3 cycles (`STALE_CYCLES` in `forge/lines.py`). In production that is 60 s; under
the scenario's `CHANTIER_FORGE_TEST_TIMES=1:4` it is 3 s, and the first ask may come 4 s after the
watcher's start. A slow `gh` process is enough to pass both. **A longer wait in the check alone
does not fix this**: the watcher was not late, it said more.

**Checks 2 and 3, probable, not proved**: no transcript of `20261218-073722` was found, only the
gate log, which holds the labels. The code has the same exposure. In check 2 the forge reader comes
back from idle, and idle counts as stale. In check 3 the paused batch has no open PR to read, so
its last read can be absent or old, and a net ask that fails adds a `forge check not made` line.

**Three more races on the same path**, read in the code, not seen in a kept transcript:

- the second merge must be read and delivered within 4 s of the first, or the watcher rightly ends
  on the first alone;
- `ended()` stops reading after 2 s with no line, though the thread that reads the process's output
  may still be behind;
- a watcher's start line is waited for 20 s only (`BoardProc.line`).

CR-591 fixed another flake (the seat line and the read of `server.json`), so it did not cover this.

## What changes

Paths under `forge/` are in `skills/chantier/scripts/cli/src/chantier/`.

### 1. The test seam (`forge/times.py`, `forge/lines.py`, `forge/watch_net.py`)

- `CHANTIER_FORGE_TEST_TIMES` takes an optional fourth field, in seconds:
  `<cycle>:<quiet>[:<idle_end>[:<stale>]]`. It is the age past which a forge read is stale.
- One function in `times.py` (for example `stale_s()`) gives that bound: the fourth field when it
  is set, else 3 cycles as today. `stale_at` and `Net.due` both use it in place of their own
  `STALE_CYCLES * cycle_s()`.
- With the variable unset, or with two or three fields, nothing changes: same bound, same lines. A
  bad value is still ignored whole.
- The package docstring (`forge/__init__.py`) and the `FIELDS` comment describe the fourth field.

### 2. The scenario (`scenario/run_scenario.py`)

- **The stale bound.** The watchers of the `surface-board` unit's cases run with a stale bound of
  600 s, longer than any of them lives, so a slow read brings no net line. Their cycle, quiet and
  idle end stay as they are (a watcher on `1:4` passes the default idle end, 7200). The value is
  one named constant, not a literal at each call. No scenario check expects a net line, so no
  coverage is lost; the net's own tests are in `tests/test_watch_foreman.py`.
- **The two merges.** The two watchers of that step (`wa` and the `--for role:griller` one) run
  with a quiet of 20 s, the shipped value, instead of 4 s. The step waits for the first merge's
  journal line, makes the second merge, waits for its journal line, then waits for the end. This
  adds about 16 s to the unit.
- **The end of a watcher.** Each `ended()` helper of the unit waits for the process to exit, then
  for its output to be read to the end, then returns every line. It no longer stops at a 2 s
  silence. One shared helper is the natural form, as the copies are the same.
- **Timeouts.** A wait for something that must happen (a start line, a journal line, a watcher's
  end) is bounded at 120 s or more in these cases, and returns as soon as the event is there.

Kept as they are:

- every check's label and expectation, the exact equalities included: a net line is never filtered
  out of what a check compares;
- the fixed sleeps that prove something does *not* happen (the idle forge reader calls `gh` no
  more, a watcher keeps running): there is no event to wait for;
- the bounds that are themselves the promise under test, such as "within 3 s" for a `project`
  subscription.

### 3. Tests and `scenario/README.md`

- One parametrized test, in `tests/test_watch_foreman.py` beside the net's tests, with no sleep:
  with the fourth field, a read older than 3 cycles but younger than the bound brings no ask, and
  one older than the bound does; with three fields, the ask comes past 3 cycles, as today.
- `scenario/README.md`: the "two of A's merges within the quiet" entry stays true. Add one line
  saying that the unit's watchers run with a long stale bound, and why.

## Decisions

From `02-answers.md`. The user did not grill this CR; the Chief of Staff took the default, to be
reviewed at the PR.

- **D1**: the watcher-wake checks wait on the event with a generous timeout; no assertion is
  weakened or removed. Part 2 applies it. Part 1 is needed for it to work, since check 1 fails on
  extra lines and not on a wait (see the question below).

## Out of scope

- What a user's watcher prints, and when: the net, its 60 s bound, the 20 s quiet, every message.
- The units' time budgets and `--jobs`: a unit over its budget only warns, and fails nothing.
- Speeding up the scenario; flaky cases of other units.

## Evidence

- **The new test** fails on the base and passes at the head (both outputs kept).
- **A slow forge, before and after**, on Windows. In a worktree, add a 5 s sleep to the
  `api graphql` branch of `scenario/fake_gh.py`, uncommitted, and run
  `just scenario --unit surface-board`, once at the base and once at the head. Expected: check 1
  fails at the base with `watch: forge check` lines, and the three checks pass at the head. Other
  checks may fail under this delay: list them, do not fix them here. Then restore the file. If the
  base does not fail this way, say so: the cause above is then not confirmed.
- **Under load**: the whole `just scenario` on Windows (4 units at a time), with
  `surface-board` green.
- **No weakened check**: the diff of `scenario/run_scenario.py` changes no `check(...)` label or
  expected value.
- `just check`, `just eval-dry-run` and the long gate, as `AGENTS.md` asks: the change touches the
  CLI and the scenario, so the pipeline's `just scenario (ubuntu-latest)` job and the local Windows
  `scenario` gate both apply.
- One green run does not prove a timing flake gone. The new test and the slow-forge run are the
  proof.

## Questions for the Chief of Staff

**Q1. May this CR extend the CLI's test-only variable?** D1 speaks of the checks alone, but a
longer wait does not remove the extra lines that failed check 1.

- A (recommended, written above): the fourth field of `CHANTIER_FORGE_TEST_TIMES`. It touches three
  CLI files, changes nothing for users, and keeps every check exact.
- B: leave the CLI alone and drop the `watch: forge check` lines before the comparison. It is
  smaller, but the checks would no longer notice an unexpected net line, which goes against D1's
  "no assertion is weakened".
