## Summary

A test that pins a hex digest (the SHA-256 of a generated document or stylesheet) turned the `security` job red after the push in four earlier changes. `just check` ran no detect-secrets, so the finding showed only in CI, and "Fake secrets in tests" in CONTRIBUTING.md named only canaries, so two of the four fixes added a `.secrets.baseline` allowance instead of building the value at run time.

This change runs detect-secrets in `just check`, before any commit or push, and documents the one accepted way to write a pinned digest or a long path string.

## Deliverables

`just check` gets a `check-secrets` step. It scans the working tree (tracked files with uncommitted edits, plus untracked files git does not ignore) and judges the result against the committed baseline through the same code as `just security-scan`:

```text
just check-secrets
  -> detect-secrets scan   (tracked files, directory form)
  -> detect-secrets scan   (untracked files, as paths, 100 per run)
  -> scripts/security_scan_summary.py --detect-secrets-only
       detect-secrets 1.5.0: <n> high (new <n>, allowed <n>, stale allowances <n>)
       BLOCKING detect-secrets: <file>:<line>: <type> (not allowed)
       check-secrets: passed | FAILED (blocking findings <n>, failures <n>)
```

- The committed `.secrets.baseline` is never rewritten: the scans read copies under `out/reports/check/`.
- The static CI jobs skip the step (`STUDIO_STEPS_SKIP`): `just dev-ci` does not fill `.venv/security`, and the `security` job already runs detect-secrets on every pull request. CI itself is unchanged.
- The pinned values that `.secrets.baseline` allowed in five test files are now built at run time, and their allowances (and a stale one) are removed from the baseline. The four audited entries that remain stay as they are.

## Changes

- `justfile`: new target `check-secrets`, listed in `check` after `format`; `ci-static` skips it in both scopes.
- `scripts/security_scan_summary.py`: new mode `--detect-secrets-only` that reuses the existing detect-secrets judgment (blocking, allowed, stale allowance, failure).
- `test/build/test_security_scan_summary.py`, `test/build/test_check_runner.py`: cases for the new mode and for the step's placement, exclusion pattern and absence from the static CI jobs.
- `test/build/perf547ThreadIndex.test.ts`, `perfComplexDocument.test.ts`, `perfCampaign.test.ts`, `test/site/poGallery.test.ts`, `reviewIndexText.test.ts`: pinned values built from pieces, with the same expected values.
- `.secrets.baseline`: allowances for those values removed.
- `CONTRIBUTING.md`, `AGENTS.md`, `docs/how-we-test.md`: "Fake secrets in tests" names pinned digests and long path strings and gives the run-time form; the lists of what `just check` runs name the new step.
- `requirements/`: new SwRS `SwRS-MDOKFSTUDIO-DELIV-046`, linked from `StRS-MDOKFSTUDIO-TRUST-006`, with its log entry.

## Impacts

No visual change. Contributors see a detect-secrets finding in the working tree, new files included, when they run `just check`, instead of after the push. The step needs `just dev` (it uses `.venv/security`).

## Blast radius

Grade: **1**. A repository check, test literals and documents; no extension code changes. A plain `git revert` restores the previous behaviour.

## Known gaps

- The Linux verdict of the `check-secrets` recipe is not run in this change; the `security` CI job covers the shared judgment on Linux.
- `just check` was not run to its end on Windows within the tool limit (`unit` still running); the other steps and CI cover it.
- `just preflight` was not run locally (on Windows it covers only the static and security stages, which CI ran green at the head), and the no-diff check of `just requirements-update` was proved on the reviewed diff before the commit, not again at the pushed head.
- `release-tests` fails locally on Windows for a reason unrelated to this change (above); CI runs it on Linux.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test/build/test_security_scan_summary.py`, `test/build/test_check_runner.py`
- [x] Requirements: SwRS-MDOKFSTUDIO-DELIV-046 added, markers in code and tests; `just requirements-update` left no diff at the reviewed diff (see Known gaps)
- [x] Changelog: No user-facing change
- [x] Local gates at `eece11d`: `just check`: every step passed (including `check-secrets`) except `release-tests`, which fails on 10 tests of `test/build/test_copilot_plugin_publish.py` ("Cannot open shim file", a Windows `gh` shim problem) the same way on the unchanged main checkout
- [x] Review: approved at `e4516b2` (committed as `eece11d`)
- [x] Verified at `eece11d`: red cases (tracked and untracked file) fail with the `BLOCKING detect-secrets` line and `/` separators, then pass once restored; `just check-secrets` and `just security-scan` give the same counts (new 0, allowed 7, stale allowances 0); the baseline is unchanged and the tree clean after the step
- [x] CI green at `eece11d`: `static`, `static-windows`, `security`, `embed`, `viewer-graph` and the four visual jobs pass; the other jobs are skipped on a pull request

<details>
<summary>Internal references</summary>

CR-657, batch-16.

</details>
