## Description

In the `okfreq` JSON and Markdown reports, a use case (StRS) could read "missing" although its behaviours in force are covered: a replaced behaviour with no test counted against it, and the test of a behaviour exempt from markers was ignored.

- A retired requirement (`superseded`, `deprecated`, `archived`) is left out of use-case decisions, coverage targets, totals, scopes, missing lists and exemptions. It keeps its record in `requirements`.
- In `linked-swrs` and `linked-swrs-and-validation-test`, an exempt SwRS with a test that counts is `covered` for its use case. `linked-swrs-and-acceptance-paths` does not change.
- The state of a use case is now the same in the HTML, JSON and Markdown reports. `format_version` stays 3.
- `CHANGELOG.md` is regenerated from the commit subjects by `just preflight`; its unreleased lines now read as the commits name them.
- `okfkb` and `okf-schema` no longer end with a `UnicodeEncodeError` traceback when redirected or piped output prints a file name that is not valid Unicode.

## Type of Change

- [x] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at 90df3d5)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings
- [x] Review (committed as 14822b7; 90df3d5 only regenerates `CHANGELOG.md`)

## Known gaps

- `marker_coverage.implemented`, `.tested` and `.validation_tests` in the JSON report still count the markers of retired requirements.
- On an interactive Windows console, a file name that is not valid Unicode still ends in a traceback. This was already so in 0.23.0.
- `okfkb update` and `okf-schema index` still fail when writing `index.md` for a concept with such a name. This was already so in 0.23.0.
- **UNVERIFIED:** behaviour on macOS and on an interactive console.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
