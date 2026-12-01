## Summary

On the published site, a few pages read badly: tables shrink to their content with centred headers and
wrap their short labels ("Chief of Staff", "1. Pick and grill"), the "Tested by" list of a scenario
card touches the card's border, the Requirements figures spread over three rows, and the "How it works"
diagram suggests that `@tests_req` follows `@implements_req`. How we ship follows one past release
hour by hour instead of showing the steps of a release, and How we test has a column ("Where") that
repeats the page and calls its level "Simulated bench". This PR retouches all six.

## Deliverables

- **Tables of every page.** A table spans its column, its headers sit on the left, its cells are
  padded, and a table whose first column holds only short text (30 characters or fewer, no image)
  keeps those labels on one line. A table wider than the column scrolls in its own box, not the page.

  ```mermaid
  flowchart LR
    md[Markdown page] --> render[renderMarkdownBody]
    render --> pass[table pass]
    pass -->|wraps| wrap["div.table-scroll"]
    pass -->|short first column| cls["table.short-labels"]
  ```

- **How we ship.** The 1.6.1 swimlane and its table of times give way to a generic figure of the
  steps of a release (two steps, five boxes, who acts in each) and a two-item list.
- **How we test.** The "Where" column goes (its files are now named in the level sections) and the level
  is called "Simulated VS Code host" on the page, in its figure, in CONTRIBUTING, in the glossary and in
  the guideline.
- **Requirements home.** Ten figures, in two rows of five at the width of the screenshots; the diagram
  places `@implements_req` on the code, `@tests_req` on a SwRS scenario and on a StRS path walked on the
  simulated VS Code host, and `@accepts_req` on a StRS path walked end to end in real VS Code.
- **Requirement pages.** The "Tested by" list keeps the side margin of the GIVEN / WHEN / THEN columns.

## Changes

- `test/site/siteTheme.ts`: the table rules (`width:100%`, left headers, cell padding, `.table-scroll`,
  no-wrap on `table.short-labels` first cells).
- `test/site/buildSite.ts`: `renderMarkdownBody` (the build's own pipeline, shared with the new layout
  test) and `markTables` (wrap once, mark short-label tables).
- `test/site/requirementsViewer/home.ts`, `viewer.css`: ten cards, the new diagram and hint, the Tested by
  padding.
- `docs/how-we-ship.md`, `images/how-we-ship/release-steps.svg` (new; `release-1-6-1.svg` removed),
  `docs/how-we-test.md`, `images/how-we-test/test-levels.svg`.
- Rename "simulated bench" to "simulated VS Code host" in `CONTRIBUTING.md`, the glossary (with a new
  entry), `requirements/guidelines/project.guidelines.md`, `.agents/skills/okfreq/SKILL.md` and one test
  message. The generic word "bench" stays.
- Requirements: SwRS CORE-069 (statement, S5, new S7), CORE-082 (S5) and CORE-086 (statement, new S5), all
  `proposed`; entry in `requirements/tiers/log.md`.
- Tests: `siteTheme.test.ts`, `home.test.ts`, `howWeTest.test.ts`, new `howWeShip.test.ts` and
  `siteLayout.browser.test.ts` (Playwright Chromium, run by the `viewer-graph` job).

## Impacts

Before and after screenshots: to come from the verification at the pushed head.

## Blast radius

Grade: **1**. Site build and documentation only (`test/site`, `docs/`, `images/`, requirements text); no
`src/` change. A plain `git revert` restores the previous site.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: CORE-069, CORE-082 and CORE-086 updated, markers in code and tests, `just requirements-update` leaves no diff
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check`, `just requirements-lint`, `just release-notes-check`, `just ci-viewer-graph`, `just preflight` (static stage on Windows)
- [ ] Review
- [ ] CI green

## Autonomous decisions

- The no-wrap rule is per table: the build marks a table `short-labels` only when every first-column body
  cell is text (inline code, emphasis and links count) of at most 30 characters; every other table wraps
  as before. The site renders 104 Markdown files and many have long first cells.
- A wide table scrolls in a `div.table-scroll` that the build adds around each Markdown table.
- The cell padding is `.3rem .75rem .3rem 0`, set in the site stylesheet.
- How we ship keeps a two-item numbered list under the figure, in the owner's words.
- The rename to "Simulated VS Code host" also covers CONTRIBUTING, the glossary, the guideline line, the
  okfreq skill note and a test message; past entries of the requirements log are not rewritten.

## Known gaps

- None known.

## Internal references

- CR-531 site, batch 11.
