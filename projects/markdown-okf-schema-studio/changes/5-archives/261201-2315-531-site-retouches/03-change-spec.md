# Six site retouches: How we ship, How we test, Requirements

Short name: `site`. Repository: `gsemet/markdown-okf-schema-studio`. Base: `origin/main` `0e7bcf5f`,
not stacked. Facts read at `0e7bcf5f` (the parts quote `b9b29c5a` and `6b1dd90d`; every fact below
was read again at `0e7bcf5f`). No GitHub issue. Revised after `work/critic-1.md` and the rulings of
`02-answers.md` item 7.

## Goal

A visitor of the published site reads the How we ship, How we test and Requirements pages without
layout faults: tables span their column with left headers and unbroken short labels, the Tested by
list of a scenario card has its margin, the figures make two rows of five. How we ship shows the
steps of a release instead of the 1.6.1 timings. How we test has a simpler table and names its
level "Simulated VS Code host". The Requirements home shows where `@tests_req` and `@accepts_req`
sit, instead of a `@tests_req` box that seems to follow `@implements_req`.

## Decisions

From `02-answers.md` (owner, 2026-11-27 and 2026-12-01; Chief of Staff, item 7):

1. One CR, one PR, one round of screenshots (`site-group-Q1`).
2. The **Known issues** card goes; ten cards remain, two rows of five at the screenshot's width
   (`site-cards-Q1`). The behaviour pages keep their "Known limits" list.
3. The "How it works" diagram gets a `@tests_req` box on the SwRS (a test of any level: unit, contract,
   simulated VS Code host or integration, checks one scenario of the behaviour), a `@tests_req` box on
   the StRS (a test walks a path of the use case on the simulated VS Code host, faster) and an
   `@accepts_req` box on the StRS (a test walks the path end to end in real VS Code) (`site-diag-Q1`).
4. A new generic figure of the release steps replaces the 1.6.1 swimlane and the table of times; the
   introduction drops "one real release, 1.6.1" (`site-ship-Q1`). "What the release taught us" stays
   as it is, except its opening words: "The same afternoon" becomes "After release 1.6.1" (item 7).
   The figure may draw the owner's two steps as five boxes, grouped so that the two steps are
   visible; the list below it keeps the owner's two items (item 7).
5. How we test loses its **Where** column; "Simulated bench" becomes "Simulated VS Code host" wherever
   it names the level (`how-test-Q1`).
6. Chief of Staff, no objection from the owner: the common table style changes on every page (full
   width, left headers, short first-column labels do not wrap); the Tested by list gets the inner
   margin of the GIVEN / WHEN / THEN columns.

Taken in this specification, to list under "Autonomous decisions" in the PR body:

