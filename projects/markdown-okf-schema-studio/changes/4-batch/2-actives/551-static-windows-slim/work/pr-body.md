## Summary

The `static-windows` job of a pull request takes about 487 s, against 280 s for the Linux `static` job, because it runs the whole `just ci-static` a second time. Only the steps whose result can depend on the OS need to run on Windows. The others give the same verdict on every OS, so they now run once, in the Linux job.

## Deliverables

| Where | Command | Steps |
|---|---|---|
| CI `static` (Linux) | `just ci-static` | all, as today |
| CI `static-windows` | `just ci-static windows` | all but `requirements-lint`, `audit`, `requirements-report` |
| local `just preflight` | `just ci-static` | all, as today |

`just ci-static anything-else` is refused (`ci-static: unknown scope ...`, exit 1, nothing run).

## Changes

- `justfile`: `ci-static SCOPE=""`. The `windows` scope runs `check` without `requirements-lint`, then `sphinx-check`. The step list stays in the `check` recipe only.
- `scripts/run-steps.sh`: `STUDIO_STEPS_SKIP` leaves named steps out of a run.
- `.github/workflows/ci.yml`: `static-windows` runs `just ci-static windows`.
- Docs (`docs/how-we-test.md`, `CONTRIBUTING.md`, `AGENTS.md`) say which job runs what.
- Tests: workflow job commands, the two adapted recipe-header tests, and a behavioural test of both scopes with stubbed steps.

Why these steps are OS-independent: okfreq reads UTF-8 and writes project-relative POSIX paths; `npm audit` reads `package-lock.json`. `sphinx-check` stays, because the shipped Sphinx extension handles drive paths.

## Impacts

No product change. The `static-windows` check keeps its name. On the first CI run (head 7078fc6) `static-windows` took 6 min 30 s, against 487 s before; `static` took 6 min 47 s (280 s before, runner noise on a changed visual stage).

## Blast radius

Grade: 2. CI tooling only; a plain revert restores the previous behaviour. A step wrongly moved off Windows would hide a Windows-only failure.

## Test plan

- [x] New or changed tests (7 fail on the previous justfile and `ci.yml`, all pass at 7078fc6)
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just release-tests` (548 passed), `just ci-static windows` passed, `just ci-static unknown` refused
- [x] Review: inspector approved rounds 1 and 2; verified at 7078fc6
- [x] CI green at 7078fc6 (`gh pr checks 614`)

## Known gaps

- The Windows run of the Sphinx contract test never loads the source-origins map (backslashes in JSON); a separate change.
- `timeout-minutes: 20` of `static-windows` is left as is.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
