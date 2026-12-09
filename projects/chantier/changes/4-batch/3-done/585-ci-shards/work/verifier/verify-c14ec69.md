Head: c14ec690737ac7bccd9a1fcf6995e79390cc6771

# CR-585 verification, round 2, PR 586 (draft)

Base of the CR's own diff: 5d6df653 (CR-586's branch). PR base: `main` 076a3dce. Previous judgment: NOT VERIFIED at 51e4d8e.
Evidence is in `verifier/evidence/`, the CI logs of this head in `scratch/artifacts-48179835178/`, the base's in `scratch/artifacts-48153260238/`.

Verdict: VERIFIED. Two points to read before calling it ready (bottom): Windows shard 2/2 was slower than `main`'s unsharded Windows job in this run, and the PR body still lacks the CI results and durations.

## 0. The move since the last judgment (c14ec69)

`git range-diff 076a3dce..1e7d520 5d6df653..c14ec69`

```
1:  51e4d8eb = 1:  16d2a9f0 ci: run the macOS and Windows checks in two shards each
2:  1e7d5208 = 2:  c14ec690 ci: split the tests into contiguous halves
```

The base brought one new test file (`test_changed_tests.py`, 15 tests) and two recipes, so claims 1, 3 and 4 were judged again.

## 1. The split loses nothing: PASS (c14ec69)

`just test --collect-only`, then the same with `--splits 2 --group 1|2 --splitting-algorithm duration_based_chunks` (the arguments of `ci.yml`). Id lists and comparison in `collect-c14ec69/` (build lines naming a home folder removed).

```
counts all/g1/g2: 3904 1952 1952 distinct all: 3904
common g1&g2: 0 missing: 0 extra: 0 g1+g2==all in order: True
files in both: {'test_live_mouse.py': (21, 19)}
last g1:  test_live_mouse.py::test_the_wheel_is_up_and_down_but_not_under_the_help_or_a_filter[buttons0-keys0]
first g2: test_live_mouse.py::test_the_wheel_is_up_and_down_but_not_under_the_help_or_a_filter[buttons1-keys1]
test_store_runtime.py g1/g2: 0 6
test_changed_tests.py g1/g2: 15 0
```

The boundary file is `test_live_mouse.py`. Read whole: module constants only, each test builds its own view, model and terminal and uses its own `tmp_path` and `monkeypatch`. No test reads what another left.

## 2. The failure of 51e4d8e is gone: PASS (c14ec69)

`test_store_runtime.py` is whole in group 2 (claim 1). In CI run 48179835178 all four shard jobs pass with no failure (claim 4). No test file is in the CR's diff (`git diff --stat 5d6df653..c14ec69`).

## 3. Cold Windows run of each shard's steps: PASS, carried from 1e7d520

carried from 1e7d520: the workflow, `pyproject.toml`, `uv.lock` and the recipes these steps run are unchanged by the rebase. `git diff --stat 1e7d520 c14ec69 -- .github pyproject.toml uv.lock` prints nothing; the `justfile` diff only adds `test-changed` and `check-changed`. The same steps ran at c14ec69 on empty Windows runners (claim 4).

The Driver's logs `cold-1e7d520-windows-shard1.log` and `-shard2.log` (not rerun by me; record note "empty UV_CACHE_DIR"; both show mypy, ruff and nodejs downloaded):

```
tools exit 0 10s / lint release-notes exit 0 6s / 1923 passed, 22 skipped in 120.04s / test group 1 exit 0
tools exit 0 11s / 1927 passed, 17 skipped in 161.70s / test group 2 exit 0
```

Limit: `uv sync` there reports "Checked 34 packages", so a `.venv` already existed. The specification asks only for an empty cache. The test set at 1e7d520 lacked the base's 15 tests; claims 4 and 5 cover them.

## 4. CI at the head: PASS (c14ec69, run 48179835178, attempt 1)

`gh run view 48179835178 --json headSha,conclusion,attempt,jobs`, `gh api .../runs/48179835178/jobs` (labels), `gh api .../jobs/<id>/logs` (totals), `gh pr checks 586`.

- Run: `c14ec690... completed success attempt 1`. All seven checks pass.
- Five check jobs under the specified names. Labels: `windows-latest` twice, `macos-15-intel` twice, `ubuntu-latest`.
- Steps: ubuntu ran `just check` only; each shard 1 ran `just lint release-notes` and group 1; each shard 2 ran group 2 only. Tools step succeeded in all five.
- `just scenario (ubuntu-latest)` success (493 s). `just eval-dry-run (ubuntu-latest)` success (124 s).

