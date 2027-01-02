# Cut a pull request's CI wait to 10 minutes or less

## Goal

A pull request on chantier waits 21 to 35 minutes for CI. After this CR it waits 10 minutes or
less, because the tests, the scenario and the Windows eval dry run are spread over more machines.
Every test, check and case that runs today still runs, on the same systems. Before and after times
are given.

This CR changes the workflow, the recipes and the runners they call. Making the slow tests
themselves faster is the other CR, `speed-up-slow-tests`. Neither waits for the other.

## Today, measured

Three successful runs of the `CI` workflow (`.github/workflows/ci.yml`), minutes:seconds per job,
set-up steps included:

| job | 53138521140 (81857c81) | 53134989630 (826a0a20) | 53125291061 (a PR) |
| --- | ---: | ---: | ---: |
| just check (windows-latest, 2/2) | 29:06 | 25:48 | 20:16 |
| just check (windows-latest, 1/2) | 23:44 | 16:27 | 21:48 |
| just check (ubuntu-latest) | 21:48 | 21:23 | 17:53 |
| just scenario (ubuntu-latest) | 13:48 | 10:42 | 10:29 |
| just eval-dry-run (windows-latest) | 9:14 | 11:57 | 11:39 |
| just eval-dry-run (ubuntu-latest) | 3:20 | 4:39 | 3:14 |
| **whole run, creation to last job** | **32:51** | **26:21** | **21:52** |

What the logs of these runs show:

- **Tests.** Ubuntu: 5587 passed and 75 skipped in 1277 s. Windows: 2809 passed and 22 skipped in
  1351 s, then 2814 passed and 17 skipped in 1705 s. Both systems run the same number of tests,
  5662. The two Windows halves are equal in number, not in time: pytest-split has no recorded
  durations.
- **Scenario.** One unit is one serial process, so the longest unit sets the floor whatever the
  number of machines. In seconds, over the three runs: `surface-board` 747, 630, 617; `stack` 606,
  446, 456; `release` 391, 289, 295; `parallel` 321, 233, 227; every other unit 309 or less.
- **Windows dry run.** 36 cases in one serial process, 524 s in the first run. In the two other
  runs this job alone goes over 10 minutes, so it is split too.
- **Same work, different speed.** The same job takes up to 45 percent longer from one run to
  another. The shards need a margin under 10 minutes.
- **Queue.** In the first run the jobs started 2 to 6 minutes after the run's creation; in the
  third, within 20 seconds.

`main`'s branch protection names no required status check, so jobs can be renamed.

## What changes

### 1. The tests, in shards of whole files

- A new recipe in the `justfile` runs one shard of the test suite: `just test-shard <i> <n>`, with
  the options of `just test` (`-n auto --dist worksteal`).
- **A test file is never cut between two shards.** `test_store_runtime.py` needs it: its last test
  checks what the earlier tests of the file recorded. Today one file can be cut, at the single
  boundary; more shards with the same pytest-split command would give more boundaries.
- The files are shared out by their measured time, from a small committed file of seconds per test
  file. A test file it does not list still runs, with an average weight, so a new test file needs
  no edit. An entry whose file is gone is ignored.
- `just test` and `just check` keep their meaning: the whole suite, locally.

### 2. The scenario, in shards of units

- `scenario/run_scenario.py` gets `--shard <i>/<n>`: it runs the units of that shard only, shared
  out from `UNITS` by budget. The list is computed, never written in the workflow, so a new unit
  always runs. `just scenario --shard 1/4` works, since the recipe passes its arguments on.
- `surface-board` and `stack` are each split into two units or more, cut between two cases, the
  cases kept in their order, so that no unit is longer than about 400 s on the CI runner.
  **This needs the user's word: question 1.** Cases that lean on an earlier case of their unit stay
  with it; each new unit is run alone to prove it.
- No case and no check is removed. Each new unit gets its budget in `UNITS`, by the rule in
  `scenario/README.md`, and the coverage bullets name the unit that now runs the case
  (`test_scenario_coverage.py` checks that the names exist).
- `just scenario` with no argument still runs every unit: it is the long gate in `chantier.yaml`,
  which does not change.

### 3. The Windows eval dry run, in shards of cases

- `evals/kit/dry_run.py` gets `--shard <i>/<n>`: a contiguous part of `CASES`, in order. The
  staged runs several cases share (`run.clean()`, `run.t3()`) are built in each shard that needs
  them. `--shard` and `--case` together are refused.
- The `eval-dry-run` recipe passes its arguments on, as `scenario` does. With none, all 36 cases
  run.
- On Ubuntu the job stays whole: it takes 3 to 5 minutes.

### 4. The workflow, `.github/workflows/ci.yml`

Starting numbers of shards. The Coder corrects them from the measures, to the fewest that hold the
target:

| job | today | start | estimate, from the first run above |
| --- | ---: | ---: | --- |
| just check (ubuntu-latest, i/n) | 1 | 4 | 5 to 6 min |
| just check (windows-latest, i/n) | 2 | 8 | 7 to 8 min |
| just scenario (ubuntu-latest, i/n) | 1 | 4 | 6 to 7 min |
| just eval-dry-run (ubuntu-latest) | 1 | 1 | 3 to 5 min |
| just eval-dry-run (windows-latest, i/n) | 1 | 2 | 6 to 8 min |

- On each system, the first `check` shard also runs `just lint release-notes`, as Windows does
  today.
