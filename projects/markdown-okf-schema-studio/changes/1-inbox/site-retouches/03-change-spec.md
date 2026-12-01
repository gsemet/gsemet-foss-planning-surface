# Six site retouches: How we ship, How we test, Requirements

Short name: `site`. Repository: `gsemet/markdown-okf-schema-studio`. Base: `origin/main` `0e7bcf5f`,
not stacked. Facts read at `0e7bcf5f` (the parts quote `b9b29c5a` and `6b1dd90d`; every fact below
was read again at `0e7bcf5f`). No GitHub issue.

## Goal

A visitor of the published site reads the How we ship, How we test and Requirements pages without
layout faults: tables span their column with left headers and unbroken short labels, the Tested by
list of a scenario card has its margin, the figures make two rows of five. How we ship shows the
steps of a release instead of the 1.6.1 timings. How we test has a simpler table and names its
level "Simulated VS Code host". The Requirements home shows where `@tests_req` and `@accepts_req`
sit, instead of a `@tests_req` box that seems to follow `@implements_req`.

## Decisions

From `02-answers.md` (owner, 2026-11-27 and 2026-12-01):

1. One CR, one PR, one round of screenshots (`site-group-Q1`).
2. The **Known issues** card goes; ten cards remain, two rows of five at the screenshot's width
   (`site-cards-Q1`). The behaviour pages keep their "Known limits" list.
3. The "How it works" diagram gets a `@tests_req` box on the SwRS (a test of any level: unit, contract,
   simulated VS Code host or integration, checks one scenario of the behaviour), a `@tests_req` box on
   the StRS (a test walks a path of the use case on the simulated VS Code host, faster) and an
   `@accepts_req` box on the StRS (a test walks the path end to end in real VS Code) (`site-diag-Q1`).
4. A new generic figure of the release steps replaces the 1.6.1 swimlane and the table of times; the
   introduction drops "one real release, 1.6.1"; "What the release taught us" stays as it is
   (`site-ship-Q1`).
5. How we test loses its **Where** column; "Simulated bench" becomes "Simulated VS Code host" wherever
   it names the level (`how-test-Q1`).
6. Chief of Staff, no objection from the owner: the common table style changes on every page (full
   width, left headers, short first-column labels do not wrap); the Tested by list gets the inner
   margin of the GIVEN / WHEN / THEN columns.

Taken in this specification, to list under "Autonomous decisions" in the PR body:

