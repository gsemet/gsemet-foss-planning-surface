Head: 51e4d8eb96550e7c4693f514d64749296ff1e56c

# CR-585 verification, PR 586, base `main` 076a3dce

All claims judged at 51e4d8e. Evidence files are in `verifier/evidence/`. CI logs are in `scratch/artifacts-48159488124/` (head) and `scratch/artifacts-48153260238/` (base).

## Why it is not verified

`test_store_runtime.py::test_every_exemption_matches_a_read` fails in shard 1, every time, on Windows and macOS. The split causes it.

- The test only checks the module global `seen`, which its sibling cases `test_no_read_of_the_planning_folder_but_through_the_store[board|status|hub]` fill.
- `least_duration` with equal weights puts `[board]` and `[status]` in group 2, and `[hub]` and the checking test in group 1. `[hub]` alone matches no exemption.
- The spec puts "changing ... any test" out of scope, so a fix needs other split arguments or a change of that line of the spec.

Command (`repro-exemption.txt`): `uv run --locked --group dev pytest -q` on the three ids of that file that group 1 holds, then on the whole file.

```
E       AssertionError: unmatched exemption: [('.long-gate.lock', 'gate_slots.py', 'lock_text')]
FAILED .../test_store_runtime.py::test_every_exemption_matches_a_read
1 failed, 2 passed in 0.65s
== B: the whole file, no split
6 passed in 1.14s
```

## 1. The split loses nothing: PASS (51e4d8e)

Command: `just test --collect-only`, then the same with `--splits 2 --group 1|2 --splitting-algorithm least_duration` (the arguments of `ci.yml`). The id sets were compared (`collect-split.txt`).

```
3889 tests collected
1945/3889 tests collected (1944 deselected)   # group 1
1944/3889 tests collected (1945 deselected)   # group 2
common ids g1/g2: 0; missing from union: 0; extra in union: 0; union == unsplit: True
group 1 and 2 under PYTHONHASHSEED 101 and 9999: same ids, same order
```

## 2. Cold Windows run of each shard's steps: RUN, shard 1 FAILS (51e4d8e)

Conditions: one new empty `UV_CACHE_DIR` per job, outside the repository. No `.venv` at the start of each job (the existing one was set aside, then restored). The git identity step was not run. Logs: `cold-windows-shard1.log`, `cold-windows-shard2.log`.

| step | shard 1 | shard 2 |
| --- | --- | --- |
| `just tools \|\| just tools` | exit 0, 16 s | exit 0, 20 s |
| `just lint release-notes` | exit 0, 8 s | not a step |
| `just test --splits 2 --group N ...` | exit 1: `2 failed, 1926 passed, 17 skipped in 227.85s (0:03:47)` | exit 1: `1 failed, 1921 passed, 22 skipped in 403.84s (0:06:43)` |

- Shard 2 took far longer here: 404 s against 228 s. The runners do not show that gap (658 s against 613 s). The load of this machine was not controlled.
- A host restart cut my shell call during shard 2. The process ran to its end and wrote its whole log, so it was not started again. Its exit code is read from the `recipe test failed ... exit code 1` line.
- One failure in each shard is MY environment, not the CR: my PowerShell shell set `NO_COLOR=1`. It is `test_the_interactive_screen_links_the_pr_and_colours_the_state_words`.
  Command: `pytest -q test_live_ready.py -k colours_the_state_words`, with `NO_COLOR=1`, then unset.
  Output: `2 failed, 38 deselected`, then `2 passed, 38 deselected`.
- The other shard 1 failure is the CR's (above). Shard 2 has no other failure.

## 3. `just check` green at this head: PASS, carried from the Driver's run (51e4d8e)

Not rerun. Log `gates/just-check-51e4d8eb.log`: ruff, mypy, `uv lock --check`, Biome, `3850 passed, 39 skipped in 266.64s`, release notes ok. The record note says `before first push at 51e4d8e: just check: pass`. The worktree is clean at that head, and 3850 + 39 = 3889, the count of claim 1. The log has no SHA line of its own: the head comes from its file name and the note. It is the unsplit run, so it says nothing about the shards.

