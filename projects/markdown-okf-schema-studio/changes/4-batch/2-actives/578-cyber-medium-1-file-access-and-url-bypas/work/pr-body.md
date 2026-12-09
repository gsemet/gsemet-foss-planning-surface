## Summary

A document opened in the Studio must not be able to put live markup or a script URL into a page, or read a file it should not reach. This change closes the first set of such gaps found by a security review: a `$` in a status message copying the page, disguised `javascript:` URLs in the HTML export, and schema `$ref` references leaving the schema folder. The PlantUML JAR gaps follow in later commits of this pull request.

## Deliverables

Page splices (replay of every vector through the shipped pipeline, parse5 8.1.1):

| Vector | Reaches the page |
| --- | --- |
| `<meta>` content holding `</head>`, `<body>` or `</body>` plus `<img>` | no |
| comment holding `</head>`, `<body>`, or a trailing `</body>` | no |
| five extra attribute and comment forms | no |

No vector reaches the page, so the four splices are unchanged and guarded by end-to-end tests.

## Changes

- `setPreviewStatus` inserts the status markup by slicing at the end of the body start tag, so a `$'`, `` $` `` or `$&` in a diagnostic stays plain text. Other `replace` calls of `src/core/preview/` and `src/session/` were audited; `reuseNonce` now uses a callback.
- HTML export: `isScriptUrl` removes tab, LF and CR and trims leading control characters before testing the scheme; SMIL `to`, `from`, `by` and each `values` item are checked.
- Schema `$ref`: absolute paths and references whose real path leaves the schema folder are refused (new `realpath` on the `SchemaFiles` port); the node becomes a reference to the schema root and one warning row is shown, also from the cache.
- Requirements: TRUST-011 S3, LIFE-059 S7, TOOLBAR-136 S4, FMSCHEMA-023 S11; known issue removed from FMSCHEMA-023 and -024.

## Impacts

No visual change for ordinary documents. A schema reference leaving the schema folder is no longer read and shows a warning row.

## Blast radius

Grade: 2. Shared export, status and schema-resolution code; a revert restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code; the page-build tests pass there as guards)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` passed (15 steps)
- [ ] Review
- [ ] CI green

## Known gaps

- The PlantUML sections, the changelog line and the log entry are not in this round yet.