7. **Scope of the no-wrap rule.** Only the first column of a table on a page written from Markdown
   (home, Contributing, How we ship, How we test), and of the requirements home's area and retired
   tables (`.req-table`), whose first cells are short names. A first-column cell that holds an image
   (the README's Cream / Dark picture tables) is excluded. The scenario tables of the behaviour pages
   (`.scn-table`) are excluded: their first cells are long sentences (for example SwRS DIAG-053 S8).
   The longest first-column label of a Markdown page today is 26 characters ("Real VS Code
   integration").
8. **A wide table scrolls in its own box.** Today `table{display:block;overflow-x:auto}` is what lets a
   wide table scroll, and it is also what keeps a table at its content width. The table becomes a real
   table (`width:100%`) and the scroll moves to a wrapper: the build wraps each table of a Markdown
   page in `<div class="table-scroll">`; the viewer's tables already sit in `.req-table-wrap` or
   `.scn-table`, which scroll.
9. **The How we ship release section keeps a short list under the figure.** The two steps in the
   owner's words, as a numbered list, so the text says what the figure draws; no time, no table.
10. **The "Simulated VS Code host" rename covers every text that names the level**: besides the four
    places of decision 5, the line of `requirements/guidelines/project.guidelines.md` "Benches", the
    project's Studio note in `.agents/skills/okfreq/SKILL.md` and a test message of
    `test/build/checkMarkers.test.ts`. The generic word "bench" (the glossary entry **Bench**, the
    guideline section "Benches", "on any bench", the card note "on the bench of its product") stays.
    Past entries of `requirements/tiers/log.md` are not rewritten.

## What changes

### 1. Common table style (every page)

- `test/site/siteTheme.ts`, `SITE_CSS` (line 68): `table{display:block;max-width:100%;overflow-x:auto}`
  becomes a real table that takes the full width (`width:100%`, `border-collapse:collapse`), with
  `th{text-align:left}`, and a `.table-scroll{max-width:100%;overflow-x:auto}` wrapper rule. Cell
  padding and borders stay as they are today, apart from what `border-collapse` requires to keep the
  same look; the viewer's own `.req-table` and `.scn-table` rules still win where they set more.
- No-wrap (decision 7): a rule for the first column of a Markdown page's tables, in `pageDocument`
  (`test/site/buildSite.ts`, the `main` rules), for example
  `main td:first-child:not(:has(img)), main th:first-child { white-space: nowrap; }`, and the same for
  `.req-table td:first-child` in `test/site/requirementsViewer/viewer.css`.
- `test/site/buildSite.ts`, `renderMarkdown` (line 135): each `<table>` of the rendered body is wrapped
  in `<div class="table-scroll">`, in the parse5 pass of `rewriteRenderedLinks` or in a small exported
  function (for example `wrapTables(html)`) called next to it. A table already inside such a wrapper
  is not wrapped twice. Marker: `@implements_req SwRS-MDOKFSTUDIO-CORE-086` on that function.
- The gallery and video pages hold no `<table>` (checked at `0e7bcf5f`); they are unchanged.

### 2. How we ship: the release steps (`docs/how-we-ship.md`)

- Introduction (line 5): "This page describes the workflow as it runs today, then follows one real
  release, 1.6.1, from the first merge to the Marketplace." becomes "This page describes the workflow
  as it runs today, then the steps of a release, from the last change to the Marketplace." (wording
  may vary; no "1.6.1" in the sentence). The second paragraph ("17 changes and 2 releases (1.6.0 and
  1.6.1)") is a past fact and stays.
- Section "## Release 1.6.1, hour by hour" (lines 63 to 83) becomes "## How a release ships": one lead
  sentence, the new figure `![...](../images/how-we-ship/release-steps.svg)` with an alternative text
  that names the steps, then a numbered list of two items in the owner's words:
  1. The work is done with the Chief of Staff; at its end a release change request writes the release
     notes and presents them to the owner.
  2. The owner approves; CI makes the release; the agent monitors it and watches its effect on the
     Marketplace.
  The table of times, the paragraph "In numbers: ..." and the 1.6.1 paragraph go.
- "## What the release taught us" (line 85 on) is not touched (decision 4; see open point 1).
- New figure `images/how-we-ship/release-steps.svg`, hand-written like
  `images/how-we-test/test-levels.svg`: the cream palette of that figure (fill `#e4e0d8`, stroke
  `#8a857c`, ink `#2b2a27`, the same font stack), a `<title>` and a `<desc>` that says the steps in
  words, `role="img"` and `aria-labelledby`. It draws the steps left to right, with who acts:
  1. Work with the Chief of Staff: change requests land on `main` (agents, owner merges).
  2. Release change request: the release notes (and the announcement) written and shown to the owner
     in the version pull request (Chief of Staff).
  3. The owner approves: merges the version pull request (owner).
  4. CI releases: tag, GitHub release, Marketplace and Open VSX, site (CI).
  5. The agent monitors the release run and watches its effect on the Marketplace (agent).
  No date, no time, no version number. The words follow
  `.agents/guidelines/release-process.guidelines.md` ("The merge of that pull request publishes
  everything; after it the release is only monitored").
- `images/how-we-ship/release-1-6-1.svg` is deleted: `docs/how-we-ship.md` is its only user at
  `0e7bcf5f` (`git grep release-1-6-1`).
- `test/site/buildSite.ts`, `SIMPLE_CARDS["docs/how-we-ship.md"]` (line 167): the card line "The
  workflow, followed through one real release" and the description "..., followed through one real
  release." no longer speak of one real release (for example "The workflow, from idea to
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
  host" (decision 10). The glossary gains the entry **Simulated VS Code host**: the test level that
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
  marker boxes. A suggested layout: StRS and SwRS on the top row with Code to the right of SwRS; the
  two StRS boxes under StRS; the SwRS `@tests_req` box under SwRS; the cross-cutting box beside it.
  The coder may choose another layout that keeps these arrows and stays readable at 960 px and when
  scaled down to a phone width.
- The `<title>` stays; the `<desc>` names the five boxes and the three markers with what each says.
- The hint above the diagram (line 170, "A use case is refined into behaviours, ...") names the three
  markers: `@implements_req` where the code produces a behaviour; `@tests_req` with a SwRS scenario in
  a test of any level; `@tests_req` with a StRS path on a walk on the simulated VS Code host;
  `@accepts_req` with a StRS path on a walk end to end in real VS Code. The source of these words is
  `requirements/guidelines/project.guidelines.md`, "Benches".
- `viewer.css`, `.req-diagram`: a class for the marker boxes if they get their own look; nothing else.

### 6. Requirement pages: Tested by margin (`viewer.css`)

- `.scn-tests{margin-top:10px}` (line 242) gets the side padding of `.gwt div` (`14px`) and a bottom
  padding, so the "Tested by" heading, the file paths and the `UNIT` tags keep 14 px from the card's
  left and right borders. `.files li` elsewhere (the "Where" panel) is unchanged. `pages.ts` does not
  change.

### Size and layering

All touched files stay far under the 800-line ratchet (`home.ts` 181, `buildSite.ts` about 300,
`siteTheme.ts` about 90). Site code lives under `test/site`; no `src/` change. No new dependency
(`playwright-core` and `parse5` are already used there).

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
  card". Verification notes: test 2. A `@implements_req SwRS-MDOKFSTUDIO-CORE-082` is not needed in
  the CSS file if the coder's marker check does not cover `.css`; the existing marker in `pages.ts`
  (line 219) stays.
- **SwRS-MDOKFSTUDIO-CORE-086** (`test/site/siteTheme.ts`, `test/site/buildSite.ts`):
  - Statement and `description` add: "and every table SHALL span the width of its column with its
    headers aligned left, scrolling in its own box when it is wider than the column".
  - New scenario **S5 (nominal): A table of a page**, declared in `scenarios:`. GIVEN a table of a page
    written from Markdown (the "Who does what" table of How we ship) and the area table of the
    requirements home; WHEN shown in a 1128 px wide window; THEN each spans the width of its text
    column, its headers are aligned left, a first-column label of text only ("Chief of Staff",
    "Release driver", "1. Pick and grill") fits on one line, a first-column cell holding an image and
    the cells of a scenario table may wrap, and in a 420 px wide window a table wider than the column
    scrolls in its own box while the page does not scroll sideways.
  - Verification notes: tests 2 and 3.
- Markers: `@tests_req SwRS-MDOKFSTUDIO-CORE-069#S7` and `#S5`, `@tests_req
  SwRS-MDOKFSTUDIO-CORE-082#S5`, `@tests_req SwRS-MDOKFSTUDIO-CORE-086#S5` on the tests below;
  `@implements_req SwRS-MDOKFSTUDIO-CORE-086` on the table wrapper of `buildSite.ts` (decision 8).
  At most 3 IDs per marker block.
- `requirements/guidelines/project.guidelines.md` line 180: the wording of decision 10 only.
- `just requirements-update` (no diff after it) and a dated entry in `requirements/tiers/log.md`:
  "Changed: SwRS-MDOKFSTUDIO-CORE-069 (statement, S5, new S7), SwRS-MDOKFSTUDIO-CORE-082 (S5),
  SwRS-MDOKFSTUDIO-CORE-086 (statement, new S5); the level "simulated bench" is renamed "simulated VS
  Code host" in project.guidelines.md, with no change of rule. All `proposed`, no approved requirement
  touched." with the reason: the six site retouches of CR-<n> site.

## Tests (each new or changed assertion fails at `0e7bcf5f`)

1. `test/site/requirementsViewer/home.test.ts`:
   - new test "home: the diagram shows where each marker sits" (`@tests_req
     SwRS-MDOKFSTUDIO-CORE-069#S7`): with and without a model, the `<svg>` holds exactly one
     `@implements_req`, two `@tests_req` and one `@accepts_req` text, the words "any level", "simulated
     VS Code host" and "end to end in real VS Code"; the `<desc>` names `@accepts_req`; the hint above
     names the three markers.
   - "home: the cards of paths, StRS covered and scenarios, and the area columns" (S5): ten
     `class="req-stat"` and no "known issues in".
   - "home: layers, areas, sections and figures" keeps its checks; its SVG check now also requires
     `@accepts_req`.
2. New `test/site/siteLayout.browser.test.ts`, in Playwright Chromium like
   `test/site/videoGallery.browser.test.ts` (skipped with a message when no Chromium starts, unless
   `STUDIO_REQUIRE_CHROMIUM=1`), added to `test:viewer-graph` in `package.json` so the `viewer-graph`
   job runs it:
   - CORE-086 S5: a page built with `pageDocument` from the real rendered `docs/how-we-ship.md` (the
     same render, clip and link pass and table wrapper as `renderMarkdown`), in a 1128 px window: the
     "Who does what" table's width equals the width of `main`'s content box (within 1 px); every `th`
     has `text-align: left` (computed); the cells "Chief of Staff" and "Release driver" and the cell
     "1. Pick and grill" are one line high (their height equals the height of the "Owner" cell's
     line); a picture table built from the README's Cream / Dark row keeps its images within the
     column. In a 420 px window, the How we test table (the real `docs/how-we-test.md`) is wider than
     its `.table-scroll` box, that box scrolls, and `document.documentElement.scrollWidth` equals the
     window width. A viewer page with the area table (`viewerDocument` of the requirements home with
     `SITE_CSS` and `viewer.css`): the table spans `.req-table-wrap`.
   - CORE-082 S5: a behaviour page with a scenario that has a Tested by list (the fixture model of
     `test/site/requirementsViewer/fixture.ts` with its trace), with `SITE_CSS` and `viewer.css`, its
     card open: the left edge of the "Tested by" text and of the first file path equals the left edge
     of the GIVEN column's text (within 1 px), and the right edge of the last `UNIT` tag is at least
     13 px from the card's right border.
   - CORE-069 S5: the requirements home with the fixture model and its trace, in a 1128 px window:
     the ten cards sit in two rows of five (two distinct `top` values, five cards each).
3. `test/site/siteTheme.test.ts`, test "the main page stylesheet uses the site tokens and the viewer's
   typography" or a new one (`@tests_req SwRS-MDOKFSTUDIO-CORE-086#S5`): `SITE_CSS` has no
   `table{display:block`, has `th{text-align:left` and the `.table-scroll` rule; the wrapper function
   wraps each table of a fragment once and leaves a fragment with no table unchanged.
4. `test/site/howWeTest.test.ts`, new test "How we test has no Where column and names the simulated VS
   Code host": the table's header row is `| Test level | Command | CI job, when | Proves | Marker |`,
   the page has a row and a `###` heading "Simulated VS Code host", and no "Simulated bench" or
   "simulated bench". The existing tests (every test folder named, the diagram's title, description
   and alternative text) pass unchanged.
5. New `test/site/howWeShip.test.ts`, in the shape of `howWeTest.test.ts` (the link check may be
   shared through a small helper module of `test/site/`): every relative link and image of
   `docs/how-we-ship.md` resolves from `docs/`; `images/how-we-ship/release-steps.svg` has a non-empty
   `<title>` and `<desc>` and the page shows it once with a non-empty alternative text; the page has
   no "hour by hour", no `release-1-6-1.svg` and no time table (no line starting `| Time`). No
   requirement marker: no SwRS covers the text of this page.

## Acceptance criteria and how the Verifier proves them

The Verifier works at the pushed head. The before state comes from a detached worktree of `0e7bcf5f`
(`just dev` first in each).

| # | Criterion | Proof |
| --- | --- | --- |
| AC1 | Tables span their column with left headers; short first-column labels do not wrap; a wide table scrolls in its own box | test 2 (CORE-086 S5) and test 3 pass at the head; copied to the base they fail; screenshots S1 to S4 and S7 below |
| AC2 | How we ship shows the release steps figure and list, no times, no 1.6.1 in the introduction; "What the release taught us" unchanged | test 5; `git diff 0e7bcf5f -- docs/how-we-ship.md` touches only the introduction sentence and the release section; screenshot S2 |
| AC3 | How we test has no Where column; "Simulated VS Code host" in the page, the figure, CONTRIBUTING, the glossary and the guideline line | test 4; `git grep -n -i "simulated bench" HEAD -- . ':!requirements/tiers/log.md'` prints nothing; screenshot S3 |
| AC4 | Requirements home: ten cards, two rows of five at 1128 px; the diagram places `@tests_req` on the SwRS and on the StRS and `@accepts_req` on the StRS | tests 1 and 2 (CORE-069 S5 and S7); screenshots S5 and S6 |
| AC5 | The Tested by list has the side margin of the GIVEN / WHEN / THEN columns | test 2 (CORE-082 S5); screenshot S7 |
| AC6 | No regression | every existing test passes; `git diff 0e7bcf5f..HEAD -- test/` removes or weakens no assertion except the Known issues card's (none checks it today) |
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
| S2 | `docs/how-we-ship.html` | the release section (before: "Release 1.6.1, hour by hour"; after: "How a release ships") through "What the release taught us" |
| S3 | `docs/how-we-test.html` | "Which test proves which requirement" table, and the figure "The levels at a glance" |
| S4 | `docs/how-we-test.html` at 420 px, and `contributing.html` (its layers table) at 1128 px | the table scrolling in its box with no page scroll; the common style on another page |
| S5 | `requirements/index.html` | "How it works": the hint and the diagram |
| S6 | `requirements/index.html` | "The figures": the cards and the top of "Per area" |
| S7 | `requirements/rendering-core/SwRS-MDOKFSTUDIO-CORE-081/index.html` | the S2 and S3 scenario cards open, with their Tested by lists |
| S8 | `index.html` | a README picture table (Cream / Dark), to show it is not broken |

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

## Open points

1. "What the release taught us" begins "The same afternoon, two remarks of the owner ...", which
   referred to the 1.6.1 timeline the change removes. The owner said the section stays as it is, so
   the spec keeps it word for word; the Chief of Staff may want one word changed ("After release
   1.6.1, two remarks ...") so the sentence keeps its reference.
2. The words of the How we ship figure's five steps (section 2) put the owner's two bullets into five
   boxes; if the Chief of Staff wants exactly two boxes, the figure follows the two list items instead.