7. **The no-wrap rule is per table, not per page.** The site renders README, CONTRIBUTING and every
   `.md` under `docs/` (`renderedMarkdownFiles()`, `test/site/buildSite.ts` line 242: 104 files at
   `0e7bcf5f`). Many of their tables have long first-column cells: up to 104 characters in
   `docs/user/comparison.md`, 88 in `docs/VISION.md`, 82 in `docs/release-evidence.md` and
   `docs/feasibility-source-mapping.md`, 68 in `docs/security-evidence.md`, 53 to 64 in
   `docs/user/open-studio.md` and `docs/demo-video/guidelines/*.md`. A page-wide no-wrap would put
   those on one line and squeeze the other columns. So the build gives a table the class
   `short-labels` only when **every** first-column body cell is text only (no image; inline code,
   emphasis and links count as text) and its trimmed text is at most **30 characters**. The no-wrap
   CSS targets `table.short-labels` only; every other table wraps as it does today. 30 leaves room
   above the short labels of How we ship and How we test ("Real VS Code integration", 24; "1. Pick
   and grill", 17). The requirements home's area and retired tables (`.req-table`, written by
   `home.ts`) carry the class too: their first cells are area titles (the longest, "Edition palette
   and slash menu", is 30 characters) and lifecycle names. The scenario tables of the behaviour pages
   (`.scn-table`) never carry it: their first cells are long sentences (for example SwRS DIAG-053 S8).
8. **A wide table scrolls in its own box.** Today `table{display:block;overflow-x:auto}` is what lets a
   wide table scroll, and it is also what keeps a table at its content width. The table becomes a real
   table (`width:100%`) and the scroll moves to a wrapper: the build wraps each table of a Markdown
   page in `<div class="table-scroll">`; the viewer's tables already sit in `.req-table-wrap` or
   `.scn-table`, which scroll.
9. **Cell padding.** Today no rule sets a cell padding or border: the browser defaults apply (2 px
   spacing, 1 px padding). `border-collapse:collapse` removes the spacing, so the site sets
   `th,td{padding:.3rem .75rem .3rem 0;vertical-align:top}` in `SITE_CSS`, enough to keep two columns'
   text apart. The viewer's `.req-table` and `.scn-table` cell rules, more specific, still win.
10. **The How we ship release section keeps a short list under the figure.** The two steps in the
    owner's words, as a numbered list, so the text says what the figure draws; no time, no table.
11. **The "Simulated VS Code host" rename covers every text that names the level**: besides the four
    places of decision 5, the line of `requirements/guidelines/project.guidelines.md` "Benches", the
    project's Studio note in `.agents/skills/okfreq/SKILL.md` and a test message of
    `test/build/checkMarkers.test.ts`. The generic word "bench" (the glossary entry **Bench**, the
    guideline section "Benches", "on any bench", the card note "on the bench of its product") stays.
    Past entries of `requirements/tiers/log.md` are not rewritten.

## What changes

### 1. Common table style (every page)

- `test/site/siteTheme.ts`, `SITE_CSS` (line 68): `table{display:block;max-width:100%;overflow-x:auto}`
  becomes a real table that takes the full width (`width:100%`, `border-collapse:collapse`), with
  `th{text-align:left}`, the cell padding of decision 9, a `.table-scroll{max-width:100%;overflow-x:auto}`
  wrapper rule and the no-wrap rule
  `table.short-labels td:first-child,table.short-labels th:first-child{white-space:nowrap}`.
- `test/site/buildSite.ts`: one exported function, for example
  `renderMarkdownBody(source, relativeSource, relativeOutput): Promise<string>`, does what
  `renderMarkdown` (line 135) does before it writes: `renderMyst`, the error check, `clipVideos`,
  `rewriteRenderedLinks`, and then the table pass. `renderMarkdown` calls it and writes the page;
  test 2 calls it, so the test and the build share one pipeline. The table pass (in the parse5 pass
  of `rewriteRenderedLinks` or in its own exported function, for example `markTables(html)`):
  - wraps each `<table>` in `<div class="table-scroll">`, once (a table already in such a wrapper is
    not wrapped again);
  - adds the class `short-labels` to a table under the rule of decision 7 (first-column body cells,
    `<tbody>` rows or rows after the header row; the header cell does not count).
  Marker: `@implements_req SwRS-MDOKFSTUDIO-CORE-086` on the table pass.
- `test/site/requirementsViewer/home.ts`: the two `<table class="req-table">` (lines 132 and 136)
  become `class="req-table short-labels"`.
- The gallery and video pages hold no `<table>` (checked at `0e7bcf5f`); they are unchanged.

### 2. How we ship: the release steps (`docs/how-we-ship.md`)

- Introduction (line 5): "This page describes the workflow as it runs today, then follows one real
  release, 1.6.1, from the first merge to the Marketplace." becomes "This page describes the workflow
  as it runs today, then the steps of a release, from the last change to the Marketplace." (wording
  may vary; no "1.6.1" in the sentence). The second paragraph ("17 changes and 2 releases (1.6.0 and
  1.6.1)") is a past fact and stays.
- Section "## Release 1.6.1, hour by hour" (lines 63 to 83) becomes "## How a release ships": one lead
  sentence, the new figure `![...](../images/how-we-ship/release-steps.svg)` with an alternative text
  that names the two steps and their actions, then a numbered list of two items in the owner's words:
  1. The work is done with the Chief of Staff; at its end a release change request writes the release
     notes and presents them to the owner.
  2. The owner approves; CI makes the release; the agent monitors it and watches its effect on the
     Marketplace.
  The table of times, the paragraph "In numbers: ..." and the 1.6.1 paragraph go.
- "## What the release taught us" (line 85 on): only its opening words change, "The same afternoon,
  two remarks of the owner became ..." becoming "After release 1.6.1, two remarks of the owner became
  ..." (line 87; decision 4). The rest of the section is not touched.
