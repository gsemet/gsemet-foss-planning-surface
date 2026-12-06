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

No product change. The `static-windows` check keeps its name. Its duration should drop; the figures are measured by the first CI run.

## Blast radius

Grade: 2. CI tooling only; a plain revert restores the previous behaviour. A step wrongly moved off Windows would hide a Windows-only failure.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just release-tests` (548 passed), `just ci-static windows` passed, `just ci-static unknown` refused
- [ ] Review
- [ ] CI green

## Known gaps

- CI duration figures come from the first CI run.
- The Windows run of the Sphinx contract test never loads the source-origins map (backslashes in JSON); a separate change.
- `timeout-minutes: 20` of `static-windows` is left as is.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
