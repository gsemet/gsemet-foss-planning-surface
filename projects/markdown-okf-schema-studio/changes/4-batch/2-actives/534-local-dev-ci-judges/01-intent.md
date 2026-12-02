# Local development stays quick and CI is the judge

Agents spend a large part of a change waiting for checks that prove nothing about it: on batch-09,
three local visual runs of about 13 min each gave the same 6 failures as the unchanged head, and
`just check` ran 15 steps one after another at about 4 to 5 min a run. The owner wants a system
where an agent develops quickly in its own folder and CI decides: quick targeted tests locally,
`just check` once before the push, the long suites in CI only, and the visual jobs of a pull
request only when the pull request can change what they capture.

## Done when

- The process guideline says the 4-point local rule (answers, item 1): targeted tests, then
  `just check` once before the push; push after round 1 so CI runs while the review runs; the
  reviewer reads the CI result and does not run the suites again; a proof worth keeping is a test
  in the repository. The local headless visual run is no longer a gate.
- On a pull request, `visual` and `visual-2` run only when the pull request changes a path the
  visual stage reads; they always run on a push to `main` and on a dispatch. A docs-only or
  CI-only pull request skips them and its required `checks` still passes.
- `just check` runs its independent steps at the same time and pytest with pytest-xdist; its
  output names each step with its result and time, and a failing step's log is printed whole. The
  pull request shows the time of `just check` before and after on the same PC, and the CI
  durations of `static` and `static-windows` before and after.
- `just check` still fails when any of its steps fails, on Linux and on Windows (Git for Windows
  `bash`), and `just preflight` stays the full local gate.

## Not in this CR

The heavy jobs (`integration`, `acceptance`, `stress`: `split-heavy-ci-jobs`), the `security` job
(CR-529), `viewer-graph`, the tests themselves, and the chantier role cards (the project guideline
binds them).
