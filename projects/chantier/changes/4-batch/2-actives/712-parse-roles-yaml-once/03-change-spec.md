# Parse roles.yaml once in the CLI

## Goal

The CLI parses `skills/chantier/roles.yaml` again at every call that needs it. The user wants it
parsed once, so that commands and tests get faster with exactly the same behaviour. This is the first
part of the work on slow tests, and it is delivered before the rest (`speed-up-slow-tests`).

Paths are relative to the chantier repository. `<cli>` stands for
`skills/chantier/scripts/cli/src/chantier`, `<tests>` for `skills/chantier/scripts/cli/tests`.

## Today, measured

`_data` in `<cli>/skill_roles.py` reads and parses the 20 kB file at each call, in pure Python: about
0.024 s each time. `_by_host` in `<cli>/plugin_files.py` causes 7 parses, about 0.17 s, each time a
command reads the configuration.

On the user's Windows machine at `main` 81857c81, on 2027-01-02, one run each:

| run | result | time |
| --- | --- | ---: |
| whole suite, as shipped | 5623 passed, 39 skipped | 595.9 s |
| whole suite, with a throwaway cache of `_data` | 5623 passed, 39 skipped | 341.0 s |

The slowest test, `test_open_refuses_a_bad_chantier_yaml_at_its_line_and_moves_nothing`
(`test_playbook_config.py`), went from 49 s to 2.2 s. The cache was a pytest plugin; nothing of it is
in the repository. Nothing was measured with it on Ubuntu.

## What changes

### 1. `_data` keeps what it parsed (`<cli>/skill_roles.py`)

- In one process, `roles.yaml` is parsed again only when the file has changed.
- An edited, added or removed file is seen at the next call, as today: the Chantier Board and the
  watchers are long-running processes. This includes an edit that keeps the file's size and is made
  right after a read.
- The choice of the file stays: the skill folder's `roles.yaml`, else the one under `root` when it is
  given. Two different files never share a result.
- A file that is missing or cannot be read or parsed still gives `None`, and its repair is seen.
- What a caller does with the data never changes what the next caller gets.
- The Board calls the CLI's code from several threads: a call made while another one parses still
  gets a correct result.
- No command changes its output, its messages or its exit code.

`_load_file` in `<cli>/roles_data.py` has a cache that never looks at the file again. It is not the
model to copy, and it stays as it is.

### 2. New tests

They cover these properties, and each uses a prepared `roles.yaml` in a temporary folder, since the
shipped file cannot be edited by a test:

- an unchanged file is parsed once over several calls;
- an edit is seen in the same process, as are a removal and the repair of a broken file;
- a caller's change to the data does not reach the next caller.

One more test reads the shipped `roles.yaml` at the head: reading the configuration's roles
(`_by_host`) twice parses it once.

`<tests>/test_roles_data.py` has room for them (248 lines, the limit is 400);
`test_plugin_files.py` is at 400. The tests are few and fast, as `AGENTS.md` asks. No existing test
is changed, removed or skipped for this CR.

## Decisions

The user's answers, given to the Site Manager on 2027-01-02:

- **ci-Q6:** yes, the CLI's own code may change so that `roles.yaml` is parsed once.
- **ci-Q8:** the ceiling of `just test` in `AGENTS.md` and `CONTRIBUTING.md` is not touched. No time
  target makes this CR fail.
- **ci-Q2:** same checks, with coverage compared before and after.
- **ci-Q3:** no budget cap.
- **ci-Q4:** extra rounds, and fixes of flaky tests met on the way, need no question.

The Site Manager's decisions (not the user's): this part is its own CR, delivered first; it is a
small CLI change with its own tests, and the long gate applies to it. No second spec critic: the one
of `speed-up-slow-tests` reviewed this part. Destination: the next batch (`3-ready`).

## Out of scope

- The other parts of `speed-up-slow-tests`: real waits in tests, prepared states shared between
  tests, and the proposal of a new ceiling for `just test`.
- The CI workflows and their shards (`cut-ci-time`).
- The cache of `<cli>/roles_data.py`, and the repeated parse of `config/chantier.defaults.yml`
  (`read_defaults`, `<cli>/playbook/layers.py`).
- The content of `roles.yaml`, and any other change of the CLI, its messages or its cards.
- A version change or a release.

## Evidence

"Before" is the PR's base and "after" its final head. The local measures (C3 to C5) are made on the
user's Windows machine, with the same command both times. The Coder makes these whole-suite runs:
they are the measure this CR asks for, not its gate, which stays `just check-changed <base>`.

- **C1**: the new tests pass, and each fails when the property it checks is broken on purpose: no
  cache; a cache that never looks at the file again; data shared with the caller.
- **C2**: the Inspector checks in the diff the points no new test covers: the fallback to `root`, two
  files that never share a result, an edit of the same size right after a read, and calls from
  several threads.
- **C3**: every test id collected before (`pytest --collect-only -q`) is collected after; the only
  difference is the new tests, listed in the PR. Passed and skipped counts are given before and
  after, and no test that ran is now skipped.
- **C4**: coverage of `<cli>` on the whole suite is compared before and after, with the same version
  of pytest-cov, named in the PR (`uv run --with pytest-cov`: `pyproject.toml` and `uv.lock` do not
  change). Every line covered before and not after is listed and explained. If a line seems to vary
  from run to run by itself, a second run of the base shows it.
- **C5**: `just test` is timed twice before and twice after. The PR gives the four times and what
  else was running on the machine. No figure makes this point fail.
- **C6**: every `just check` job and the `just eval-dry-run` jobs, on Ubuntu and Windows, are green
  at the PR's head. The PR gives the minutes of each `just check` job before and after. Before, at
  81857c81: 29 and 23 minutes for the two Windows halves, 21 for Ubuntu. If `cut-ci-time` landed
  first, the jobs are its shards and "before" is a run of `main` that has them.
- **C7**: the long gate passes: the pipeline's scenario on Ubuntu at the PR's head, and
  `chantier gate <cr> scenario` on Windows, at its head, before the PR is called ready to merge.

Only CI can prove the gain on its runners.

## Questions for the Site Manager

None.
