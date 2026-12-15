## Description

`okfreq generate-report` can now write two HTML reports from the installed Python package, with no Node and no browser needed to build them:

- `--html-single FILE`: one self-contained page with little detail, for a reader who does not know `okfreq` (a diagram of use cases, behaviours, code and tests with named, counted links, a sentence per box, a line for any other tier under the diagram, a table per area, one line per active requirement, a sentence giving the number of retired requirements that are "not listed or counted", and a short "how to read this page" panel).
- `--html-site DIR/`: a complete multi-page site (home, area, use case, behaviour and other-tier pages, search, History, Play, metro maps, and use case diagrams drawn in the reader's browser by a bundled Mermaid 12.4.1). It works from disk and offline, with relative links ending in `index.html`.

With no option the command writes the same three files as before and no HTML. Both HTML reports are built whole in memory before anything is written, so an unreadable bundle leaves existing HTML untouched. Files already in `DIR` are overwritten without a warning, and nothing is deleted. Both HTML reports ignore retired behaviours when deciding whether a use case is tested, so they can differ from the JSON and Markdown reports; the documentation says so.

Also in this change: new requirement SwRS-OKFSCHEMA-OKFREQ-016 with real markers and tests, docs, both agent skills, the shipped requirements guideline, the regenerated unreleased section of `CHANGELOG.md`, the `showcase.py` example, `just requirements-report`, `.gitignore` entries and the feature map.

## Type of Change

- [x] New feature
- [x] Documentation update
- [ ] Bug fix
- [ ] Breaking change
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass
  - `just preflight` passed as one command at `25fb912`: 1686 passed, 12 skipped (coverage gate 95% met).
- [x] I have added tests that prove my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings (not claimed: not checked separately from the gate)

## Known gaps

None of these is a failure found; each is a check that was not run here and is left to someone else.

- **Left to the user on this PR:** the browser rendering of the site (Search, History, Play, metro maps, Mermaid diagrams, reading without JavaScript, wide and narrow widths) and the look of the single page (its diagram layout, including the link from Tests to Use cases, and the new label in `okfreq-authored-generated.svg`). The checks that read the files (links, ids, escaping, no private path) pass; nothing was drawn in a browser.
- No screenshot: none was captured in the environment that built this change, so there is no before/after picture to show; the user looks at the pages on the PR.
- **Left to the Linux/macOS CI:** `tests/test_acceptance_okfreq.py` (the installed wheel with both options) skips on Windows, where this change was built, so it was not run; it was only checked by hand on a disposable project.
- The comparison with the site of the OKF Studio web application (the project this report was ported from) was done on six pages by reading the text; the one difference it found that was not named (the order of the "Implemented in" and "Tested by" lists) is fixed: both lists are now sorted, with a test.
- The wheel grows from 278,317 bytes to about 2 MB (1,992,466 bytes when built from the pushed head on Windows; the exact size moves with the build), mostly `mermaid.min.js`.