| job | result at c14ec69 | duration | `main` run 48153260238 (076a3dce) | its duration |
| --- | --- | --- | --- | --- |
| ubuntu | 3833 passed, 71 skipped = 3904 | 9 min 55 s | 3818 passed, 71 skipped = 3889 | 10 min 56 s |
| Windows 1/2 | 1930 passed, 22 skipped = 1952 | 8 min 51 s | unsharded: 3850 passed, 39 skipped = 3889 | 15 min 30 s |
| Windows 2/2 | 1935 passed, 17 skipped = 1952 | 16 min 12 s | same job | same |
| macOS 1/2 | 1903 passed, 49 skipped = 1952 | 13 min 00 s | unsharded: 3818 passed, 71 skipped = 3889 | 31 min 04 s |
| macOS 2/2 | 1930 passed, 22 skipped = 1952 | 16 min 17 s | same job | same |

- Windows shards: 3865 passed, 39 skipped = 3904. macOS shards: 3833 passed, 71 skipped = 3904. Both equal ubuntu's unsharded 3904.
- 3904 = `main`'s 3889 + 15, the tests of `test_changed_tests.py` added below in the stack.
- `git ls-remote origin refs/heads/main` is still 076a3dce, so that run is the last of the base on `main`.

## 5. `just check` green at the pushed head: PASS (c14ec69, run by me)

`env -u NO_COLOR just check` in the clean worktree, log `just-check-c14ec69.log` (first line is the SHA):

```
3865 passed, 39 skipped in 310.94s (0:05:10)
release-notes: docs/release-notes/2026-12-04-v0.16.0/release-notes.md ok
exit 0
```

Long gate: the project's rules name the pipeline's `just scenario (ubuntu-latest)` job at the head, green (claim 4). I did not run the local Windows `chantier gate CR-585 scenario`: in a stack only the top CR owes it. If CR-585 is the top when it is called ready, that run is still owed.

## 6. The diff against "What changes": PASS, one stated departure (c14ec69)

`git diff 5d6df653..c14ec69`: 5 files, `ci.yml`, `CONTRIBUTING.md`, `justfile`, `pyproject.toml`, `uv.lock`.

- `pytest-split>=0.11` in the `dev` group, 0.11.0 locked with a wheel, no version edited.
- Matrix, runners, shards, work steps and `continue-on-error` as specified; the "main requires it" comment gone; `scenario` and `eval-dry-run` jobs not in the diff.
- `just --list` shows `check  # Everything a change must pass`; the `check` recipe is unchanged.
- Nothing under the CLI's `src/`, `evals/kit/`, `hooks/` or `types/`.
- Departure: the specification says `least_duration`, `ci.yml` says `duration_based_chunks`. Reason proved at 51e4d8e (the first separated a test from its siblings, red every time) and the specification forbids changing a test. It is stated in the PR's "Autonomous decisions". The specification's text was not updated.

## 7. PR description: PASS (c14ec69)

`gh pr view 586 --json body,headRefOid,commits`:

- Sections and the fold are well formed markdown, no image. Deliverables, Changes and the algorithm match the diff. No role is named as the doer.
- Impacts: the lower branches are #588 (CR-583, base `main`) and #587 (CR-586, base #588's branch), confirmed by `gh pr list`; the PR lists their three commits beside its own two.
- Local gates and Evidence lines name `c14ec69 (carried from 1e7d520)`. Their figures (3850/39; 1945, 1944, 3889; 120 s, 162 s) match the logs of 1e7d520. They are not this head's figures: here it is 1952, 1952, 3904 (claim 1) and 3865/39 (claim 5).
- Review box: `chantier log CR-585` and the notes hold "r2 approved at 51e4d8eb..., committed as 1e7d5208"; the rebase to c14ec69 is clean (claim 0).
- "`main` has no required status check": the specification's reading of 2026-12-08, not read again (it forbids it).
- Each UNVERIFIED claim has its bullet in Known gaps. "Verified" and "CI green" are unchecked.

## For the Driver, before calling it ready

1. Windows shard 2/2 took 16 min 12 s (test step 935 s), against 8 min 51 s for shard 1 (476 s) and 15 min 30 s for `main`'s unsharded Windows job. In this run the Windows result did not arrive sooner. The same shard took 619 s at 1e7d520 (run 48175071197, attempt 2) and 835 s on its first, red attempt. The cause of the spread is UNKNOWN (runner or shard weight: not shown). The specification makes durations a report, not a pass mark.
2. Owed in the PR body (Evidence 4): the five durations beside `main`'s. Its Known gaps still call the five jobs and macOS shard 2/2 UNVERIFIED; both are now shown (claim 4; macOS 2/2 also passed at 1e7d520). The runner loss of 51e4d8e stays unexplained.
3. Flake to file, from run 48175071197 attempt 1 (not seen at c14ec69): `test_a_default_port_held_walks_to_the_first_free_port_above_it[case0]`, a port taken by another process. Whether the split changes how often it happens is not known.

No background task was started.

VERIFIED