## 4. First CI run at this head: FAIL (51e4d8e, run 48159488124, attempt 1)

Commands: `gh run view <run> --json jobs`, `gh api --allow-escape-sequences repos/gsemet/chantier/actions/jobs/<id>/logs`, `gh api .../check-runs/147807836492/annotations` (output in `ci-summary.txt`). The run's conclusion is `failure`.

- Five check jobs under the names of the spec's table: PASS.
- Each green: FAIL. Ubuntu and Windows 2/2 are green. Windows 1/2, macOS 1/2 and macOS 2/2 are red.
  - Windows 1/2 and macOS 1/2: the one failure above (`unmatched exemption`).
  - macOS 2/2: "The hosted runner lost communication with the server", 45 min into the job, in the test step. Its log is not retrievable (`BlobNotFound`). The cause is UNKNOWN: neither a runner fault nor a hanging test is shown. By the project's rules macOS does not fail the run (`continue-on-error`), but `just check` must pass on macOS (AGENTS.md), and this job proves nothing.
- Steps really ran on `macos-15-intel` and Windows: PASS for the three jobs with logs (`just tools`, `just lint release-notes` in shard 1, the split `just test`). For macOS 2/2 the job's step list shows `just tools` succeeded, the two other work steps skipped, and the test step never finished.
- Passed plus skipped of the two shards equals the base total: FAIL on Windows, NOT PROVED on macOS.

| job | head: result | head: duration | base `main` job: result | base: duration |
| --- | --- | --- | --- | --- |
| ubuntu | 3818 passed, 71 skipped = 3889 | 7 min 13 s | 3818 passed, 71 skipped = 3889 | 10 min 56 s |
| Windows 1/2 | 1 failed, 1927 passed, 17 skipped | 11 min 13 s | unsharded: 3850 passed, 39 skipped = 3889 | 15 min 30 s |
| Windows 2/2 | 1922 passed, 22 skipped | 11 min 43 s | same job | same |
| macOS 1/2 | 1 failed, 1920 passed, 24 skipped | 14 min 28 s | unsharded: 3818 passed, 71 skipped = 3889 | 31 min 04 s |
| macOS 2/2 | no totals (runner lost) | 45 min 01 s | same job | same |

- Windows: passed plus skipped is 1944 + 1944 = 3888, against 3889. The missing one is the failed test.
- macOS: shard 1 gives 1944 passed plus skipped. Shard 2 gives nothing.

## 5. Long gate `just scenario (ubuntu-latest)`: PASS (51e4d8e)

`gh run view 48159488124 --json jobs`: `just scenario (ubuntu-latest) success 499s`. `just eval-dry-run (ubuntu-latest) success 170s`. I did not run the local `chantier gate CR-585 scenario`: this head is not going to be called ready.

## 6. The diff against "What changes": PASS (51e4d8e)

`git diff origin/main...HEAD` touches 5 files: `.github/workflows/ci.yml`, `CONTRIBUTING.md`, `justfile`, `pyproject.toml`, `uv.lock`.

- `pytest-split>=0.11` is in the `dev` group, 0.11.0 is locked with a wheel, and no chantier version is edited. `uv lock --check` passes.
- The matrix, runners, shards, work steps and `continue-on-error` are as specified. The "main requires it" comment is gone. The `scenario` and `eval-dry-run` jobs are not in the diff.
- `just --list` still shows `check  # Everything a change must pass`. `just --dry-run check` lists lint, test and the release notes, as before.
- No file under the CLI's `src/`, `evals/kit/`, `hooks/` or `types/`. `AGENTS.md` is unchanged.
- The two cards that read a system from a job name only need the system's label, which each name keeps.

## 7. PR description: matches the diff, to update (51e4d8e)

`gh pr view 586 --json body`: Deliverables and Changes match the diff, there are no images, and the Review box is covered by the note `approved at 076a3dce, committed as 51e4d8eb`. Its Known gaps still call the CI jobs UNVERIFIED; the run has now shown them red. The evidence of claims 2 and 4 is not quoted in it yet. That `main` has no required status check was not re-read (the spec forbids reading the setting again).

NOT VERIFIED
