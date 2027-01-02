## Summary

The requirements traceability report (`just requirements-report`) listed six use cases as "missing" coverage although they are covered. okfreq 0.22.0, the requirements tool in use, counted a replaced requirement and ignored the test of a requirement that needs no code marker. okf-schema 0.23.1 fixes both, so the project now requires that version.

## Deliverables

| Use case (`StRS-MDOKFSTUDIO-…`) | Before | After | Why it was "missing" |
| --- | --- | --- | --- |
| `GFM-001` | missing | covered | a replaced requirement still counted |
| `PREVIEW-001` | missing | covered | a replaced requirement still counted |
| `DELIV-002` | missing | covered | the test of a marker-exempt requirement was ignored |
| `TRUST-005` | missing | covered | the test of a marker-exempt requirement was ignored |
| `TRUST-006` | missing | covered | the test of a marker-exempt requirement was ignored |
| `WORK-001` | missing | covered | the test of a marker-exempt requirement was ignored |

| Report figure | okfreq 0.22.0 | okfreq 0.23.1 |
| --- | --- | --- |
| Use cases covered | 102 of 108 | 108 of 108 |
| Requirements in the totals (the two replaced ones leave) | 754 | 752 |
| Software requirements implemented and tested | 640 of 642 | 640 of 640 |

No other use case changes status. The figures are from the report made on the base of this pull request.

## Changes

- `pyproject.toml`, group `requirements`: `okf-schema[diagrams]` floor from 0.22.0 to 0.23.1.
- `uv.lock`: the okf-schema entry and the requested version only.
- `CONTRIBUTING.md`, "Dependency Updates": names the new floor.

## Impacts

No visual change: no product code and no requirement changes. A maintainer sees the six use cases as covered in the traceability report.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour. It changes only the version of the requirements tool.

Grade: 1

## Known gaps

- `just check` did not pass whole on the author's machine. One Chromium unit test from the base pull request fails intermittently there, and CI skips it for lack of Chromium.

## Test plan

- [x] New or changed tests: none, no code changes
- [x] Changelog: no user-facing change
- [x] Requirements: no behaviour change and no requirement change; `just requirements-lint` and `just requirements-ids-check` pass, `just requirements-update` changes no file
- [x] Viewer graph tests on the regenerated requirements pages: 60 passed, none skipped
- [ ] Local gates: `just check` on this commit before its rebase onto the updated base: all steps passed except one unit test, a Chromium test added by the base pull request that fails intermittently (1 of 2 isolated reruns passed, with all its file's tests); not run again after the rebase
- [x] Review: passed at e642933
- [x] CI green at e642933 (the jobs a pull request runs)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
