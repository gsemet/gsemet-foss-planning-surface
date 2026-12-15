# test: skip symlink tests on hosts that refuse symbolic links

Code described: `origin/main` ced5465; the one commit after it, 45aa6f7, only adds `chantier.yaml`.
Decisions: `02-answers.md` (symlink-skip-Q1 to Q7).
Short name: `symlink-skip`. Destination: running batch batch-02.

## Goal

On a machine that cannot create symbolic links, `just preflight` must not fail because of it. The
tests that need a symbolic link are skipped there, and the skip message says why and what to do.
The usual case is Windows without Developer Mode, in a session that is not elevated (`WinError
1314`). The message is printed by `just test` and `just preflight` themselves, with no extra option.

Everywhere else, the CI jobs included, the same tests keep running.

## Decisions

| Answer | Decision | Where |
|---|---|---|
| Q1 | Skip only when creating a symlink is refused, found by a probe at the start of the test session. Linux, macOS and Windows CI keep running the tests. | Sections 1 and 2 |
| Q2 | The message gives the cause and both remedies: on Windows, enable Developer Mode or use an elevated session. | Section 1 |
| Q3 | One shared helper, used by every test file that creates symlinks. | Sections 1 and 3 |
| Q4 | Add a report option to pytest `addopts` in `pyproject.toml`, so `just test` and `just preflight` print the skip reasons, those of the other skips too. Q7 sets the option. | Section 5 |
| Q5 | On Windows without the symlink privilege, the tests of `test_okf03_boundary.py` that use a junction keep running through the junction. | Section 3 |
| Q6 | The okfreq defect seen with a junction under `tiers/` goes to a separate CR. This CR does not depend on it. | Out of scope |
| Q7 | The option is `-rfEs`, not the `-rs` first chosen in Q4: it prints the skip reasons and keeps the `FAILED` and `ERROR` lines in the summary. | Section 5 |

## The situation today

The request counted 8 failures at `41fcd6d`. `main` has changed since. The whole suite was run at
ced5465 with symlink creation refused by a throwaway pytest plugin (Windows, Python 3.12):
**21 failed**, 1525 passed, 50 skipped.

| Test file | On a refusing host today |
|---|---|
| `tests/test_cli_core.py` | 1 fails |
| `tests/test_kb_install.py` | 2 fail |
| `tests/test_skill_installer.py` | 3 fail |
| `tests/test_file_links.py` | 2 fail; 2 skip with their own message |
| `tests/test_okfreq_boundary.py` | 13 fail; 1 skips with its own message |
| `tests/test_api.py` | 7 skip with their own message |
| `tests/test_okf03_boundary.py` | 28 skip with their own message; its directory-link tests pass through a Windows junction |
| `tests/acceptance_support.py`, `tests/test_skill_resources.py` | Not reached on Windows; would fail on another system that refuses symlinks |

The 13 failures of `test_okfreq_boundary.py` are new. Its helper falls back to a Windows junction
when a symlink is refused, but okfreq on Python 3.12 walks into a junction and not into a symlink,
so the tests get another result. They need a real symlink.

The skip reasons are not printed today: `just test` runs `pytest -n 4`, whose output only says
`SKIPPED` and the test's name.

## What changes

Only files under `tests/` and one line of `pyproject.toml` change.

### 1. New shared helper: `tests/symlink_support.py`

It sits beside `tests/acceptance_support.py` and is imported the same way
(`from tests.symlink_support import ...`). It has four functions:

- `probe_symlinks(directory: Path) -> str | None`: creates a small file in `directory` and a
  symlink to it. Returns `None` when the link is created, or the skip message when `symlink_to`
  raises `OSError` or `NotImplementedError`. Only the `symlink_to` call is inside the `try`:
  failing to write the file is an ordinary error.
- `symlink_refusal() -> str | None`: runs the probe in a temporary directory, once per process
  (cached), and returns its result.
- `require_symlinks() -> None`: calls `pytest.skip` with the message when the probe was refused.
- `symlink_or_skip(link: Path, target: Path, *, target_is_directory: bool = False) -> None`: calls
  `require_symlinks()`, then creates the link.