- New figure `images/how-we-ship/release-steps.svg`, hand-written like
  `images/how-we-test/test-levels.svg`: the cream palette of that figure (fill `#e4e0d8`, stroke
  `#8a857c`, ink `#2b2a27`, the same font stack), a `<title>`, a `<desc>`, `role="img"` and
  `aria-labelledby`. It draws five boxes left to right, with who acts, in two labelled groups (two
  bands or frames) numbered like the list below the figure:
  - **Step 1, "Work with the Chief of Staff"** (boxes 1 and 2):
    1. Work with the Chief of Staff: change requests land on `main` (agents; the owner merges).
    2. Release change request: the release notes (and the announcement) written and shown to the owner
       in the version pull request (Chief of Staff).
  - **Step 2, "Approve, release, monitor"** (boxes 3 to 5):
    3. The owner approves: merges the version pull request (owner).
    4. CI releases: tag, GitHub release, Marketplace and Open VSX, site (CI).
    5. The agent monitors the release run and watches its effect on the Marketplace (agent).
  The `<desc>` names both groups with "Step 1" and "Step 2" and the boxes of each. No date, no time,
  no version number. The words follow `.agents/guidelines/release-process.guidelines.md` (line 7:
  "The merge of that pull request publishes everything; after it the release is only monitored").
- `images/how-we-ship/release-1-6-1.svg` is deleted: `docs/how-we-ship.md` is its only user at
  `0e7bcf5f` (`git grep release-1-6-1`).
- `test/site/buildSite.ts`, `SIMPLE_CARDS["docs/how-we-ship.md"]` (lines 167 and 168): the card line
  "The workflow, followed through one real release" and the description "..., followed through one
  real release." no longer speak of one real release (for example "The workflow, from idea to
  Marketplace" and "How one owner and a team of AI agents in Claude Code ship Markdown OKF-Schema
  Studio, from idea to Marketplace.").

### 3. How we test: the table and the level name

- `docs/how-we-test.md`, table "Which test proves which requirement" (line 47): the **Where** column
  goes; the header becomes `| Test level | Command | CI job, when | Proves | Marker |`. The row
  "Simulated bench" (line 53) becomes "Simulated VS Code host".
- The section heading `### Simulated bench` (line 122) becomes `### Simulated VS Code host`; line 40
  ("and the simulated bench") and line 273 ("the Chromium tests of the simulated bench") say
  "simulated VS Code host". The section names the files that the removed column named and its text
  does not cover yet: `test/page/tableBreakout.test.ts`, `test/page/codeBlockBreakout.test.ts`, the
  `*.browser.test.ts` files of `test/site/requirementsViewer` and `test/site`, and the new
  `test/site/siteLayout.browser.test.ts` (test 2 below).
- Every folder the column held stays named in a code span elsewhere on the page (the level sections
  name `test/build`, `test/core`, `test/host`, `test/host-memory`, `test/host-vscode`,
  `test/node-services`, `test/page`, `test/session`, `test/site`, `sphinx/tests`, `test/security`,
  `test/visual`, `test/integration`, `test/shared`); `test/site/howWeTest.test.ts` ("How we test
  names every test folder") guards it.
- `images/how-we-test/test-levels.svg`: the box text "Simulated bench" (line 69) and the three
  mentions in its `<desc>` (line 3) become "Simulated VS Code host"; the box is widened or the font
  reduced only if the text no longer fits (240 px box, 15 px bold).
- `CONTRIBUTING.md` line 143, `.agents/glossary/common.md` lines 7, 14 and 99,
  `requirements/guidelines/project.guidelines.md` line 180, `.agents/skills/okfreq/SKILL.md` line 361,
  `test/build/checkMarkers.test.ts` line 329 (message): "simulated bench" becomes "simulated VS Code
  host" (decision 11). The glossary gains the entry **Simulated VS Code host**: the test level that
  runs the preview page or a site page in Playwright Chromium against a mock host, with no VS Code
  window, on every pull request (jobs `visual`, `visual-2`, `viewer-graph`); the **Bench** entry
  cites it.
- No marker verb, no bench rule and no command changes: the guideline line keeps its meaning.

### 4. Requirements home: ten cards (`test/site/requirementsViewer/home.ts`)

- `renderStats`: the card `known issues in N SwRS` (line 124) goes. Ten cards remain, in today's
  order. `.req-stats` keeps `repeat(auto-fill,minmax(190px,1fr))`: at the screenshot's width (a
  1128 px wide window, the evidence `requirements-cards.png`) that is two rows of five. Other widths
  are not constrained (decision 2: "at the screenshot's width").
