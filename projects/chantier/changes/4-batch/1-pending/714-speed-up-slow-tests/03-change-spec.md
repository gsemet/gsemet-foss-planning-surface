# Make the slow tests fast, with the same checks

## Goal

The user wants a pull request on chantier to wait 10 minutes or less for CI. Three CRs share that
target: `cut-ci-time` spreads the work over more machines, `parse-roles-yaml-once` removes the main
cause of slowness from the CLI, and this one makes the tests that stay slow faster. It changes tests
only. Every test and every assertion still runs, and before and after times are given. No figure for
`just test` makes this CR fail (ci-Q8).

**This CR comes after `parse-roles-yaml-once`**: its base has that change, and every "before" below
is measured on that base.

Paths are relative to the chantier repository. `<cli>` stands for
`skills/chantier/scripts/cli/src/chantier`, `<tests>` for `skills/chantier/scripts/cli/tests`.

## Today, measured

On the user's Windows machine (16 cores) at `main` 81857c81, on 2027-01-02, one run each:

| run | result | time |
| --- | --- | ---: |
| `just test`, as shipped (from the request) | 5623 passed, 39 skipped | 595.9 s |
| the whole suite, with a throwaway cache of `roles.yaml` | 5623 passed, 39 skipped | 341.0 s |

The second line stands for this CR's base until the base itself is measured. On CI's Ubuntu runner
the suite as shipped took 1277 s; nothing was measured there with the cache.

Most of the slow files the request names were slow because of the repeated parse. Seconds per file,
summed over its tests (the first column counts only the tests over 1 s, the second all of them, so
they are not strictly comparable):

| file | as shipped | with the cache |
| --- | ---: | ---: |
| `test_brief.py` | 183 | 29 |
| `test_board_config.py` | 162 | 23 |
| `test_brief_step.py` | 131 | 43 |
| `test_playbook_config.py` | 114 | 12 |
| `test_brief_bytes.py` | 97 | 36 |

**What stays slow with the cache** has two causes, and they are this CR's work:

- **Real waits in two tests.** `test_watch_stack.py`, case `unreadable events`: 54 s, of which 42 s
  are 4,000 real sleeps of 0.01 s in `retry` (`<cli>/core/files.py`), on Windows only.
  `test_remote_cli.py`, `test_these_never_reach_the_server[argv3]` (`live --once`): 10 s, the whole
  of `ONCE_S` (`<cli>/commands/live.py`).
- **The same git state built again for each test**, with many real git subprocesses. In
  `test_release_rail.py`, run alone, 9 tests start 2,927 subprocesses and
  `stood_on_a_release` takes 55 s of the 90 s.

The slowest files with the cache, in summed seconds (number of tests):

| file | s (tests) | file | s (tests) |
| --- | ---: | --- | ---: |
| `test_release_rail.py` | 105 (9) | `test_order_handover.py` | 53 (14) |
| `test_stack_chain.py` | 102 (27) | `test_carry_ship.py` | 53 (19) |
| `test_chain_lines.py` | 81 (33) | `test_carry_restack.py` | 52 (11) |
| `test_remote_steps.py` | 61 (21) | `test_release_carries.py` | 49 (42) |
| `test_remote_delivery.py` | 56 (17) | `test_brief_step.py` | 43 (27) |
| `test_watch_stack.py` | 55 (13) | `test_plansync_cycle.py` | 40 (18) |
| `test_plansync_arrivals.py` | 55 (12) | `test_brief_bytes.py` | 36 (26) |

## What changes

### 1. No test waits in real time for nothing

- `test_watch_stack.py`, case `unreadable events`: the events stay unreadable and the retries still
  run, but the test does not sleep for real.
- `test_remote_cli.py`, `live --once`: the wait for the first event is shortened by the test.
- The waits are shortened from the tests. The CLI's own delays (`retry`, `ONCE_S`) do not change.

### 2. A prepared state is built once, then copied

- In the files of the last table above, a state that several tests build alike is built once per run
  and copied for each test, with the means that exist: `shared_state` (`<tests>/conftest.py`), and
  `stack_of` with its `rewrite_paths` (`<tests>/stack_world.py`).
