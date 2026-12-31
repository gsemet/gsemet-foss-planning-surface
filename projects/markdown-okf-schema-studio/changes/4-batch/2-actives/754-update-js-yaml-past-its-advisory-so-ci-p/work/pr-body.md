## Summary

The dependency audit that CI runs on every pull request now fails on `js-yaml` 4.3.2, which has a high-severity advisory (GHSA-2xrw-5p2q-h55j, uncontrolled resource consumption). This updates it to 4.3.3, so the audit passes again.

## Deliverables

None: a one-version update in the lock file.

## Changes

- `package-lock.json`: `js-yaml` 4.3.2 to 4.3.3, within the range already required. No other dependency moves.
- `CHANGELOG.md`: one line under `## Unreleased`.

## Impacts

No visual change: a lock-file update only. Of the shipped packages, only the Copilot canvas plugin carries `js-yaml`; the VS Code extension and the embedded Studio do not.

## Blast radius

One patch version of one transitive dependency; a plain `git revert` restores the previous lock file.

Grade: 1

## Test plan

- [x] New or changed tests: none, a lock-file update; the existing audit step is the check that failed before
- [x] Requirements: No behaviour change
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed and both `npm audit` runs report 0 vulnerabilities, at 2dd36a9
- [x] Review: approved (committed as 2dd36a9)
- [x] CI green at 2dd36a9

🤖 Generated with [Claude Code](https://claude.com/claude-code)