`symlink_or_skip` does not catch errors. When the probe succeeded and a later link fails, the test
fails, so a real fault is never hidden as a skip.

The skip message, with the cause from the error:

```text
This host refuses to create symbolic links (WinError 1314: A required privilege is not held by the client). On Windows, enable Developer Mode or run the tests from an elevated (administrator) session.
```

The cause is `WinError <n>: <text>` when the error has a Windows code, `errno <n>: <text>` for
another `OSError`, and the exception's text, or its type name when empty, for
`NotImplementedError`. It never contains a path. Without paths the message is the same for every
test, so pytest groups the skips on one summary line.

### 2. The probe at session start: `tests/conftest.py`

Add a `pytest_sessionstart` hook that calls `symlink_refusal()`. With `pytest -n 4` (`just test`)
the hook runs in the controller and in each worker. This is expected.

### 3. Every test file that creates symlinks

Each `symlink_to` call becomes `symlink_or_skip`. After the change, `symlink_to` is called nowhere
under `tests/` but in `tests/symlink_support.py` and, to simulate a refusal, in its tests.

- `tests/test_cli_core.py`, `tests/test_kb_install.py`: replace the calls.
- `tests/test_skill_installer.py`: replace the calls. In
  `test_install_skill_family_rechecks_destination_link_after_staging`, the link is made in a
  callback run by the installer, so also call `require_symlinks()` as the test's first statement.
- `tests/test_file_links.py`: replace the five calls. Remove the two local `try`/`except`/
  `pytest.skip` blocks and the two local `import pytest`.
- `tests/test_api.py`: remove the local `_symlink_or_skip`; its callers use the shared function.
- `tests/test_okf03_boundary.py`: remove `_make_file_link`; its callers use the shared function.
  `_make_link` keeps its Windows junction fallback (Q5), but takes it only when `symlink_refusal()`
  is not `None`. In every other case, a failed junction included, it calls `symlink_or_skip`.
- `tests/test_okfreq_boundary.py`: `_requirements_with_link` uses `symlink_or_skip` in place of
  `_make_link`, so its tests no longer run through a junction. The link is then always a symlink:
  in `test_okfreq_without_the_link_another_error_exits_1`, the `os.rmdir` branch goes and
  `link.unlink()` stays. The local `try`/`except` around `swrs.symlink_to(moved)` goes too.
- `tests/acceptance_support.py` (`link_runtime_dependencies`) and `tests/test_skill_resources.py`
  (`_link_runtime_dependencies`): replace the call. Their Windows behaviour does not change.

No assertion and no `@tests_req` or `@accepts_req` marker changes.

### 4. Tests of the helper: `tests/test_symlink_support.py`

They replace `Path.symlink_to` or `symlink_refusal` with `monkeypatch`, so they pass on every
system, with or without the privilege, and leave the cached result alone:

- A refusal with Windows code 1314 gives a message with the cause, `Developer Mode` and `elevated`,
  and without the probe's directory.
- An `OSError` without a Windows code, and a `NotImplementedError`, also give the message with
  their cause.
- A probe that succeeds gives `None`.
- `require_symlinks` and `symlink_or_skip` skip with that message when the probe was refused, and
  no link is attempted.
- When the probe succeeded and the link then fails, `symlink_or_skip` raises the error and does not
  skip.

### 5. Printing the skip reasons: `pyproject.toml`

Add `"-rfEs"` to the `addopts` list of `[tool.pytest.ini_options]`. `just test`, `just test-fast`,
`just preflight`, the CI jobs and a direct `pytest` run then end with a `SKIPPED` line for each
place and reason, with the number of tests. The reasons of the other skips are printed too. The
`justfile` does not change. Its recipe for the okfreq examples clears `addopts`, so its output stays
the same.

The letters `f` and `E` are needed (Q7): `-r` replaces pytest's default report letters (`fE`) and
does not add to them. With `-rs` alone, the summary would no longer list the `FAILED` and `ERROR`
tests.

### The pull request's description

`AGENTS.md` asks every change to review the six product surfaces. Only the verification surface
(tests and pytest settings) is affected. No command, API, schema, product message or packaged file
changes, so no documentation, skill, scaffold, requirement or example does.