- `RequirementsStats.knownIssues` and `swrsWithKnownIssue` (`model.ts`) stay: `model.test.ts` checks
  the count and the behaviour pages use the notes.

### 5. Requirements home: where each marker sits (`home.ts`, `diagram()`, lines 19 to 41)

- The four boxes in a row and the arrow from Code to Test go. The diagram shows:
  - **StRS** (use case), **SwRS** (behaviour, derived from the StRS), the dashed box of cross-cutting
    rules cited with `depends_on`, as today;
  - **Code** `@implements_req`: the source that produces the behaviour, its arrow pointing at the SwRS;
  - **Test** `@tests_req` at the SwRS: "a test of any level (unit, contract, simulated VS Code host or
    integration) checks one scenario of the behaviour";
  - **Test** `@tests_req` at the StRS: "walks a path of the use case on the simulated VS Code host
    (faster, every pull request)";
  - **Acceptance test** `@accepts_req` at the StRS: "walks the path end to end in real VS Code (push to
    `main`)".
  Each marker box's arrow points at the requirement whose identifier it carries; no arrow joins two
  marker boxes. Each marker is one SVG `<text>` element of its box (class `mono`, as today). A
  suggested layout: StRS and SwRS on the top row with Code to the right of SwRS; the two StRS boxes
  under StRS; the SwRS `@tests_req` box under SwRS; the cross-cutting box beside it. The coder may
  choose another layout that keeps these arrows and stays readable at 960 px and when scaled down to a
  phone width.
- The `<title>` stays; the `<desc>` names the five boxes and the three markers with what each says.
- The hint above the diagram (line 167, "A use case is refined into behaviours, ...") names the three
  markers: `@implements_req` where the code produces a behaviour; `@tests_req` with a SwRS scenario in
  a test of any level; `@tests_req` with a StRS path on a walk on the simulated VS Code host;
  `@accepts_req` with a StRS path on a walk end to end in real VS Code. The source of these words is
  `requirements/guidelines/project.guidelines.md`, "Benches".
- `viewer.css`, `.req-diagram`: a class for the marker boxes if they get their own look; nothing else.

### 6. Requirement pages: Tested by margin (`viewer.css`)

- `.scn-tests{margin-top:10px}` (line 242) gets the side padding of `.gwt div` (`14px`, line 138) and
  a bottom padding, so the "Tested by" heading, the file paths and the `UNIT` tags keep 14 px from the
  card's left and right borders. `.files li` elsewhere (the "Where" panel) is unchanged. `pages.ts`
  does not change.

### Size and layering

All touched files stay far under the 800-line ratchet (`home.ts` 181, `buildSite.ts` 289,
`siteTheme.ts` 85, `viewer.css` 242). Site code lives under `test/site`; no `src/` change. No new
dependency (`playwright-core` and `parse5` are already used there).

### Documentation and release notes

