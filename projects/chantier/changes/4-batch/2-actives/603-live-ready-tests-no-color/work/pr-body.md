## Summary

Two cases of a `chantier live` colour test failed whenever the shell running the tests set `NO_COLOR`, because the test's console took that setting from the environment.

## Deliverables

The test asks for colour explicitly and sets `NO_COLOR=1` itself, so every run shows it no longer depends on the shell.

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

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `67b6676`: None: the PR's CI is the pre-push gate
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `511b6e3` (reviewed uncommitted, committed unchanged as `67b6676`)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-603.
