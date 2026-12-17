## Summary

The home page of the requirements site explains how a requirement is anchored to its code and to its tests. Its example was the checkbox requirement, shown as plain text, and it printed "The marker could not be read from this file when the site was built." under every test excerpt, because a test marker ends with its scenario (`#S1`) and never matched the requirement id. The "How it works" diagram also mixed the requirements, the code and the tests in one tangle.

## Deliverables

- **A real example that shows Studio's own work.** The example is now the radio choice list, something Studio adds to Markdown. Its code excerpt comes from `src/core/render/radioGroups.ts` when that file holds a marker of the requirement, otherwise from the first listed file that does. Its test excerpt comes from the first listed test file that holds a marker.
- **Coloured excerpts.** Each excerpt is coloured by the renderer's own highlighter (no new dependency). The line that carries the marker sits on a tinted band that spans the whole line, also when the code scrolls sideways, and a gutter shows the file's real line numbers. The gutter is drawn by CSS, so copied text has no numbers.
- **No more apology sentence.** A marker matches when its token is the id, or the id followed by `#` and a fragment. An excerpt whose file is missing, unreadable or without marker is left out: no caption, no code, no text. The introduction names only what is shown.
- **A three-row diagram.** Requirements (StRS, SwRS, cross-cutting rules), Code, and Tests (path test, acceptance test, scenario test), each row with its label. The links, their meanings, the box texts and the site's style stay the same.

Screenshots of the example and of the diagram, before and after, are listed in Impacts once captured.

## Changes

- `test/site/requirementsViewer/model.ts`: the example requirement and the preferred code file.
- `test/site/requirementsViewer/home.ts`: marker reading, excerpt choice, highlighting through `highlightCodeBlocks`, the three-row `diagram()`.
- `test/site/requirementsViewer/viewer.css` and `write.ts`: rules scoped to `.req-example` (band, gutter, token colours generated from `codeColorRules`) and the row-label class.
- Tests: `home.test.ts`, `search.test.ts`, `siteLayout.browser.test.ts` and a small helper `realExample.ts` that reads the real requirement's file lists.
- The scenarios of the home page requirement and its Verification notes, and a dated entry in the requirements log.

The existing test "marker snippets come from the repository files and fall back to the path" asserted the sentence this change removes. Its intent changed, so its assertion changed with it: an unreadable excerpt is now left out.

## Impacts

Visible on the published requirements site only: the home page. No change to the extension, the preview or its code blocks.

## Blast radius

Grade: **1**. The change is confined to the site generator under `test/site/` and to the text of one requirement; a plain `git revert` restores the previous page.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change (the site is not part of the shipped extension)
- [x] Local gates at `4bffc55`: `just check` passed (unit, contracts, security, boundaries, requirements lint); `just ci-viewer-graph` passed on the working tree before the commit
- [x] Review: approved at `b7f196e` (round 2), committed as `4bffc55`
- [ ] CI green
