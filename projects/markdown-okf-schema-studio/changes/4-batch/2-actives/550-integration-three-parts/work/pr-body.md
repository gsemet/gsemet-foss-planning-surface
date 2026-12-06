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

- [x] New or changed tests (they fail on the previous code): `integrationRunEnd.test.ts`, `runnerArgs`, `mergeIntegrationParts`, `test_ci_parts.py`, `test_select_e2e_run.py`
- [x] Requirements: SwRS CORE-076 updated, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed at 531acfe (Windows: static and security stages only)
- [x] Heavy dispatches at 531acfe (`-f heavy=true -f gallery=false`), runs 47689125317, 47689135689, 47689145693: every integration, stress, perf and report job green in all three, no `LAUNCH TIMEOUT`. Legs: part 1 7m43-8m14, part 2 8m23-9m07, part 3 3m28-3m35. Run 47689145693 is red only on `visual` (1), an unrelated reader-scroll test. `report` merges the three parts; `stress (1)`/`(2)` ran "Collect hang diagnostics"; the `integration (2)` log has 99 `passed: real-input/<name>` lines.
- [x] Review
- [x] CI green at 531acfe

## Known gaps

- Run 47689145693 had one red `visual` job (reader scroll timing test), not touched by this change.
- The gallery and site built from three parts are not proven in CI: no heavy dispatch ran with the default `gallery`.
- An earlier head had two red heavy runs from unrelated step timeouts (`preview-editing` relative link fragment; `checkbox-toggle` webview). They are not caused by this change and are not fixed here.
- The reload-campaign hang: the original run's campaign had passed and the runner stayed alive after it, so the fix is an explicit exit after the manifest plus a root-process-gone watchdog; the leaked-download cause is inferred, not reproduced.
- The older single-artifact `e2e-integration` run layout is still accepted by run selection.
