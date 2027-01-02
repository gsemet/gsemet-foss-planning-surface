# Make the slow tests fast, with the same checks

## Goal

The user wants a pull request on chantier to wait 10 minutes or less for CI. Two CRs share that
target: `cut-ci-time` spreads the work over more machines, and this one makes the slow tests
themselves faster. `just test` takes about 10 minutes on the user's 16-core Windows machine and about
21 minutes on a CI runner. After this CR it takes clearly less on both, every test and every
assertion still runs, and before and after times are given.

Paths are relative to the chantier repository. `<cli>` stands for
`skills/chantier/scripts/cli/src/chantier`, `<tests>` for `skills/chantier/scripts/cli/tests`.

## Today, measured

On the user's Windows machine at `main` 81857c81, on 2027-01-02:

| run | result | time |
| --- | --- | ---: |
| `just test`, as shipped (from the request) | 5623 passed, 39 skipped | 595.9 s |
| the whole suite, with an experimental cache of part 1 | 5623 passed, 39 skipped | 341.0 s |

Each is one run, so a few percent may be noise. The cache was a throwaway pytest plugin; nothing of
it is in the repository. On the CI's ubuntu runner, the same suite took 1277 s.

**One cause is most of the slow files named in the request.** `_data` in `<cli>/skill_roles.py`
parses the 20 kB `skills/chantier/roles.yaml` again at each call, in pure Python: about 0.024 s each
time. `_by_host` in `<cli>/plugin_files.py` causes 7 parses, about 0.17 s, each time a command reads
the configuration. In a profile of the slowest test and `test_brief_bytes.py`, this was 89 percent
of the time (2,632 parses). With the cache, those 27 tests pass in 27 s, and the slowest test,
`test_open_refuses_a_bad_chantier_yaml_at_its_line_and_moves_nothing` (`test_playbook_config.py`),
goes from 49 s to 2.2 s.

Seconds per file, summed over its tests. The two columns are not strictly comparable: the first
counts only the tests over 1 s, the second counts all of them.

| file | as shipped | with the cache |
| --- | ---: | ---: |
| `test_brief.py` | 183 | 29 |
| `test_board_config.py` | 162 | 23 |
| `test_brief_step.py` | 131 | 43 |
| `test_playbook_config.py` | 114 | 12 |
| `test_brief_bytes.py` | 97 | 36 |

**What stays slow with the cache** has two causes:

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

### 1. `roles.yaml` is parsed once, not at every call

**This is a change to the CLI's own code, which the answers do not name: question 1.**

- `_data` in `<cli>/skill_roles.py` keeps what it parsed for as long as the file is unchanged.
- An edited, added or removed `roles.yaml` is seen at the next call, as today: the Chantier Board and
  the watchers are long-running processes. The cache of `_load_file` in `<cli>/roles_data.py` never
  looks at the file again, so it is not the model to copy.
- What a caller does with the data never changes what the next caller gets.
- A file that is missing or cannot be parsed still gives `None`, and its repair is seen.
- No command changes its output, its messages or its exit code. Commands that read the
  configuration get faster for users too.
- New tests: an unchanged file is parsed once over several calls; an edit is seen in the same
  process; a caller's change to the data does not reach the next caller.

### 2. No test waits in real time for nothing

- `test_watch_stack.py`, case `unreadable events`: the events stay unreadable and the retries still
  run, but the test does not sleep for real.
- `test_remote_cli.py`, `live --once`: the wait for the first event is shortened by the test.
- The waits are shortened from the tests. The CLI's own delays (`retry`, `ONCE_S`) do not change.

### 3. A prepared state is built once, then copied

- In the files of the second table, a state that several tests build alike is built once per run and
  copied for each test, with the means that exist: `shared_state` (`<tests>/conftest.py`), and
  `stack_of` with its `rewrite_paths` (`<tests>/stack_world.py`).
- Known places: `stood_on_a_release` (`test_release_rail.py`, one state per variant); `stack3` once A
  is shipped and B is cut from main (`a_shipped_b_from_main`, `test_stack_chain.py`), also used by
  `test_chain_lines.py`; `_world` (`test_brief_bytes.py`, built 24 times today).
- Where a test prepares its state with several git commands and is not about those commands, fewer
  calls may do the same. A test that checks what real git does keeps real git.
- The order of work is the largest measured gain first. A file where sharing gains little is left
  as it is, and the PR says so: the table is where to look, not a list that must all change.

### 4. Rules for every rewritten test

- No test and no assertion is removed, weakened or skipped. A test keeps its id, parameters included.
- An assertion made while a state is built may run once for the shared state instead of once per
  test. The PR lists those that moved.
- A test never changes a shared state: it works on its copy.
- No new dependency between tests: whichever test asks first builds the state. CI runs the suite in
  parts, so any test may run without the others of the run.