- Each job keeps its system's name in its label, `fail-fast: false`, the retried `just tools` and
  the uv cache warm-up where it has them today; a job that gets a matrix here is also
  `fail-fast: false`.
- One run keeps to 20 jobs or fewer. From general knowledge, not checked for this account: GitHub's
  free plan runs 20 jobs at once. Above that, a run would queue behind itself.

### 5. A guard against a lost shard

A missing line in a matrix would drop tests with a green CI. New tests, in
`skills/chantier/scripts/cli/tests/`, check that:

- for the tests, the units and the cases, the shards 1 to n put together give the whole list, each
  item once, for several values of n;
- in the shipped `ci.yml`, each sharded job lists every shard from 1 to n, with the same n in its
  command and its label.

### 6. The rules and docs that name the jobs

- `AGENTS.md`: the long gate is the pipeline's `just scenario` jobs on Ubuntu, every shard green at
  the PR's head; the bullet on the jobs that stand in for the pre-push gate says that the dry run
  has shards too.
- `CONTRIBUTING.md`, "Daily work": the new recipe, and the sentence listing what CI runs.
- `scenario/README.md`: `--shard`, how CI runs the units, the units and budgets table, the coverage
  bullets.
- `evals/README.md`: the `dry_run.py` row gets `--shard`. "Changing the kit" quotes the Ubuntu job,
  whose name does not change.
- `justfile`: the comment above `check`, which says that Windows and macOS run it in two shards.

## The user's decisions

- **ci-Q1, target:** a pull request waits 10 minutes or less for CI; more machines for the tests
  and the scenario, then faster slow tests. This CR is the first half.
- **ci-Q2, tests:** tests may be rewritten (shared setup, fewer subprocesses) with the same checks:
  no test or assertion removed, coverage compared before and after. The rewriting belongs to
  `speed-up-slow-tests`. Here, the comparison is the list of tests, checks and cases that ran.
- **ci-Q3, budget:** no cap. The repository is public, so more jobs cost no money.
- **ci-Q4, autonomy:** extra rounds (Opus escalation) and fixes of flaky tests met on the way need
  no question; each such decision is noted in the report. The merge stays apart: the Chief of Staff
  asks the user. No release.

## Out of scope

- Making a test, a scenario case or a dry-run case faster (`speed-up-slow-tests`). When that CR
  lands, the seconds per test file are measured again by whichever of the two lands second.
- `.github/workflows/macos.yml`: it holds no pull request. It keeps its two shards and its command.
- Paid or larger runners, and running fewer tests on a pull request.
- A version change or a release, and any other backlog item.

## Evidence

Systems:

| system | tests | scenario | eval dry run |
| --- | --- | --- | --- |
| Ubuntu (CI) | sharded: C1, C2 | sharded: C1, C3 | whole: C1, C4 |
| Windows (CI) | sharded: C1, C2 | not run in CI, as today | sharded: C1, C4 |
| Windows (local) | C6 | whole, the long gate: C7 | C6 |
| macOS (after the merge) | unchanged, two shards | not run, as today | not run, as today |

- **C1**: three full CI runs at the PR's final head, each with no other CI run going on, take 10
  minutes or less from the run's start to the end of its last job. The PR gives a before and after
  table per job, with the queue time apart. A run over 10 minutes is reported with its cause, not
  left out.
- **C2**: on Ubuntu and on Windows, the tests collected by all the shards together are exactly those
  of an unsharded collection at the same head, each once. Against the base (5662 tests at 81857c81),
  the only difference is the tests this CR adds. Passed and skipped counts are given per system.
- **C3**: the scenario's shards together run every case and every check label of the base (1955
  checks on Ubuntu in run 53138521140), all passing. A new unit adds only its own end-of-unit check
  that nothing was written outside the planning folder.
- **C4**: the dry run reports 36 cases as expected on Ubuntu, and 36 on Windows over its shards,
  each case once.
- **C5**: the guard tests of part 5 pass on the shipped `ci.yml`, and fail on a prepared copy with
  one shard line removed (a case the shipped file cannot hold).
- **C6**: the steps of each changed job are run once locally before the push, in the workflow's
  order, with `UV_CACHE_DIR` on a new empty folder, as `CONTRIBUTING.md` asks; one shard per job is
  enough. The CR's Driver does it for the dry run. The output is quoted in the PR.
- **C7**: the long gate `scenario` passes on Windows at the PR's head
  (`chantier gate <cr> scenario`), and the new units' budgets come from measured local runs.
- **C8**: each new scenario unit passes when run alone with `--unit <name>`.

Only the first CI run can prove the jobs' start with the new matrix, the runners' speed (so the
balance of the shards), the queue with about 19 jobs, and the Ubuntu side of every sharded job.

## Questions for the Site Manager

1. **May the scenario get new units?** `scenario/README.md` says: "Never a new unit without the
   user's word". Without it, `surface-board` stays one serial process, seen at 617 to 747 s with
   other units beside it, and the 10 minutes are probably missed. Recommended: yes, for the split of
   `surface-board` and `stack` only.
2. **Does the target cover several runs at once?** The specification reads "waits 10 minutes or
   less" as one run on its own, its queue included. With about 19 jobs per run, two pull requests
   pushed together, or a pull request beside a push to `main`, would share the machines and wait
   longer. Recommended: accept this, and report what is seen.
3. **Should a new push to a pull request cancel its older CI run?** It would free the machines for
   the new head, but the older head would show cancelled checks. It is not in the answers, so it is
   not in this CR. Recommended: yes, for pull requests only, never for `main`.
