## Summary

The heavy `integration` job was slow and flaky: `integration (1)` took about 621 s, and the first trusted launch (about 440 s) once went past its 900 s deadline. This splits the job into three parts that run side by side, gives the `stress` test step its own timeout and hang dump, makes the integration and acceptance runners exit once their run is over, and logs one line per real-input scenario.

## Deliverables

| Leg | Runs |
|---|---|
| `integration (1)` | first trusted launch |
| `integration (2)` | second trusted launch (real-input scenarios) |
| `integration (3)` (new) | scroll sync, Restricted Mode, standalone file, reverse migration, reload campaign |

Real-input log lines: `passed: real-input/<name> (<ms> ms)` or `failed: real-input/<name>: <message>`.

## Changes

- `integrationLaunches` and `--part 3`; `just ci-integration [1|2|3]` (any other value exits 2).
- `ci.yml`: matrix `[1, 2, 3]`; `stress` test step `timeout-minutes: 25`, then `just ci-hang-dump` (`if: always()`), then the upload.
- Report and site: `merge-integration-parts.mjs` merges three parts; `select_e2e_run.py` refuses a run made before the split (two integration artifacts, no third) and a run without a green `integration (3)`.
- Runners: after the manifest is written, both the integration runner and the acceptance runner log unusual leftover handles and exit explicitly. The launch watchdog fails a launch whose root process is gone (one-poll grace). The reload campaign records its current step, and every timeout or failure line names it. No threshold is raised.
- Docs, CI rules, `CONTRIBUTING.md`, SwRS CORE-076 and the requirements log.

## Impacts

CI only. No visual change. Pages builds the site through its fallback until a three-part run exists on `main`.

## Blast radius

Grade: 3. The CI workflow, both test runners and the report's run selection change. A revert restores the previous workflow and selection. After the merge, the selection refuses two-part runs, so the site uses the fallback until a three-part run exists.

## Autonomous decisions

- The `stress` test step is limited to 25 minutes inside the job's 30; the integration job and step limits are unchanged.
- Runs made before the three-part split are refused, and the site is then built through the fallback.
- The older single-artifact `e2e-integration` layout is still accepted: removing it is outside this change.
- The hang fix is an explicit exit after the manifest, a watchdog for a vanished VS Code process and a named campaign step, because the investigated run's campaign had passed and only the runner stayed alive.
- No cache for the VS Code download was added: it is outside this change.
- Proof that the launch timeout is gone is three heavy runs at the head with every integration leg green and no `LAUNCH TIMEOUT` line. A run red in another job still counts for that question.
- No heavy run with the default `gallery` was made on the branch: the first heavy run on `main` after the merge is to prove the gallery and site.

## Test plan

- [x] New or changed tests at 0210e91: split and merge unit tests 36/36, `test_ci_parts.py`, `test_workflows.py` and `test_select_e2e_run.py` 199 passed (`integrationRunEnd.test.ts` covers modules new here)
- [x] Requirements at 0210e91: SwRS CORE-076 updated, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates at 0210e91: `just preflight` passed (on Windows it runs the static and security stages only): 6013 unit tests passed, 8 skipped, 0 failed; 585 release tests passed
- [x] Three heavy runs at 0210e91 (`-f heavy=true -f gallery=false`): no `LAUNCH TIMEOUT`; in each, `report` merged the three parts, both `stress` legs hold the post-step hang dump, and `integration (2)` logged 99 passed and 0 failed real-input lines

| Run | Result | `integration` (1) / (2) / (3) | Part 1 trusted launch |
|---|---|---|---|
| 47707692107 | green | 7m58 / 8m09 / 3m24 | 421 s |
| 47708793838 | green | 7m56 / 9m25 / 3m28 | 410 s |
| 47708805986 | red: `acceptance (trust-security)` | 7m51 / 8m49 / 3m57 | 422 s |

- [x] Review: approved at 0210e91 (carried from 4dc0835)
- [x] CI green at 0210e91 (pull request checks)

## Known gaps

- Run 47708805986 failed `acceptance (trust-security)` (`trust-001-s1-restricted-edit`: "the file does not hold the edit"). The assertion fired before the new exit could run; its cause, and whether it also happens on `main`, are not known. It is not fixed here.
- Heavy runs on earlier heads of this branch also failed in `preview-editing`, `checkbox-toggle`, `stock-coexistence`, a `visual` key-scroll timing test and one `static-windows` job with no message. Their causes were not investigated.
- The gallery and site built from three parts are not proven in CI.
- The reload-campaign hang: the cause (a process left by an aborted VS Code download) is inferred from the original run, not reproduced.
- The older single-artifact `e2e-integration` run layout is still accepted by run selection.