- No new development dependency. Coverage is measured with `uv run --with pytest-cov`, tried on this
  machine: `pyproject.toml` and `uv.lock` do not change.
- The project's limits hold: files of 400 lines at most, functions of 50 lines at most.
  `test_stack_chain.py` is at 400 and `test_brief.py` at 398, so a new helper goes elsewhere.

## The user's decisions

Relayed by the Chief of Staff on 2027-01-02, with the user's words: "Ok pour tout ca tu pilotes
automatiquement."

- **ci-Q1, target:** a pull request waits 10 minutes or less for CI; more machines for the tests and
  the scenario, then faster slow tests. This CR is the second half.
- **ci-Q2, tests:** tests may be rewritten (shared setup, fewer subprocesses) keeping the same
  checks: no test or assertion removed, coverage compared before and after.
- **ci-Q3, budget:** no cap.
- **ci-Q4, autonomy:** extra rounds (Opus escalation) and fixes of flaky tests met on the way need no
  question; each such decision is noted in the report. Merges stay apart: the Chief of Staff asks the
  user. No release.

## Out of scope

- The workflows, the shards and the recipes they call (`cut-ci-time`). That CR plans a committed file
  of seconds per test file; whichever of the two lands second measures it again.
- The scenario and the eval dry run. They may gain from part 1; this was not measured.
- The repeated parse of `config/chantier.defaults.yml` (`read_defaults`, `<cli>/playbook/layers.py`),
  the next parse in size. Its result is changed after the parse, so keeping it is a riskier change.
- Any other change of the CLI, its messages, its delays or its cards.
- A version change or a release, and any other backlog item.

## Evidence

"Before" is the PR's base and "after" is its final head, both measured by this CR on the same
machine, with the same command and nothing else heavy running.

- **C1**: every test id collected at the base (`pytest --collect-only -q`) is collected at the head.
  The only difference is the tests this CR adds, listed in the PR. Passed and skipped counts are
  given before and after; no test that ran is now skipped.
- **C2**: no assertion is removed or weakened. The PR lists, for each changed test file, the
  assertions that moved or were reworded and where each one is now. The Inspector checks that list
  against the diff.
- **C3**: coverage of `<cli>` is measured on the whole suite before and after, on Windows. Every line
  covered before and not after is listed and explained; none is lost because of a rewritten test. The
  base is measured twice first, to know which lines vary from run to run by themselves.
- **C4**: `just test` is timed at the base and at the head on the user's Windows machine, twice each.
  The PR gives the four times.
- **C5**: the PR gives the summed time, before and after, of every file this CR changes and of the
  five files of the first table, and the ten slowest tests at the head, all counted the same way.
- **C6**: the case `unreadable events` and the `live --once` case each take under 3 s on Windows, and
  still fail when the behaviour they check is broken on purpose.
- **C7**: the new tests of part 1 pass, and each fails when the property it checks is broken on
  purpose (no cache; a cache that never looks at the file again; data shared with the caller).
- **C8**: each changed test file passes run alone, both with and without `-n auto`, and in the parts
  the CI uses at the PR's head.
- **C9**: every `just check` job and the `just eval-dry-run` jobs, on Ubuntu and Windows, are green at
  the PR's head. The PR gives the minutes of each `just check` job before and after. Before, at
  81857c81: 29 and 23 minutes for the two Windows halves, 21 for Ubuntu.
- **C10**: since part 1 changes the CLI, the long gate passes: the pipeline's scenario on Ubuntu at
  the PR's head, and `chantier gate <cr> scenario` on Windows before the PR is called ready to merge.

Only CI can prove the gain on its runners: no measure above was made on Ubuntu with the cache.

## Questions for the Site Manager

1. **May this CR change the CLI's own code, for part 1?** The intent and the answers speak of
   rewriting tests. The measured cause is in the CLI, and part 1 alone took the suite from 596 s to
   341 s. Recommended: yes; it is small and users' commands gain too. If no, the same cache goes in
   `<tests>/conftest.py`: the tests gain as much, users gain nothing, the tests run through code that
   is not shipped, and C7 and C10 no longer apply.
2. **Is there a target time for `just test` itself?** The answers give one only for a pull request's
   whole wait. Recommended: 300 s or less on the user's machine. That is a guess beyond the 341 s
   measured with part 1 alone, since the gain of parts 2 and 3 on the whole suite is not measured.
   Without a figure, the CR gives its times and no number makes it fail.
3. **What becomes of the ceiling written in the rules?** `AGENTS.md` and `CONTRIBUTING.md` ("Daily
   work") allow `just test` 30 s above its 18.5 s of 2026-11-14, so 48.5 s. Nothing measured here
   suggests this CR can reach that. This specification leaves both texts alone. Recommended: the
   user picks a new ceiling once the after time is known.
