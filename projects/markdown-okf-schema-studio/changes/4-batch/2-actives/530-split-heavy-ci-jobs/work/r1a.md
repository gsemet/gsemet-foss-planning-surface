# CR-530 round 1, Coder A (code, workflow, justfile, tests)

Worktree: batch-11-CR-530. Nothing committed, pushed or rebased. `just preflight` not run (the Driver runs it).

## Commands and results

- `just check` (final run, after the fixes below): pass (exit 0). It includes `just --fmt`, `tsc` compile, min-vscode types, import
  boundaries, file-size limits, unit tests (5616 pass, 0 fail, among them the new runnerArgs, stressPlan and
  mergeIntegrationParts tests), contract tests, and the Python `test/build` tests (411 passed).
- `uv run --no-sync pytest test/build/test_ci_parts.py test/build/test_workflows.py test/build/test_select_e2e_run.py -q`: 177 passed.
- Not run (Windows host, real windows or CI only): `just ci-integration`, `just ci-stress`, the visual, integration, acceptance and
  stress stages, `just preflight`.

Failures met on the way, all mine, all fixed: `part` missing from the `RunnerArgs` integration type (tsc);
`test_workflows.py` over the 1 500-line test limit (1535) so the new workflow and recipe tests moved to
`test/build/test_ci_parts.py` (added to the pytest list of the `check` recipe in the justfile; `test_workflows.py` is now 1479 lines, was 1480);
my launch comparison by object identity in runnerArgs.test.ts; two wrong expectations in my merge-script tests.

## Checklist

1. runnerArgs `--part`: done (`test/shared/runnerArgs.ts`; refuses `--part=`, a duplicate, a value other than 1 or 2, any scope flag and `--acceptance-only`).
2. `integrationLaunches` in trustedParts: done (`test/shared/trustedParts.ts`; part 2 = the second trusted launch, part 1 = the rest, in order).
3. run-tests.ts follows the launch list; manifest gets `part`: done.
4. justfile `ci-integration PART`, `ci-stress SHARD`, `ci-report`: done (bad value exits 2; `ci-report` runs the merge script).
5. stressPlan `STUDIO_STRESS_SHARD`: done (scenarios shared by position parity, never the rounds; the Restricted Mode window is in shard 2).
6. `scripts/merge-integration-parts.mjs`: done (newest attempt of each part, even without a report; single-artifact layout; campaign aligned under a pinned run id; no download changes nothing).
7. ci.yml: done (`integration` matrix `part: [1, 2]`, `stress` matrix `shard: [1, 2]`, job names kept, `report` downloads one folder per artifact).
8. select_e2e_run.py: done (legs `integration (1|2)` and `stress (1|2)`, artifacts `e2e-integration-1|2`; a run made before the split stays selectable).
9. Tests: done. New: `test/build/mergeIntegrationParts.test.ts` (the 7 spec cases plus campaign, revision and no-download cases), 5 tests in `runnerArgs.test.ts`, 5 in `stressPlan.test.ts`,
   `test/build/test_ci_parts.py` (workflow legs, recipes, refusals), legacy and part cases in `test_select_e2e_run.py`.
   All carry `@tests_req SwRS-MDOKFSTUDIO-CORE-076#S12`; `@implements_req SwRS-MDOKFSTUDIO-CORE-076` on `mergeParts` and `integrationLaunches` code.
10. `just check` and the Python workflow tests: done, pass. `just preflight`: not run by design.

## Existing assertions I changed (intent kept)

- `test_workflows.py::test_report_merges_each_stage_from_the_attempt_that_produced_it`: integration is now downloaded like acceptance
  (one folder per artifact, no merge-multiple, into `out/ci-artifacts/integration/`); the merge-multiple and rerun-pattern checks now apply to the two visual parts only.
- `test_workflows.py::test_a_consumed_artifact_is_announced_by_its_job`: the matrix axis is a parameter (`part` for integration, `group` for acceptance).
- `test_select_e2e_run.py`: `GOOD_JOBS` and `ATTEMPT_1` hold the legs and the two part artifacts; the "missing green heavy job" cases name legs.

## Open

- The real two-part CI run (two runners, the merge of two real artifacts, the review step) is only provable on a `heavy=true` dispatch of the branch.