## Out of scope

- Any change under `src/`, to the CI workflows or the `justfile`, and any other change to
  `pyproject.toml`.
- The skips that have another cause: the acceptance tests on Windows, and the Windows-only junction
  test `test_boundary_a_windows_junction_counts_as_a_link`.
- Splitting a test so that its part without a symlink still runs on a refusing host.
- A lint rule or a test that forbids `symlink_to` in future test files.
- How okfreq treats a junction under `tiers/` (Q6). When it points outside the bundle, `okfreq
  validate` and `okfreq lint` exit 1 with a frontmatter error on the linked file; with a symlink
  they exit 2 with `Concept path is outside the bundle`. Seen on Windows with Python 3.12 only. It
  is filed as its own CR, `okfreq-a-junction-leaving-the-bundle-giv`, in the inbox.

## Other work in the batch

CR-107 (pull request 80) also edits `tests/test_okfreq_boundary.py`: it adds a `generate-report
--html-single` check to a test that uses `_requirements_with_link`. Both changes stay.

## Evidence

The design was tried on a disposable clone of ced5465 (Windows, Python 3.12), without the tests of
section 4, which add to the passed counts below, and with `-rs` given on the command line instead of
in `pyproject.toml`.

| Host | Before | After |
|---|---|---|
| Symlinks allowed | 1584 passed, 12 skipped | 1584 passed, 12 skipped |
| Symlinks refused (simulated) | 21 failed, 1525 passed, 50 skipped | 0 failed, 1524 passed, 72 skipped |

On the refusing host, 60 of the 72 skips carry the new message and 12 are the acceptance tests.
Coverage there was 95.56%, above the required 95%.

Checks at the head under test:

1. **Refusing host, simulated.** Put this plugin in a folder outside the repository, set
   `PYTHONPATH` to that folder and `PYTEST_ADDOPTS` to `-p refuse_symlinks`, and run `just test`.
   Do not pass any `-r` option: the head's own `pyproject.toml` must supply it. Nothing fails, the coverage
   threshold holds, and the summary shows the message of section 1 in full. The directory-link tests
   of `tests/test_okf03_boundary.py` are `PASSED` when this runs on Windows (Q5).

   ```python
   # refuse_symlinks.py
   import os
   import pathlib


   def _refuse(*_args, **_kwargs):
       exc = OSError(22, "A required privilege is not held by the client")
       exc.winerror = 1314
       raise exc


   os.symlink = _refuse
   pathlib.Path.symlink_to = _refuse
   ```

2. **Allowing host.** `just test` on a host that allows symlinks, without the plugin: nothing fails
   and no skip carries the new message. On Windows, the reason of the skipped acceptance tests,
   `Acceptance tests run the installed POSIX console scripts`, is printed (Q4).
3. **One helper.** `git grep -nE "symlink_to\(|os\.symlink" <head> -- tests` lists only
   `tests/symlink_support.py` and, if it names them, `tests/test_symlink_support.py`.
4. **Scope.** `git diff --name-only origin/main...<head>` lists only files under `tests/`
   and `pyproject.toml`, whose only change is the `addopts` entry of section 5.
5. **Failures still listed (Q7).** Put a test file in a folder outside the repository, with one test
   that fails, one whose fixture raises and one that calls `pytest.skip("host refuses")`. Run
   `uv run -- pytest -c pyproject.toml --no-cov <that file>` from the repository's root, with no `-r`
   option. The summary has a `FAILED`, an `ERROR` and a `SKIPPED` line, the last with its reason.
   This was tried on ced5465 with the option added to `pyproject.toml`.
6. **Long gate.** `just preflight` passes.
7. **CI.** All jobs are green: `preflight` (Linux, Python 3.10 to 3.13) and `cross-platform` (macOS
   and Windows). In each job's log, the tests marked `SKIPPED` are the same as in the latest `main`
   run, and the new message appears in none. This proves the symlink tests still run there.

The simulation does not prove the behaviour on a real Windows host without the privilege. Nobody
turns off the user's Developer Mode to test it.

## Questions for the Chief of Staff

None.
