## Summary

The project checks its requirements with okf-schema. This moves it from 0.23.1 to [0.23.2](https://github.com/gsemet/okf-schema/releases/tag/v0.23.2), a bug-fix release with no change of command, option or report format, so that the checks run on the current release.

## Deliverables

| | Before | After |
| --- | --- | --- |
| Minimum version asked for (`requirements` group) | 0.23.1 | 0.23.2 |
| Locked version | 0.23.1 | 0.23.2 |
| Other locked packages | unchanged | unchanged |
| Requirements report (JSON) | reference | same, except generation date and tool version |

## Changes

- `pyproject.toml`: `okf-schema[diagrams]>=0.23.2`.
- `uv.lock`: refreshed with `uv lock --upgrade-package okf-schema==0.23.2`; the only changes are the okf-schema entry and the minimum version asked for it; no other package moves.

## Impacts

No visual change: okf-schema is a development tool and is not part of what ships. Neither of the two fixes of 0.23.2 has an effect seen here.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests: none needed, no behaviour of the extension changes
- [x] Requirements: no behaviour change; `just requirements-lint` passes and `just requirements-update` changes no file at b66873f32
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` passes (17 of 17 steps) and `uv lock --check` passes at b66873f32
- [x] Review: approved, committed as b66873f32
- [x] CI green at b66873f32, including the requirements site build and its Chromium tests

🤖 Generated with [Claude Code](https://claude.com/claude-code)
