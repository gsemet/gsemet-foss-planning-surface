# CR-713 investigation (base 81857c81)

Smallest change: one new `scripts/` shard script + seconds-per-file JSON, `test-shard` recipe, `--shard` in the scenario and dry-run runners, two units split, `ci.yml` matrices + `concurrency`, one guard test file, fix of `test_store_runtime.py`, docs. No CLI `src/` or card change.

open: none

Risks:
- R1 Windows `check` margin at 8 shards is thin
- R2 `test_store_runtime.py` cannot be kept in one process by worksteal: fix the file
- R3 Scenario split: where to cut, and case state not proven independent
- R4 Labels (C3) are only in local transcripts, not in CI logs
- R5 Old names and counts to change
- R6 Traps in the new shard code

## Files and entry points

| file | change |
| --- | --- |
| `.github/workflows/ci.yml` | `check` matrix 4 ubuntu + 8 windows; `scenario` matrix 4; `eval-dry-run-windows` matrix 2; `fail-fast: false`; workflow `concurrency`. 4+8+4+1+2 = 19 jobs. Keep `just tools` retry on check, uv warm-up on both dry-run jobs. First check shard of each OS runs `just lint release-notes`; no shard runs `just check` any more |
| `justfile` | new `test-shard i n`; `eval-dry-run *args` (line 40, passes `{{args}}`); comment above `check` (line ~140) |
| new `scripts/test_shard.py` + `scripts/test_seconds.json` | glob `test_*.py` in `skills/chantier/scripts/cli/tests/` (309 files), weigh, greedy longest-first into n, run pytest on the file paths. `scripts/changed_tests.py` already passes file paths to pytest (`PYTEST` options at its line 38). Keep the JSON out of `tests/` (a non-test file there makes `check-changed` select the whole suite). `ruff` lints `scripts/` (complexity limits) |
| `scenario/run_scenario.py` | `UNITS` line 86 (literal dict), `CASES` near line 14160, `main()` line 14574 (plan from `UNITS`), argparse line 14590. `--shard i/n` filters `plan` by unit, by budget, ties by name |
| `evals/kit/dry_run.py` | `CASES` line 100 (36), `FUNCTIONS` line 2921, `Run.clean()/t3()` line 754, `main()` line 2940. `--shard` mutually exclusive with `--case`; the summary line counts `len(names)` already |
| `skills/chantier/scripts/cli/tests/test_ci_shards.py` (new) | part 5 guards: `ruamel.yaml` on `ci.yml`, text of `justfile`; `conftest.load_script`, `PLUGIN_ROOT` |
| `tests/test_store_runtime.py` | line 196 `seen`, line 270 reads it |
| `AGENTS.md` l.11-19, `CONTRIBUTING.md` l.315-400, `scenario/README.md`, `evals/README.md` l.640 | part 6 |

`pytest-split` stays a dev dependency: `macos.yml` keeps using it.

## Measures read from CI (run 53138521140)

- Windows check: pytest 1359 s + 1709 s = 3068 s of 4-worker wall; /8 = 383 s, plus 30 to 60 s of set-up steps (lint 21 s in shard 1). Ubuntu check: 1292 s /4 = 323 s + ~20 s.
- Scenario units (s): surface-board 747, stack 606, release 391, parallel 321, gates 309, series-deps 266, direct 189, qa-driver 146, gitlab 77, remote-driver 57. Checks sum 1955.
- Windows dry run, 524 s, per case from log timestamps: cases 1-18 = ~263 s, 19-36 = ~266 s + ~85 s to rebuild `clean` (used by `audit-cost-no-uv`, `cost-scorecard`). So 2 contiguous shards give ~4.5 and ~6 min. `clean` alone is ~85 s, `t3code-clean` ~106 s.

## Risks

### R1 Windows `check` margin at 8 shards is thin
Mean estimate ~7.5 min with queue excluded. With the spec's 45 percent run-to-run spread on the pytest part it reaches ~10 min. Balance also depends on weights measured locally, and the `shared_state` templates (`conftest.py` l.82) are rebuilt in every shard. Only one job is spare under 20: a ninth Windows shard is the one lever. Measure before adding it.

### R2 `test_store_runtime.py` cannot be kept in one process by worksteal
`test_every_exemption_matches_a_read` asserts on `seen`, filled by the three parametrized cases of the same process. No `--dist worksteal` setting pins a file to one worker (`xdist_group` needs `loadgroup`), and the recipe must keep `just test`'s options. The spec critic saw 1 failure with `-n 4` (not re-run here). Smallest fix: the last test runs the three `CASES` itself (each under its own `monkeypatch.context()`) and collects the hits locally; same assertions, no test removed. Then C10 takes its second form (file alone, `-n 4 --dist worksteal`). A grep of the tests found no other module-level state that one test fills for another.

