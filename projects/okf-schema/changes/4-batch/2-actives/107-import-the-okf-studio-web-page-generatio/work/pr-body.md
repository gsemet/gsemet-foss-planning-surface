## Description

`okfreq generate-report` can now write two HTML reports from the installed Python package, with no Node and no browser needed to build them:

- `--html-single FILE`: one self-contained page with little detail, for a reader who does not know `okfreq` (a diagram of use cases, behaviours, code and tests with counts, a sentence per box, a table per area, one line per active requirement, and a short "how to read this page" panel).
- `--html-site DIR/`: a complete multi-page site (home, area, use case, behaviour and other-tier pages, search, History, Play, metro maps, and use case diagrams drawn in the reader's browser by a bundled Mermaid 12.4.1). It works from disk and offline, with relative links ending in `index.html`.

With no option the command writes the same three files as before and no HTML. Both HTML reports are built whole in memory before anything is written, so an unreadable bundle leaves existing HTML untouched. Files already in `DIR` are overwritten without a warning, and nothing is deleted. Both HTML reports ignore retired behaviours when deciding whether a use case is tested, so they can differ from the JSON and Markdown reports; the documentation says so.

Also in this change: new requirement SwRS-OKFSCHEMA-OKFREQ-016 with real markers and tests, docs, both agent skills, the shipped requirements guideline, the `showcase.py` example, `just requirements-report`, `.gitignore` entries and the feature map.

## Type of Change

- [x] New feature
- [x] Documentation update
- [ ] Bug fix
- [ ] Breaking change
- [ ] Refactoring

## Checklist

- [ ] I have run `just preflight` and all checks pass
  - Not as one command: it was cut by a restart during `just test`. Its steps were run one by one at the working tree (format, lint, ty, mypy, requirements validate and lint, pytest with the 95% branch gate: 1666 passed, 12 skipped, 96.03%; refresh of examples, requirements report, docs build). A single run is still to be done at the pushed head.
- [x] I have added tests that prove my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Known gaps

- **UNVERIFIED:** the new assertions of `tests/test_acceptance_okfreq.py` (installed wheel, both options) were not run, since that test skips on Windows; they were only checked by hand on a disposable project.
- **UNVERIFIED:** comparison with the Studio's own site, and rendering in a browser (Search, History, Play, maps, Mermaid diagrams, reading without JavaScript), are not yet shown.
- The wheel grows from 278,317 to 1,991,488 bytes, mostly `mermaid.min.js`.

## Related Issues

None.