- Known places:
  - `stood_on_a_release` (`test_release_rail.py`), one state per variant;
  - `stack3` once A is shipped and B is cut from main (`a_shipped_b_from_main`,
    `test_stack_chain.py`), also used by `test_chain_lines.py`;
  - `_world`, defined in `test_brief.py` and imported by `test_brief_bytes.py`, which builds it 24
    times. It also sets the test's own environment (the host), which each test still needs.
- Where a test prepares its state with several git commands and is not about those commands, fewer
  calls may do the same. A test that checks what real git does keeps real git.
- The order of work is the largest measured gain first. A file where sharing gains little is left
  as it is, and the PR says so: the table is where to look, not a list that must all change.

### 3. Rules for every rewritten test

- No test and no assertion is removed, weakened or skipped. A test keeps its id, parameters included.
- An assertion made while a state is built may run once for the shared state instead of once per
  test. The PR lists those that moved.
- A test never changes a shared state: it works on its copy.
- No new dependency between tests: whichever test asks first builds the state. CI runs the suite in
  parts, so any test may run without the others of the run.
- No new development dependency: `pyproject.toml` and `uv.lock` do not change. Coverage is measured
  with `uv run --with pytest-cov==7.1.0`. That version was tried on the user's machine on 2027-01-02,
  with coverage 7.18.1, on one file only: `test_roles_data.py` with `-n 4 --dist worksteal` and
  `--cov=chantier` gave 22 passed in 8.84 s and a readable JSON report. The whole suite was not run
  under coverage, so its time there is unknown.
- The project's limits hold: files of 400 lines at most, functions of 50 lines at most.
  `test_stack_chain.py` is at 400 and `test_brief.py` at 398, so a new helper goes elsewhere.

### 4. Only if `cut-ci-time` landed first: its seconds per test file are measured again

`cut-ci-time` plans a small committed file of seconds per test file, which shares the test files out
between CI's shards. Whichever of the two CRs lands second measures it again.

- If that file is in this CR's base, this CR replaces its figures with the seconds measured after
  the tests are rewritten, in the same format and measured the way `cut-ci-time` says. Nothing else
  of its shards changes.
- If it is not, this part does not apply, and the PR says so.

## Decisions

The user's answers, given to the Site Manager on 2027-01-02. Relayed by the Chief of Staff, in the
user's words: "Ok pour tout ca tu pilotes automatiquement."

- **ci-Q1, target:** a pull request waits 10 minutes or less for CI; more machines for the tests and
  the scenario, then faster slow tests. This CR is in the second half.
- **ci-Q2, tests:** tests may be rewritten (shared setup, fewer subprocesses) keeping the same
  checks: no test or assertion removed, coverage compared before and after.
- **ci-Q3, budget:** no cap.
- **ci-Q4, autonomy:** extra rounds (Opus escalation) and fixes of flaky tests met on the way need no
  question; each such decision is noted in the report. Merges stay apart: the Chief of Staff asks the
  user. No release.
- **ci-Q6, the CLI's code:** yes, the CLI's own code may change so that `roles.yaml` is parsed once.
  This is now delivered by `parse-roles-yaml-once`, not here.
- **ci-Q8, the ceiling of `just test`:** this CR does not touch the ceiling in `AGENTS.md` and
  `CONTRIBUTING.md`. A new one is proposed to the user with the measured after time. No time target
  for `just test` makes this CR fail.

The Site Manager's decisions (not the user's), made on the spec critic's review the same day:

- The parse of `roles.yaml` and its evidence are their own CR, `parse-roles-yaml-once`, delivered
  first. This CR keeps the rest, measured on a base that has it.
- The proposal of ci-Q8 stays here (C4), with the machine's load noted beside the times.
- Coverage is compared on Windows. Ubuntu's passed and skipped counts, from the CI logs, and a check
  by hand of the changed tests that Windows skips complete it.

Destination: the next batch (`3-ready`).

## Out of scope