- `CHANGELOG.md`, `## Unreleased`: one line, for example "On the published site, tables take the full
  width with their headers on the left, How we ship shows the steps of a release, How we test has a
  simpler table and calls its simulated level the simulated VS Code host, and the Requirements home
  shows where `@tests_req` and `@accepts_req` sit (CR-<n> site, PR #<n>)".
- The writing skill does not change: no rendered syntax changes.

## Requirements

Rules: `requirements/guidelines/requirements.guidelines.md` and
`requirements/guidelines/project.guidelines.md` ("During a change"). Every touched requirement is
`proposed` (SwRS CORE-069, CORE-082, CORE-086; their StRS CORE-008 is `proposed` and not touched); no
approved requirement changes.

- **SwRS-MDOKFSTUDIO-CORE-069** (`test/site/requirementsViewer/home.ts`):
  - Statement and `description`: "draws the chain from use case to test" becomes "draws the chain
    from use case to test and where each marker sits: `@implements_req` in the code, `@tests_req` with
    a SwRS scenario in a test of any level, `@tests_req` with a StRS path on the simulated VS Code host
    and `@accepts_req` with a StRS path in real VS Code".
  - New scenario **S7 (nominal): Where each marker sits**, declared in `scenarios:`. GIVEN the site
    built, with or without a report; WHEN a reader reads "How it works"; THEN the diagram shows the
    StRS, the SwRS derived from it, the cross-cutting rules, the code with `@implements_req` pointing at
    the SwRS, a `@tests_req` box at the SwRS saying a test of any level (unit, contract, simulated VS
    Code host or integration) checks one scenario, a `@tests_req` box at the StRS saying a test walks a
    path on the simulated VS Code host, and an `@accepts_req` box at the StRS saying a test walks the
    path end to end in real VS Code; no arrow leads from the code to a test; the hint and the diagram's
    description name the three markers.
  - **S5** THEN: add "the figures hold ten cards and none counts the known issues".
  - Verification notes: the new and changed tests (tests 1 and 2).
- **SwRS-MDOKFSTUDIO-CORE-082** (`test/site/requirementsViewer/pages.ts`, `viewer.css`): **S5** THEN
  adds "the Tested by list keeps the side margin of the GIVEN, WHEN and THEN columns inside the
  card". Verification notes: test 2. The existing marker in `pages.ts` (line 219) stays.
- **SwRS-MDOKFSTUDIO-CORE-086** (`test/site/siteTheme.ts`, `test/site/buildSite.ts`):
  - Statement and `description` add: "and every table SHALL span the width of its column with its
    headers aligned left, scrolling in its own box when it is wider than the column".
  - New scenario **S5 (nominal): A table of a page**, declared in `scenarios:`. GIVEN a table of a page
    written from Markdown whose first-column labels are all short text (the "Who does what" table of
    How we ship), a table with a long first-column label (the feature table of
    `docs/user/comparison.md`), and the area table of the requirements home; WHEN shown in a 1128 px
    wide window; THEN each spans the width of its text column with its headers aligned left; in the
    short-label tables each first-column label ("Chief of Staff", "Release driver", "1. Pick and
    grill", an area title) fits on one line; a long first-column label, a first-column cell holding an
    image and the cells of a scenario table wrap; and in a 420 px wide window a table wider than the
    column scrolls in its own box while the page does not scroll sideways.
  - Verification notes: tests 2 and 3.
- Markers: `@tests_req SwRS-MDOKFSTUDIO-CORE-069#S7` and `#S5`, `@tests_req
  SwRS-MDOKFSTUDIO-CORE-082#S5`, `@tests_req SwRS-MDOKFSTUDIO-CORE-086#S5` on the tests below;
  `@implements_req SwRS-MDOKFSTUDIO-CORE-086` on the table pass of `buildSite.ts`. At most 3 IDs per
  marker block.
- `requirements/guidelines/project.guidelines.md` line 180: the wording of decision 11 only.
- `just requirements-update` (no diff after it) and a dated entry in `requirements/tiers/log.md`:
  "Changed: SwRS-MDOKFSTUDIO-CORE-069 (statement, S5, new S7), SwRS-MDOKFSTUDIO-CORE-082 (S5),
  SwRS-MDOKFSTUDIO-CORE-086 (statement, new S5); the level "simulated bench" is renamed "simulated VS
  Code host" in project.guidelines.md, with no change of rule. All `proposed`, no approved requirement
  touched." with the reason: the six site retouches of CR-<n> site.

## Tests

Each check below fails at `0e7bcf5f` unless it is marked **guard**: a guard passes at the base too
and protects what already works from the new rules (it is not counted as proof of the change).

1. `test/site/requirementsViewer/home.test.ts`:
   - new test "home: the diagram shows where each marker sits" (`@tests_req
     SwRS-MDOKFSTUDIO-CORE-069#S7`): with and without a model, among the `<text>` (and `<tspan>`)
     elements of the `<svg>`, not the raw SVG string (the `<desc>` also names the markers), exactly one
     reads `@implements_req`, two read `@tests_req` and one reads `@accepts_req`; the box texts hold
     "any level", "simulated VS Code host" and "end to end in real VS Code"; the `<desc>` names
     `@accepts_req`; the hint above names the three markers.
   - "home: the cards of paths, StRS covered and scenarios, and the area columns" (S5): ten
     `class="req-stat"` and no "known issues in".
   - "home: layers, areas, sections and figures" keeps its checks; its SVG check now also requires
     `@accepts_req`.
2. New `test/site/siteLayout.browser.test.ts`, in Playwright Chromium like
   `test/site/videoGallery.browser.test.ts` (skipped with a message when no Chromium starts, unless
   `STUDIO_REQUIRE_CHROMIUM=1`), added to `test:viewer-graph` in `package.json` so the `viewer-graph`
   job runs it. Main pages are built with `pageDocument` around `renderMarkdownBody` (section 1) of the
   real Markdown files, so the test runs the build's own pipeline:
   - CORE-086 S5, in a 1128 px window:
     - How we ship: the "Who does what" table carries `short-labels`; its width equals the width of
       `main`'s content box (within 1 px); every `th` has `text-align: left` (computed); the cells
       "Chief of Staff", "Release driver" and "1. Pick and grill" are one line high (their height
       equals the "Owner" cell's).
     - `docs/user/comparison.md`: its feature table spans `main` and does not carry `short-labels`;
       its 104-character first cell is more than one line high; the page does not scroll sideways.
     - **guard**: the README's Cream / Dark picture table does not carry `short-labels` and its images
       stay within the column.
     - **guard**: the requirements home's area table spans `.req-table-wrap` (`.req-table` already has
       `width:100%`) and its area titles are one line high.
   - CORE-086 S5, in a 420 px window: the How we test table (the real `docs/how-we-test.md`) is wider
     than its `.table-scroll` box, that box scrolls, and `document.documentElement.scrollWidth` equals
     the window width.
   - CORE-082 S5: a behaviour page with a scenario that has a Tested by list (the fixture model of
     `test/site/requirementsViewer/fixture.ts` with its trace), with `SITE_CSS` and `viewer.css`, its
     card open: the left edge of the "Tested by" text and of the first file path equals the left edge
     of the GIVEN column's text (within 1 px), and the right edge of the last `UNIT` tag is at least
     13 px from the card's right border.
   - CORE-069 S5: the requirements home with the fixture model and its trace, in a 1128 px window:
     the ten cards sit in two rows of five (two distinct `top` values, five cards each).
3. `test/site/siteTheme.test.ts` (`@tests_req SwRS-MDOKFSTUDIO-CORE-086#S5`, a new test):
   - `SITE_CSS` has no `table{display:block`, has `width:100%` on `table`, `th{text-align:left`, the
     cell padding, the `.table-scroll` rule and a `white-space:nowrap` rule whose selector targets
     `table.short-labels` only;
   - the table pass, on fragments: a table whose first-column body cells are short text (including
     one with inline code) is wrapped once and marked `short-labels`; a table with one first-column
     cell of 31 characters or more is wrapped and not marked; a table whose first-column cell holds an
     image is not marked; a fragment already wrapped is not wrapped again; a fragment with no table is
     unchanged.
   - Line 86 of the existing test "the stylesheet keeps wide content and the breadcrumb inside the
     page" (CORE-086 S1/S2) asserts `SITE_CSS.includes("table{display:block;max-width:100%;overflow-x:auto}")`.
     It is the one rule this change removes on purpose: that line becomes an assertion of the
     `.table-scroll{max-width:100%;overflow-x:auto}` rule, so the test still holds wide content inside
     the page.
4. `test/site/howWeTest.test.ts`, new test "How we test has no Where column and names the simulated VS
   Code host": the table's header row is `| Test level | Command | CI job, when | Proves | Marker |`,
   the page has a row and a `###` heading "Simulated VS Code host", and no "Simulated bench" or
   "simulated bench". **Guard**: the existing tests (every test folder named, the diagram's title,
   description and alternative text) pass unchanged.
5. New `test/site/howWeShip.test.ts`, in the shape of `howWeTest.test.ts` (the link check may be
   shared through a small helper module of `test/site/`): every relative link and image of
   `docs/how-we-ship.md` resolves from `docs/` (**guard**); `images/how-we-ship/release-steps.svg` has
   a non-empty `<title>`, and a `<desc>` that names "Step 1" and "Step 2"; the page shows it once with a
   non-empty alternative text; the page has no "hour by hour", no `release-1-6-1.svg` and no time table
   (no line starting `| Time`); the section "What the release taught us" starts "After release 1.6.1,
   two remarks of the owner". No requirement marker: no SwRS covers the text of this page.

## Acceptance criteria and how the Verifier proves them

The Verifier works at the pushed head. The before state comes from a detached worktree of `0e7bcf5f`
(`just dev` first in each).

| # | Criterion | Proof |
| --- | --- | --- |
| AC1 | Tables span their column with left headers and padded cells; short first-column labels do not wrap; long ones still wrap; a wide table scrolls in its own box | test 2 (CORE-086 S5) and test 3 pass at the head; copied to the base their non-guard checks fail; screenshots S1, S3, S4, S6, S9 |
| AC2 | How we ship shows the grouped release steps figure and the two-item list, no times, no 1.6.1 in the introduction; "What the release taught us" changes only its opening words | test 5; `git diff 0e7bcf5f -- docs/how-we-ship.md` touches only the introduction sentence, the release section and the first words of line 87, which read "After release 1.6.1, two remarks of the owner"; screenshot S2 |
| AC3 | How we test has no Where column; "Simulated VS Code host" in the page, the figure, CONTRIBUTING, the glossary and the guideline line | test 4; `git grep -n -i "simulated bench" HEAD -- . ':!requirements/tiers/log.md'` prints nothing; screenshot S3 |
| AC4 | Requirements home: ten cards, two rows of five at 1128 px; the diagram places `@tests_req` on the SwRS and on the StRS and `@accepts_req` on the StRS | tests 1 and 2 (CORE-069 S5 and S7); screenshots S5 and S6 |
| AC5 | The Tested by list has the side margin of the GIVEN / WHEN / THEN columns | test 2 (CORE-082 S5); screenshot S7 |
| AC6 | No regression | every existing test passes; `git diff 0e7bcf5f..HEAD -- test/` removes or weakens no assertion except two allowed ones: the `table{display:block;max-width:100%;overflow-x:auto}` assertion of `test/site/siteTheme.test.ts` line 86, replaced by test 3, and any check of the Known issues card (none exists today) |
| AC7 | Requirements | `just requirements-lint`; `just requirements-update` leaves no diff; CORE-069, CORE-082 and CORE-086 read as above; the `tiers/log.md` entry; `git diff 0e7bcf5f -- requirements/tiers/strs/` is empty |
| AC8 | Docs | the CHANGELOG line; `just release-notes-check` |
| AC9 | Gates | `just check`, `just ci-viewer-graph` (runs test 2 with `STUDIO_REQUIRE_CHROMIUM=1`) and `just preflight` (static stage on Windows); CI green at the head |

## Visual proof (before and after, in the PR's "Impacts")

Build the site at the base and at the head the same way: `just requirements-report`, then
`fnm exec -- npm run site` (no e2e run needed; the gallery may be empty), serve `out/site` on
127.0.0.1 and take Playwright Chromium screenshots of the same regions, cream only (the site has no
other theme), at a 1128 px wide window unless said otherwise:

| # | Page | Region |
| --- | --- | --- |
| S1 | `docs/how-we-ship.html` | top of the page: introduction, "Who does what" and "A change request, from idea to merge" tables |
| S2 | `docs/how-we-ship.html` | the release section (before: "Release 1.6.1, hour by hour"; after: "How a release ships", the figure with its two labelled groups, Step 1 over boxes 1 and 2 and Step 2 over boxes 3 to 5, and the two-item list) through the first paragraph of "What the release taught us" |
| S3 | `docs/how-we-test.html` | "Which test proves which requirement" table, and the figure "The levels at a glance" |
| S4 | `docs/how-we-test.html` at 420 px, and `contributing.html` (its layers table) at 1128 px | the table scrolling in its box with no page scroll; the common style on another page |
| S5 | `requirements/index.html` | "How it works": the hint and the diagram |
| S6 | `requirements/index.html` | "The figures": the cards and the top of "Per area" |
| S7 | `requirements/rendering-core/SwRS-MDOKFSTUDIO-CORE-081/index.html` | the S2 and S3 scenario cards open, with their Tested by lists |
| S8 | `index.html` | a README picture table (Cream / Dark), to show it is not broken |
| S9 | `docs/user/comparison.html` | its feature table: full width, long first-column labels still wrapping |

The Verifier checks each pair against the criteria and the evidence of `evidence/`.

## Process notes

- No VS Code window and no visual scenario of the extension: the change is in the site build
  (`test/site`, `docs/`, `images/`). No early heavy CI.
- The new browser test runs in the `viewer-graph` job; a Chromium test outside `test:viewer-graph`
  would run in no CI job ("What a count does not prove" of How we test).
- Related inbox item `strs-acceptance-remaining-groups` (every StRS path shows Tested by and Accepted
  by) does not depend on this CR.

## Out of scope

- The behaviour of the requirements viewer apart from the cards, the diagram and the Tested by
  margin; the model's counts.
- The rule of the benches and the marker checks (`just check-markers`).
- The past entries of `requirements/tiers/log.md` and the release notes of past versions.
- A layout of the cards for widths other than the screenshot's.
