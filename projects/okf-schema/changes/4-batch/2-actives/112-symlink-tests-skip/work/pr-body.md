## Description

Tests that need a symbolic link are now skipped on a host that refuses to create one, instead of failing. The usual case is Windows without Developer Mode in a session that is not elevated (`WinError 1314`). The skip message gives the cause and both remedies, and `just test` and `just preflight` now print the skip reasons.

A shared helper, `tests/symlink_support.py`, probes once per process whether a symlink can be created. Every test file that creates a symlink uses it. On Linux, macOS and Windows CI the probe succeeds and the tests keep running. When the probe succeeded and a later link fails, the test fails: a real fault is never hidden as a skip.

On a simulated refusing host, the suite went from 21 failures to none; the setup is in the test plan.

Changes:

- `tests/symlink_support.py` (new): `probe_symlinks`, `symlink_refusal` (cached), `require_symlinks`, `symlink_or_skip`.
- `tests/conftest.py`: a `pytest_sessionstart` hook runs the probe.
- `tests/test_symlink_support.py` (new): tests of the helper, using `monkeypatch` so they pass on every system.
- Every `symlink_to` call under `tests/` goes through `symlink_or_skip`; the local helpers in `test_api.py` and `test_okf03_boundary.py` and the local `try`/`skip` blocks in `test_file_links.py` are removed.
- `tests/test_okf03_boundary.py` keeps its Windows junction fallback, taken only when the probe is refused.
- `tests/test_okfreq_boundary.py`: the links are always real symlinks, not junctions (okfreq walks into a junction on Python 3.12 and not into a symlink, so 13 of its tests failed on a refusing host).
- `pyproject.toml`: `-rfEs` added to pytest `addopts`. `-r` replaces pytest's default report letters, so `f` and `E` keep the `FAILED` and `ERROR` lines in the summary.

## Type of Change

- [x] Refactoring (test infrastructure only; no change under `src/`)

## Checklist

- [x] I have run `just preflight` and all checks pass (at `ee89e26`)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly: no command, API, schema, product message or packaged file changes, so no documentation, skill, scaffold, requirement or example is affected
- [x] My changes generate no new warnings

## Related Issues

None.

## Known gaps

- Not proven on a real Windows host without the privilege: the refusal is simulated by a pytest plugin that makes `os.symlink` and `Path.symlink_to` raise `WinError 1314`.
- Acceptance tests on Windows and the Windows-only junction test stay skipped for their own reasons.
- How okfreq treats a junction under `tiers/` that leaves the bundle is a separate defect, not fixed here.

<details>
<summary>Details</summary>

## Test plan

- [x] New or changed tests (they fail on the previous code): `tests/test_symlink_support.py`, and the existing symlink tests on a refusing host.
- [x] Local gates at `ee89e26`: `just preflight` passes (style, lint, requirements lint, changelog, typecheck, tests with coverage above the threshold). Before the restack the whole suite also passed with the refusing plugin: 1560 passed, 72 skipped, 0 failed.
- [ ] Evidence: pending
- [x] Review: approved at `ee89e26` (carried from `fd626db`)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>
