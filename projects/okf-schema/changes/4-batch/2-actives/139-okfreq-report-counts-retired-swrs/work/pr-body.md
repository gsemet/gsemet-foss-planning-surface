## Description

In the `okfreq` JSON and Markdown reports, a use case (StRS) could read "missing" although its behaviours in force are covered: a replaced behaviour with no test counted against it, and the test of a behaviour exempt from markers was ignored.

- A retired requirement (`superseded`, `deprecated`, `archived`) is left out of use-case decisions, coverage targets, totals, scopes, missing lists and exemptions. It keeps its record in `requirements`.
- In `linked-swrs` and `linked-swrs-and-validation-test`, an exempt SwRS with a test that counts is `covered` for its use case. `linked-swrs-and-acceptance-paths` does not change.
- The state of a use case is now the same in the HTML, JSON and Markdown reports. `format_version` stays 3.
- `okfkb` and `okf-schema` no longer end with a `UnicodeEncodeError` traceback when redirected or piped output prints a file name that is not valid Unicode.

## Type of Change

- [x] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [ ] I have run `just preflight` and all checks pass
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings
- [ ] Review

## Known gaps

- On an interactive Windows console, a file name that is not valid Unicode still ends in a traceback. This was already so in 0.23.0.
- `okfkb update` and `okf-schema index` still fail when writing `index.md` for a concept with such a name. This was already so in 0.23.0.
- **UNVERIFIED:** behaviour on macOS and on an interactive console.
