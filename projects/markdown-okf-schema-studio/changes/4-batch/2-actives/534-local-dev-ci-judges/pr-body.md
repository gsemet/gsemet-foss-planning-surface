<!-- Title: ci: run the independent steps of just check at the same time -->

## Summary

`just check` ran its fifteen steps one after another and stopped at the first failure, so a
contributor waited several minutes to learn about one problem and then again for the next. Its
independent steps now run at the same time, each step reports its result and time on one line, a
failing step's log is printed whole, and one run lists every failure. The Python release tests run
with pytest-xdist.

This pull request is in progress: it holds the parallel `just check`. The visual jobs of CI running
only when a pull request touches what they read, and the guideline text, follow in the next push.

## Deliverables

What `just check` prints now (one line per step as it finishes, then a summary):

```text
check: format passed (0.3 s)
check: release-notes-check passed (1.2 s)
check: check-settings passed (2.1 s)
...
check: unit passed (201.1 s)
check: summary
  ...
check: passed
```

How the steps are ordered:

```mermaid
flowchart LR
  format --> compile
  format --> others["release-tests, requirements-lint, check-min-vscode,<br/>check-boundaries, check-limits, check-exports,<br/>check-markers, check-settings, clip-kit-test,<br/>release-notes-check"]
  compile --> unit
  compile --> contracts
  compile --> security
```

## Changes

- `scripts/run-steps.sh`: the runner. Each step runs as `just <step>` with its output in
  `out/reports/check/<step>.log`; no step stops the others; a step whose prerequisite failed is
  reported `not run`; an interrupt stops the process tree of every step the runner started, by the
  process ids it recorded (never by name).
- `justfile`: `check` calls the runner (`format` alone first; `unit`, `contracts` and `security`
  start as soon as `compile` passes); `release-tests` runs `uv run --no-sync ... pytest -n auto`
  after a probe that tells you to run `just dev` when pytest-xdist is missing.
- `pyproject.toml`, `uv.lock`: `pytest-xdist` (and its dependency `execnet`) in the `docs` group.
- `test/build/test_check_runner.py`: tests of the runner with stub steps and guards of the recipe.
- `test/build/test_workflows.py`: the test that `check` includes the release-notes step read the old
  dependency line of `check`; it now reads the steps of the new recipe. The intent is unchanged.
- `SwRS-MDOKFSTUDIO-CORE-099` (proposed) describes the behaviour; AGENTS.md, CONTRIBUTING.md and
  `docs/how-we-test.md` follow it.

## Impacts

Developers get one run that reports every failing step. No visual change.

## Blast radius

Grade: **2**. `check` is the local and CI static gate; a bug in the runner would hide a failing step.
The runner's exit code is the failed steps' count, tests cover it, and `git revert` restores the
previous recipe.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green

## Internal references

Specification: `03-change-spec.md` of the change request (section 1).
