## Summary

The heavy `integration` job was slow and flaky: `integration (1)` took about 621 s, and the first trusted launch (about 440 s) once went past its 900 s deadline. This splits the job into three parts that run side by side, gives the `stress` test step its own timeout and hang dump, makes the integration runner exit once its run is over, and logs one line per real-input scenario.

## Deliverables

| Leg | Runs |
|---|---|
| `integration (1)` | first trusted launch |
| `integration (2)` | second trusted launch (real-input scenarios) |
| `integration (3)` (new) | scroll sync, Restricted Mode, standalone file, reverse migration, reload campaign |

Real-input log lines: `passed: real-input/<name> (<ms> ms)` or `failed: real-input/<name>: <message>`.

## Changes

- `integrationLaunches` and `--part 3`; `just ci-integration [1|2|3]` (any other value exits 2).
- `ci.yml`: matrix `[1, 2, 3]`; `stress` test step `timeout-minutes: 25` then `just ci-hang-dump` (`if: always()`) then the upload.
- Report and site: `merge-integration-parts.mjs` merges three parts; `select_e2e_run.py` refuses a run made before the split (two integration artifacts, no third) and a run without a green `integration (3)`.
- Runner: after the manifest is written it logs unusual leftover handles and exits; the launch watchdog fails a launch whose root process is gone (one-poll grace); the reload campaign records its current step and every timeout or failure line names it. No threshold is raised.
- Docs, CI rules, `CONTRIBUTING.md`, SwRS CORE-076 and the requirements log.

## Impacts

CI only. No visual change. Pages builds the site through its fallback until a three-part run exists on `main`.

## Blast radius

Grade: 3. CI workflow and report selection change; rolling back is a revert, but runs made in between are refused by the site selection.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, `just requirements-update`
- [ ] Changelog: No user-facing change
- [ ] Local gates: `just check`, `just requirements-lint`, `just preflight` (Windows: static and security stages)
- [ ] Review
- [ ] CI green
