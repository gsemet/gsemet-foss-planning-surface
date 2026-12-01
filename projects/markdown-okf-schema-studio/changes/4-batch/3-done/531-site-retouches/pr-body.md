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

Before is the previous version of the site, after is this PR's head; same pages, same 1128 px window unless noted.

| Page, region | Before | After |
| --- | --- | --- |
| How we ship, top of the page: tables and introduction | ![How we ship, top of the page: tables and introduction, before](./S1-before.png) | ![How we ship, top of the page: tables and introduction, after](./S1-after.png) |
| How we ship, the release section | ![How we ship, the release section, before](./S2-before.png) | ![How we ship, the release section, after](./S2-after.png) |
| How we test, the table and the figure | ![How we test, the table and the figure, before](./S3-before.png) | ![How we test, the table and the figure, after](./S3-after.png) |
| How we test at 420 px wide: the table scrolls in its box | ![How we test at 420 px wide: the table scrolls in its box, before](./S4a-before.png) | ![How we test at 420 px wide: the table scrolls in its box, after](./S4a-after.png) |
| Contributing, the layers table: the common style on another page | ![Contributing, the layers table: the common style on another page, before](./S4b-before.png) | ![Contributing, the layers table: the common style on another page, after](./S4b-after.png) |
| Requirements home, how it works: the hint and the diagram | ![Requirements home, how it works: the hint and the diagram, before](./S5-before.png) | ![Requirements home, how it works: the hint and the diagram, after](./S5-after.png) |
| Requirements home, the figures | ![Requirements home, the figures, before](./S6-before.png) | ![Requirements home, the figures, after](./S6-after.png) |
| A requirement page, the Tested by lists | ![A requirement page, the Tested by lists, before](./S7-before.png) | ![A requirement page, the Tested by lists, after](./S7-after.png) |
| Home page, a README picture table (it is not broken) | ![Home page, a README picture table (it is not broken), before](./S8-before.png) | ![Home page, a README picture table (it is not broken), after](./S8-after.png) |
| Comparison page, a table with long first-column labels (they still wrap) | ![Comparison page, a table with long first-column labels (they still wrap), before](./S9-before.png) | ![Comparison page, a table with long first-column labels (they still wrap), after](./S9-after.png) |

## Blast radius

Grade: **1**. Site build and documentation only (`test/site`, `docs/`, `images/`, requirements text); no
`src/` change. A plain `git revert` restores the previous site.

## Test plan

- [x] New or changed tests (they fail on the previous code): `siteLayout.browser.test.ts` (7 tests, 5 non-guard ones fail on the previous site), `siteTheme`, `home`, `howWeTest` and `howWeShip` tests; the unit tests do not compile on the previous code, which lacks `markTables`, and 10 of 33 fail once it is stubbed (verified at add0b03)
- [x] Requirements: CORE-069, CORE-082 and CORE-086 updated, markers in code and tests, `just requirements-update` leaves no diff, `just requirements-lint` passes (verified at add0b03)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`, naming this PR
- [x] Local gates: `just check` and `just ci-viewer-graph` pass at add0b03; `just preflight` (static stage on Windows) passed at fb425d0, the commit before the changelog line, and was not run again at add0b03 (see Known gaps)
- [x] Review: the round at fb425d0 and the changelog line at add0b03 are approved; every acceptance criterion is verified at add0b03
- [x] CI green at add0b03: checks, report, static, static-windows, viewer-graph, visual and visual-2 pass; the heavy jobs (integration, acceptance, stress) run on `main`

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

- `just preflight` was not run again at add0b03; that commit changes only the changelog line, and CI `static` and `static-windows` pass at that head.
- The heavy jobs (integration, acceptance, stress) do not run on a pull request; they run on `main`.

## Internal references

- CR-531 site, batch 11.
