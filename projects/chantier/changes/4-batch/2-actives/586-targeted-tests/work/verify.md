# CR-586 verification

Head: 58c3cb41e82ab43b8830d24aeea8b38fd7e3f490

PR 587 `headRefOid` and the remote branch (`git ls-remote`) are at that SHA. The worktree was clean before and after. Merge base with `origin/main`: 076a3dce. Windows 11, Windows PowerShell 5.1.26100. All claims below were judged at 58c3cb4. Logs are in `verifier/evidence/` (home folder masked). "Scratch clone" is a clone of the repository at this head under `work/scratch/w`, removed after the run.

## 1. `just check-changed origin/main` is green in the worktree and prints its count line: PASS

Command, from PowerShell in the worktree: `just check-changed origin/main` (log `check-changed-58c3cb4.log`), exit 0.

```
All checks passed!
Success: no issues found in 618 source files
base origin/main: 19 of 215 test files selected
207 passed in 18.11s
release-notes: docs/release-notes/2026-12-04-v0.16.0/release-notes.md ok
```

The red `NativeCommandError` block in the log is PowerShell 5.1 wrapping the first stderr line under `*>`; the exit code is 0.

Recipes with no base and with `--list`: `just test-changed --list` and `just test-changed origin/main --list` both exit 0 with `base origin/main: 19 of 215 test files selected` and the 19 files. `just --dry-run check-changed` shows lint, `python scripts/changed_tests.py` (no argument, so the script's `origin/main`), release notes.

## 2. The lists equal `selected(..., "imports")` of CR-580's `02-analyse.py`: PASS

Command: `uv run --no-project python -B -u verifier/drive.py` (log `compare-58c3cb4.log`, lists `list-*.txt`). Each case makes the change in the scratch clone, runs the real `just test-changed 58c3cb4... --list`, and compares with the study's function loaded from its file, on the same tree.

| Change set | Script | Study | Equal |
| --- | --- | --- | --- |
| A: source module `near_misses.py`, unstaged | 22 of 215 | 22 | yes |
| B: tests helper `forge_world.py`, staged | 215 of 215, `(whole suite: .../forge_world.py changed)` | 215 | yes |
| C: card `references/coder.md` only, committed | 19 of 215 | 19 | yes |
| D: `near_misses.py` deleted, committed | 22 | 19 | no, intended |
| E: `near_misses.py` renamed, staged | 22 | 19 | no, same cause (old name gone) |
| F: untracked test file | 20 of 216, the new file included | 20 | yes |
| H: `pyproject.toml`; I: `conftest.py` | 215 of 215 | 215 | yes |
| J: the package's `__init__.py` | 19 of 215 | 19 | yes |

D and E differ only by `test_near_misses.py`, `test_near_misses_help.py` and `test_command_folds.py`, which the script alone selects.

G, base one `uv.lock` commit ahead of the branch point: `19 of 215` (the base's own commit is not counted).

Sweep, in-process: `2072 change sets (1672 single files, 400 commits); differ 0`.

Edge paths (`select` in-process): `tests/sub/test_x.py`, `tests/gone_helper.py`, `tests/dashboard_batch29.json` each give `215 of 215`. A `git mv` gives `changed_paths` = `near_misses.py, near_misses_v.py` (both names).

## 3. A failing selected test and an unknown base exit non-zero: PASS

Scratch clone, an untracked lint-clean test `assert sum([1, 1]) == 1`, `just check-changed 58c3cb4...` (log `failing-test-58c3cb4.log`): exit 1, lint passed first.

```
base 58c3cb41...: 20 of 216 test files selected
FAILED skills/chantier/scripts/cli/tests/test_zz_verifier_fail.py::test_verifier_fails
1 failed, 207 passed in 92.17s (0:01:32)
error: recipe `test-changed` failed on line 33 with exit code 1
```

Probe removed (clone clean), `just check-changed no-such-base` (log `unknown-base-58c3cb4.log`): exit 1, no pytest line, release notes not reached.

```
uv run --locked --group dev python scripts/changed_tests.py no-such-base
fatal: Not a valid object name no-such-base
error: recipe `test-changed` failed on line 33 with exit code 1
```

`just test-changed no-such-base` and the script with `--list` give the same git text and exit 1.

## 4. An empty selection runs no pytest: PASS

Throwaway git repository under scratch holding a copy of the script, one source module, one test that imports it and raises if run; only `README.md` changed. `python scripts/changed_tests.py HEAD` (log `empty-selection-58c3cb4.log`): exit 0, the whole output is

```
base HEAD: 0 of 1 test files selected: nothing to run
```

Control, same repository once something is selected (log `empty-control-58c3cb4.log`): pytest starts and collects the file (exit 1, an import error of the throwaway module). Its count line says whole suite because that repository has no `.gitignore` and the first control left a `__pycache__`; chantier's `.gitignore:2` ignores it (`git check-ignore -v`).

The CR's tests: `just test .../test_changed_tests.py -v -n0` gives `15 passed in 2.49s` (`new-tests-58c3cb4.log`). With the `if not picked: return 0` guard removed in the scratch clone, `-k no_pytest_run` goes red: `assert 99 == 0`, `1 failed, 1 passed` (`guard-removed-58c3cb4.log`); guard restored.

## 5. The rest of the specification and the PR description: PASS

- `git diff --stat origin/main...HEAD`: `AGENTS.md`, `CONTRIBUTING.md`, `justfile`, `scripts/changed_tests.py`, `test_changed_tests.py` (5 files, 276 insertions, 1 deletion).
- `git diff --name-only origin/main...HEAD -- skills/chantier/references hooks types skills/chantier/scripts/cli/src`: 0 lines (no card, hook, type or source change).
- `justfile` diff only adds `test-changed` and `check-changed`; `check`, `test`, `lint` are untouched.
- `AGENTS.md` first bullet names the worker roles, `just check-changed <base>`, the `worktree:` line, and keeps `just check` for everyone else and for the three systems. The pre-push bullet is unchanged. `CONTRIBUTING.md` "Daily work" has the `just check-changed` line.
- PR description: its selection table, `python -P -m pytest`, argument pass-through, subfolder and data files, and `__init__.py` gap match claims 2 to 4 and the script. Its "3865 passed, 39 skipped" matches the gate log. No image.

## Whole `just check` at this head

Not run by me (the evidence plan says not to). Cited: `work/gates/just-check-58c3cb4.log`, first line `uvx ruff@0.17.5 format --check skills scripts` (the log's first line carries no SHA; its name and the `handoff CR-586` note `before first push at 58c3cb4: just check: pass` do), result `3865 passed, 39 skipped in 393.12s (0:06:33)`.

## Not covered here

- Linux and macOS: the CI jobs are read by the Driver.
- The long gate (`scenario`): not in the evidence plan, not run; `handoff CR-586` shows it with no pass at this head.
- The earlier cancelled verifier's files (`verifier/compare.py`, `check-changed-origin-main.log`, `selection-three-sets.log`, `scratch/v`) and the Coder's logs were not used.

VERIFIED