### R3 Scenario split: where to cut, and case state not proven independent
Per-case seconds, Windows, local runs of 2026-12-12 (`chantier.worktrees/batch-35-CR-630/scenario/results/`; older than `study_stack`, `night_unblocks`):
- surface-board: remote_board 86-99, forge_hub 234-315 (one case, cannot be cut), restart_board 11, then ten cases totalling ~320-350. Cut after `restart_board` (~360 / ~345). Every case after `remote_board` builds its own `SurfaceWorld`: low risk.
- stack: stack_batch 131-193, start_base_forge 12, base_from_pr 64, stack_waiver 33, ready_words 153, rest ~160 plus the two unmeasured. Cut after `stack_waiver` (~245 / ~320+).
- All stack cases use the unit's one world; `w.reset()` removes only `4-batch` (l.235 of `World`). Branches, origin commits, fake-forge PRs, CR numbers and `OPENED` carry over: C8 is the real proof.
- `--shard` with 12 units in 4 shards is 3 units at once per runner: a shard's wall is its longest unit (~400 s), not its sum.
- Locally `just scenario` may now run both surface halves at once. `board_and_web` (default port 8765 walk) already tolerates a held port; the others take free ports.

### R4 Labels (C3) are only in local transcripts
CI prints one row per unit (checks, seconds) and uploads no transcript. On Ubuntu C3 is shown by counts (1955 at base, 1955 + one per new unit at head). The label-by-label comparison needs local transcripts at base and head: run the base `just scenario` for C7 first, before any edit, and keep its `scenario/results/<stamp>/`. Windows has one check more than Linux.

### R5 Old names and counts to change
- `just scenario (ubuntu-latest)`: `AGENTS.md` l.18.
- "two shards": `justfile` comment, `CONTRIBUTING.md` l.398-399, `ci.yml` comments (`macos.yml` stays).
- Unit counts: `scenario/README.md` l.4 "nine", l.11 "eight on a fake gh"; budgets table l.45-57; 37 coverage bullets name `surface-board` and 13 name `stack`, each to be pointed at the half that runs its case (`test_scenario_coverage.py` only checks the name exists, so a wrong half passes).
- `references/topics/ci-beside-gate*.md` quote `just check (ubuntu-latest)` as an example; the system is still in the new labels and the spec leaves cards unchanged. No CLI code parses job names (grep of `skills/chantier/scripts`).

### R6 Traps in the new shard code
- A test shard with no file must fail or do nothing: pytest with no path runs the whole suite.
- The durations file must ignore gone files and give unlisted ones the average.
- File paths on one command line: ~20 KB for all 309 at n=1, under the Windows 32 K limit.
- Importing `dry_run.py` in a test puts `evals/kit` on `sys.path` and loads modules named `setup`, `audit`; put the split in a side-effect-free function or load with care.
- `concurrency`: group `${{ github.event.pull_request.number || github.run_id }}` with `cancel-in-progress` true only for `pull_request`; `run_id` gives every `main` push its own group.
- PowerShell recipe: C6 must show `--shard 1/2` reaching the script as one argument.

## Questions for the user

None.

## Evidence plan

Kind: CI workflow and runner change. Nothing to see on screen: no screenshot; the evidence is command output and tables in the PR.

| point | before (base) | after (head) | technique |
| --- | --- | --- | --- |
| C1 | the three runs of the spec | three solo runs | `gh run view <id> --json createdAt,jobs`: table per job, queue = `startedAt - createdAt`; check `gh run list` shows nothing else running (`macOS` included) |
| C2 | 5662; `pytest --collect-only -q` | union of the shards' collections | local diff on Windows; on both OS the sum of passed+skipped in the job logs |
| C3, C7 | local `just scenario`: wall, checks, transcripts | same | diff of check labels; CI unit rows |
| C4 | 36 of 36 per OS | 36 (ubuntu); the shards' `ok <case>` lines union | job logs |
| C5 | new tests | pass on shipped files, fail on the three prepared copies | pytest output |
| C6 | - | first shard of each changed job, empty `UV_CACHE_DIR`, workflow order | quoted output (dry run by the CR's Driver) |
| C8 | - | each new unit with `--unit` | output rows |
| C9 | - | cancelled older run and finished newer one | two run links |
| C10 | `pytest test_store_runtime.py -n 4 --dist worksteal` fails | passes, same test ids | output |

Cannot be shown before merge: two `main` runs leaving each other alone (C5 stands for it). Not shown by name: the Ubuntu test identity and check labels (counts only, R4).
