# test: skip symlink tests on hosts that refuse symbolic links

Code described: `origin/main` ced5465. Decisions: `02-answers.md` (symlink-skip-Q1 to Q3).
Short name: `symlink-skip`. Destination: running batch batch-02.

## Goal

On a machine that cannot create symbolic links, `just preflight` must not fail because of it. The
tests that need a symbolic link are skipped there, and the skip message says why and what to do.
The usual case is Windows without Developer Mode, in a session that is not elevated (`WinError
1314`).

Everywhere else, the CI jobs included, the same tests keep running.

## Decisions

| Answer | Decision | Where |
|---|---|---|
| Q1 | Skip only when creating a symlink is refused, found by a probe at the start of the test session. Linux, macOS and Windows CI keep running the tests. | Sections 1 and 2 |
| Q2 | The message gives the cause and both remedies: on Windows, enable Developer Mode or use an elevated session. | Section 1 |
| Q3 | One shared helper, used by every test file that creates symlinks. | Sections 1 and 3 |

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

## What changes

Only files under `tests/` change.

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
  `_make_link` keeps its Windows junction fallback, but takes it only when `symlink_refusal()` is
  not `None`. In every other case, a failed junction included, it calls `symlink_or_skip`. See
  question 2.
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

### The pull request's description

`AGENTS.md` asks every change to review the six product surfaces. All but the tests are unaffected:
no command, API, schema, message or packaged file changes, so no documentation, skill, scaffold,
requirement or example does.

## Out of scope

- Any change under `src/`, to the CI workflows, the `justfile` or `pyproject.toml` (see question 1).
- The skips that have another cause: the acceptance tests on Windows, and the Windows-only junction
  test `test_boundary_a_windows_junction_counts_as_a_link`.
- Splitting a test so that its part without a symlink still runs on a refusing host.
- A lint rule or a test that forbids `symlink_to` in future test files.
- How okfreq treats a junction under `tiers/` (see question 3).

## Other work in the batch

CR-107 (pull request 80) also edits `tests/test_okfreq_boundary.py`: it adds a `generate-report
--html-single` check to a test that uses `_requirements_with_link`. Both changes stay.

## Evidence

The design was tried on a disposable clone of ced5465 (Windows, Python 3.12), without the tests of
section 4. Those add to the passed counts below.

| Host | Before | After |
|---|---|---|
| Symlinks allowed | 1584 passed, 12 skipped | 1584 passed, 12 skipped |
| Symlinks refused (simulated) | 21 failed, 1525 passed, 50 skipped | 0 failed, 1524 passed, 72 skipped |

On the refusing host, 60 of the 72 skips carry the new message and 12 are the acceptance tests.
Coverage there was 95.56%, above the required 95%.

Checks at the head under test:

1. **Refusing host, simulated.** Put this plugin in a folder outside the repository, set
   `PYTHONPATH` to that folder, and run
   `uv run -- pytest -n 4 -p refuse_symlinks -rs`. Nothing fails, the coverage threshold holds, and
   the summary shows the message of section 1 in full.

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

2. **Allowing host.** `uv run -- pytest -n 4 -rs` on a host that allows symlinks: nothing fails and
   no skip carries the new message.
3. **One helper.** `git grep -nE "symlink_to\(|os\.symlink" <head> -- tests` lists only
   `tests/symlink_support.py` and, if it names them, `tests/test_symlink_support.py`.
4. **Scope.** `git diff --name-only origin/main...<head>` lists only files under `tests/`.
5. **Long gate.** `just preflight` passes.
6. **CI.** All jobs are green: `preflight` (Linux, Python 3.10 to 3.13) and `cross-platform` (macOS
   and Windows). In each job's log, the tests marked `SKIPPED` are the same as in the latest `main`
   run. This proves the symlink tests still run there.

The simulation does not prove the behaviour on a real Windows host without the privilege. Nobody
turns off the user's Developer Mode to test it.

## Questions for the Chief of Staff

1. **Should `just test` and `just preflight` print the skip message?** Today they do not: with
   `pytest -n 4`, the output only says `SKIPPED` and the test's name. The reason appears only with
   `-rs`. A contributor would therefore not see the explanation in the run the request is about.
   Recommended: yes, add `"-rs"` to `addopts` in `[tool.pytest.ini_options]` of `pyproject.toml`.
   It also prints the reasons of the other skips, 12 lines on Windows. As written, this
   specification leaves it out.
2. **On a refusing Windows host, should the directory-link tests of `test_okf03_boundary.py` keep
   running through a junction?** They pass that way today. Recommended: yes, as written in section
   3: they need a link to a directory, not a symlink as such, and skipping them would lose working
   checks. The other choice is to remove the fallback and skip them too.
3. **Should a separate change request be filed for okfreq and junctions?** With a Windows junction
   under `tiers/` that points outside, `okfreq validate` and `okfreq lint` exit 1 with a frontmatter
   error on the linked file. With a symlink they exit 2 with `Concept path is outside the bundle`.
   Seen on Python 3.12 only; other versions were not tried. Recommended: yes. Nothing here depends
   on the answer.
