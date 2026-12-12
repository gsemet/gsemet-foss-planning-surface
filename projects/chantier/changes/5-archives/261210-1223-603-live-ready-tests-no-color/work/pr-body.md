## Summary

Two cases of a `chantier live` colour test failed whenever the shell running the tests set `NO_COLOR`, because the test's console took that setting from the environment.

## Deliverables

The test asks for colour explicitly and sets `NO_COLOR=1` itself, so every run shows it no longer depends on the shell.

With `NO_COLOR=1`: 2 failures in the test file at `511b6e3`, 40 passed at `67b6676`, and the whole suite passed at `67b6676` (4057 passed, 39 skipped).

## Blast radius

One test file changes; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The test is fixed, not the live view: honouring the user's `NO_COLOR` is the expected behaviour of a terminal client.

<details>
<summary>Details</summary>

## Changes

`skills/chantier/scripts/cli/tests/test_live_ready.py`: `_interactive` passes `no_color=False` to its rich `Console`, and the colour test sets `NO_COLOR=1` with `monkeypatch`. No new test; same parametrization.

## Impacts

Developers whose shell sets `NO_COLOR` get a passing run. Nothing changes for users: `chantier live` still honours `NO_COLOR`.

## Test plan

- [x] New or changed tests (they fail on the previous code, with `NO_COLOR=1`, at `511b6e3`)
- [x] Local gates at `67b6676`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `511b6e3`, after at `67b6676`
- [x] Review: approved at `511b6e3` (reviewed uncommitted, committed unchanged as `67b6676`)
- [x] Verified at `67b6676`
- [x] CI green at `67b6676`

</details>

## Internal references

CR-603.