- The parse of `roles.yaml` in `<cli>/skill_roles.py` (`parse-roles-yaml-once`).
- The workflows, the shards and the recipes they call (`cut-ci-time`), but for the figures of part 4.
- The scenario and the eval dry run.
- Any change of the CLI, its messages, its delays or its cards. So the long gate is not owed by this
  CR: `AGENTS.md` asks it of a change to the CLI, the cards or the scenario. If the fix of a flaky
  test (ci-Q4) has to change one of them, the long gate is owed.
- The repeated parse of `config/chantier.defaults.yml` (`read_defaults`, `<cli>/playbook/layers.py`).
- The ceiling of `just test` in `AGENTS.md` and `CONTRIBUTING.md` ("Daily work"): 30 s above its
  18.5 s of 2026-11-14, so 48.5 s. Nothing measured here suggests this CR can reach it. Both texts
  stay as they are; C4 asks for the proposal.
- A version change or a release, and any other backlog item.

## Evidence

"Before" is the PR's base, which has `parse-roles-yaml-once`, and "after" is its final head. The
local measures are made on the user's Windows machine, with the same command both times.

**The Coder makes the whole-suite runs of C3 to C5.** They are the measure this CR asks for, not the
Coder's gate, which stays `just check-changed <base>`. The Coder keeps the raw reports in the CR's
`evidence/`, each with its commit and command; the Verifier judges from them and does not run the
suite again.

C7 and C10 of the first version are not used here: they went to `parse-roles-yaml-once` with the
change they prove.

- **C1**: every test id collected at the base (`pytest --collect-only -q`) is collected at the head.
  The only difference is tests this CR adds, if any, listed in the PR. Passed and skipped counts are
  given before and after, for Windows and for Ubuntu, Ubuntu's from the CI logs; no test that ran is
  now skipped.
- **C2**: no assertion is removed or weakened. The PR lists, for each changed test file, the
  assertions that moved or were reworded and where each one is now. The Inspector checks that list
  against the diff. The PR also lists each changed test that Windows skips, or that has an assertion
  Windows does not run; the Inspector checks those assertions by hand, since C3 cannot see them.
  Known candidates: the symbolic link test of `test_remote_delivery.py`, and the file mode assertion
  of `test_remote_cli.py`, if this CR changes them.
- **C3**: coverage of `<cli>` is measured on the whole suite before and after, on Windows, with
  pytest-cov 7.1.0 for the base and the head. Every line covered before and not after is listed and
  explained; none is lost because of a rewritten test. The base is measured twice first, to know
  which lines vary from run to run by themselves.
- **C4**: `just test` is timed at the base and at the head, twice each. The PR gives the four times
  with the machine's load during each, and says that they are not an idle measure. From the after
  times it proposes a new ceiling for the user to decide, and names the backlog item
  `test-ceiling-decision` as the same decision. No figure makes this point fail. `AGENTS.md` and
  `CONTRIBUTING.md` keep their ceiling.
- **C5**: the PR gives the summed time, before and after, of every file this CR changes and of the
  five files of the first per-file table, and the ten slowest tests at the head, all counted the same
  way.
- **C6**: the PR gives the times before and after, on Windows, of the case `unreadable events` and of
  the `live --once` case. Both still fail when the behaviour they check is broken on purpose.
- **C8**: each changed test file passes run alone, both with and without `-n auto`, and in the parts
  the CI uses at the PR's head.
- **C9**: every `just check` job and the `just eval-dry-run` jobs, on Ubuntu and Windows, are green at
  the PR's head. The PR gives the minutes of each `just check` job before and after, "before" being a
  CI run of `main` that has `parse-roles-yaml-once`, and `cut-ci-time`'s shards if they landed first.
  For reference, at 81857c81, without either: 29 and 23 minutes for the two Windows halves, 21 for
  Ubuntu.
- **C11**: part 4. If the seconds file is in the base, its figures at the PR's head come from a run
  made after the last change to a test, the PR gives that run's commit and command, and C9's table
  shows the shards' minutes with the new figures; `cut-ci-time`'s guard tests pass. If the file is
  not in the base, the PR says so and this point is met.

Only CI can prove the gain on its runners.

## Questions for the Site Manager

None.
