## Summary

Stacked on #612 (itself stacked on #616): until they merge, the diff against `main` also shows their commits. This pull request's own commits are `5ecb8d85` and `85c757fc`; review those two, and merge it after #616 and #612.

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

## Autonomous decisions

- The `stress` test step is limited to 25 minutes inside the job's 30; the integration job and step limits are unchanged.
- Runs made before the three-part split are refused, and the site is then built through the fallback.
- The older single-artifact `e2e-integration` layout is still accepted: removing it is outside this change.
- The hang fix is an explicit exit after the manifest, a watchdog for a vanished VS Code process and a named campaign step, because the investigated run's campaign had passed and only the runner stayed alive.
- No cache for the VS Code download was added: it is outside this change.
- No heavy run with the default `gallery` was made on the branch: the first heavy run on `main` after the merge is to prove the gallery and site.

## Test plan

- [x] New or changed tests (they fail on the previous code): `integrationRunEnd.test.ts`, `runnerArgs`, `mergeIntegrationParts`, `test_ci_parts.py`, `test_select_e2e_run.py`
- [x] Requirements: SwRS CORE-076 updated, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed at 85c757f (Windows: static and security stages only)
- [x] Heavy dispatch at 85c757f (`-f heavy=true -f gallery=false`), run 47703676643: integration legs green (7m48, 8m25, 3m22), no `LAUNCH TIMEOUT`, part 1's trusted launch 422 s (under the 900 s deadline). `report` merged the three parts; `stress (1)`/`(2)` ran "Collect hang diagnostics" and hold the post-step dump; the `integration (2)` log has 99 `passed: real-input/<name>` lines; `perf` green. The run is red on `visual` alone.
- [x] Repeated heavy runs, on the same two commits before the last rebase (head 4dc0835), runs 47692771922, 47692781064, 47692790566: every integration leg green, no `LAUNCH TIMEOUT`, trusted launch 423-424 s. Run 47692790566 ended red on `static-windows` alone.
- [x] Review: approved at 4dc0835, carried over clean rebases with identical commits
- [x] CI green at 85c757f (pull request checks)

## Known gaps

- The heavy dispatch at the current head is red on one `visual` test (a key-scroll timing assertion), not touched by this change; that job passes in the pull request checks.
- The three repeated heavy runs were made before the last rebase; one heavy run was made at the current head.
- The gallery and site built from three parts are not proven in CI: no heavy dispatch ran with the default `gallery`.
- Other heavy runs on earlier heads were red on unrelated step failures (`preview-editing`, `checkbox-toggle`, `stock-coexistence`, one `static-windows` job with no message), not fixed here.
- The reload-campaign hang: the original run's campaign had passed and the runner stayed alive after it, so the fix is an explicit exit after the manifest plus a root-process-gone watchdog; the leaked-download cause is inferred, not reproduced.
- The older single-artifact `e2e-integration` run layout is still accepted by run selection.
