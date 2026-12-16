# Diagnosis: CI red at 9e9b1f6

## Cause (proven)
The failing assertion is the second half of one line in
`tests/test_acceptance_okfreq.py` (~l.297):

    assert "<h3>Other areas</h3>" in home and "#78716c" in home

The first half is true; the second is stale. Commit d92dbfa (restyle) changed
`_swatch` in `src/okf_schema/okfreq/html_pages.py` from
`<span class="sw" style="background:#78716c">` (aa3500d) to
`<span class="sw area-apart">`; the colour now lives only in the stylesheets
(`viewer.css` `--okfreq-area-apart:#78716c`, `site.css` `body.area-apart`), not in
the home page. d92dbfa touched other tests (metro, report, stylesheet) but not this acceptance test.

Evidence:
- CI log: 1 failed, 2185 passed on 3.12 and macos (lines 4539, 9080); the pytest dump of `home` shows no `#78716c`.
- Local run of the same scenario with the source CLI (PYTHONUTF8=1, scratch project, removed): `index.html` has
  `Other areas` x1, `area-apart` x1, `#78716c` x0.

## Why the gate was green and CI is not
`tests/conftest.py::installed_product` does `pytest.skip` on `sys.platform == "win32"`
("Acceptance tests run the installed POSIX console scripts"). The local long gate ran
on Windows, so every `tests/test_acceptance_*.py` test was skipped, including this one.
Not locale, ordering or xdist. The windows CI job is described as cross-platform in the brief; the log shows
only the preflight 3.12 and macos failures with this single test (grep FAILED: two jobs
in the first 9083 lines; no other failing test or other reason found). I did not
reproduce the 3.13 and Windows-job logs separately: they are not in this log file.

## Fix for a coder
In `tests/test_acceptance_okfreq.py` replace `"#78716c" in home` with
`'class="sw area-apart"' in home` (the apart scope is listed under "Other areas" with the
apart swatch class). Nothing in `src/` to change.
Then run, on a POSIX host (CI, WSL or macOS), `uv run -- pytest tests/test_acceptance_*.py`:
the Windows gate cannot exercise these tests. Grep the other acceptance tests for stale
inline-colour expectations (`style="background`, hex colours) from before d92dbfa; none other failed in CI.
