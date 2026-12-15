# Home page: radio example with coloured code, three-row diagram

Relayed on the owner's order from the Chief of Staff of a stray local planning folder (`.agents/changes/` of the repository, `1-inbox/home-page-radio-example-with-coloured-co`); nothing here was ever run on this surface. Read the text below whole; the specification was written and critiqued there, judge it again before use.

Order: runs after the CR `restructure-requirements-pure-gfm-scope` (this relay's first item).

## Intent

# Home page: radio example with coloured code, three-row diagram

Home page of the documentation site (the requirements traceability explanation): a better worked example and a redrawn traceability diagram.

Owner's request (relayed by the Chief of Staff, summarised):
1. The worked example now shown on the home page is the checkbox requirement (SwRS-MDOKFSTUDIO-GFM-021, constant EXAMPLE_SWRS_ID in test/site/requirementsViewer/model.ts). The owner wants the radio-button requirement instead (today SwRS-MDOKFSTUDIO-GFM-040), to show a Studio added value. The code shown must be syntax-coloured, and the line carrying the marker (@implements_req, @tests_req) highlighted. The text "The marker could not be read from this file when the site was built." must no longer appear on that page.
2. Redo the traceability diagram of the home page (rendered image: C:/Users/gaeta/.t3/userdata/attachments/a5844281-43da-4743-abe6-a1350cf7a35b-db478e81-24b7-47f5-80e6-e38e600e97ab.png; source: the diagram() function of test/site/requirementsViewer/home.ts). Today: StRS -> SwRS boxes, Code (@implements_req), Test (@tests_req) under StRS and SwRS, Acceptance test (@accepts_req), and a dashed "cross-cutting rules ... depends_on" box. New layout: three rows - one row for the requirements (StRS, SwRS, cross-cutting rules), one row for the sources (code with @implements_req), one row for the tests (tests with @tests_req, acceptance tests with @accepts_req) - keeping the same links and meanings and the site's existing style. Read the writing skill and the docs guidelines before touching it.

Link with the requirements restructure CR (restructure-requirements-pure-gfm-scope-): that CR renumbers requirement IDs, and the example constant holds an ID.


## Answers

Short name: `home-radio`

1. home-radio-Q1: **Destination.** Owner: running batch batch-01 (after the restructure CR, `depends.json` already set). Destination: running batch batch-01.
2. Griller's decisions on the writer's questions (routine gaps, said to the owner): (a) no excerpt found (missing file or no marker): nothing replaces the removed sentence for that excerpt (the example shows the other excerpts only); (b) the code excerpt prefers `src/core/render/radioGroups.ts` (the radio construct), falling back to the existing rule; (c) the marker line is shown as a tinted band with the file's real line numbers; (d) the diagram has a short label per row ("Requirements", "Code", "Tests"); (e) "the docs guidelines" are the project guidelines linked from AGENTS.md that apply to the site: `.agents/guidelines/owner-review.guidelines.md` and the writing skill maintenance rule, plus the site's own conventions in `docs/`; the coder reads those.


## Change specification (as written there)

# Home page: radio example with coloured code, three-row diagram

## Goal

The home page of the requirements site (`requirements/`, the page that explains how a requirement
is anchored to the code and to its tests) gets a better worked example and a clearer diagram:

1. The worked example ("A real example") shows the radio choice list requirement, a Studio added
   value, instead of the task-list checkbox one. Its two code excerpts (the code with
   `@implements_req`, the test with `@tests_req`) are syntax-coloured, and the line that carries the
   marker is highlighted. The sentence "The marker could not be read from this file when the site
   was built." no longer appears on that page.
2. The "How it works" diagram is redrawn in three rows: the requirements (StRS, SwRS, cross-cutting
   rules), the sources (the code with `@implements_req`), the tests (the tests with `@tests_req`, the
   acceptance tests with `@accepts_req`). The links and their meanings stay the same, and so does the
   site's style.

## Where it runs

Running batch batch-01, after the CR `restructure-requirements-pure-gfm-scope-` (CR-101), which
renumbers every requirement id (`depends.json` already says so; answer home-radio-Q1). This CR
starts from a `main` that holds CR-101's merge: every id below is given with its value today and
must be read through CR-101's committed mapping `requirements/id-mapping-2026-12.csv` (column
`old_id` to the new id). Today's ids, for reading this specification:

- the radio requirement: `SwRS-MDOKFSTUDIO-GFM-040` ("A radio choice list renders as a radio
  group"), moved by CR-101 to the `markdown-extensions` scope (token `MDEXT`);
- the home page requirement: `SwRS-MDOKFSTUDIO-CORE-069` ("The site Requirements home shows the
  requirements chain and the report figures"), moved by CR-101 to the `delivery` scope (token
  `DELIV`).

## Current state (read at `main` abe058dd)

- `test/site/requirementsViewer/model.ts`: `EXAMPLE_SWRS_ID = "SwRS-MDOKFSTUDIO-GFM-021"` (CR-101
  points it at the `editing` part of the split GFM-021 until this CR replaces it). `exampleFrom`
  builds the `ExampleSwrs` (statement, first scenario, `implementedIn`, `testedIn`).
- `test/site/requirementsViewer/home.ts`:
  - `diagram()` draws six boxes and the dashed cross-cutting box in a 960 x 536 SVG with absolute
    coordinates; CSS classes `box`, `box-marker`, `box-cross`, `name`, `mono`, `note`, `arrow`,
    `arrow-cross`, `arrow-head` (rules in `test/site/requirementsViewer/viewer.css`, `.req-diagram`).
  - `extractMarkerSnippet` and `findSnippet` read the first marker of the id in the first listed
    file that holds one (one line before, six after); `renderSnippet` prints a plain `<pre><code>`,
    or, when no file yields a snippet, the caption with the first file's path and the sentence
    "The marker could not be read from this file when the site was built." (class `req-missing`).
- Root cause of that sentence on the published page: `MARKER_LINE` captures the whole token after
  the verb (`(\S+)`) and `extractMarkerSnippet` compares it with the bare id. A `@tests_req` marker
  always carries a scenario fragment (`SwRS-...-GFM-021#S1`), so no test marker ever matches and the
  test excerpt always falls back to the sentence. The code excerpt works because `@implements_req`
  has no fragment.
- Code colouring: the site has none today. `src/core/render/highlight.ts` exports
  `highlightCodeBlocks(html)` (shiki, synchronous highlighter, Dark+ and Light+ token classes
  `sd-<rrggbb>` / `sl-<rrggbb>`, `class="shiki"` on the `<code>`, one `span.myst-code-line` per line
  with `data-line-number`, `data-myst-line-start` and `data-myst-emphasize-lines` honoured,
  `myst-code-line-emphasized` on an emphasized line). `src/core/render/codeTheme.ts` exports
  `codeColorRules(darkScope, lightScopes)`, `lightTokenColor` (made readable on `#ede6da`, the
  site's `--code-bg`), `contrastRatio` and `MINIMUM_CONTRAST`. `test/site` already imports from
  `src/core` (`buildSite.ts` imports `renderMyst`), so the import boundaries allow it.
- The site is light only (`test/site/siteTheme.ts`, cream tokens); `viewer.css` draws `pre` on
  `var(--paper)` (`#fbf8f1`).
- The radio requirement today: `implemented_in_files` = `src/core/render/checkboxMarkers.ts`
  (marker at line 81, above `prepareCheckboxMarkers`, which carries both the checkbox and the radio
  markers), `src/core/render/radioGroups.ts` (line 147, above `convertRadioGroups`),
  `src/core/security/html-sanitizer.ts`; `tested_in_files` starts with
  `test/core/render/radioGroups.test.ts` (first marker `@tests_req ...-GFM-040#S1` at line 35, above
  the test "a list of radio items renders as one labelled radio group with a roving tab stop").
- Tests: `test/site/requirementsViewer/home.test.ts` ("marker snippets come from the repository
  files and fall back to the path" asserts the sentence today; "home: the diagram shows where each
  marker sits" covers S7), `model.test.ts`, `fixture.ts` (the example requirement of the fixtures).

## What changes

### 1. The example requirement (`test/site/requirementsViewer/model.ts`)

- `EXAMPLE_SWRS_ID` names the new id of `SwRS-MDOKFSTUDIO-GFM-040` from
  `requirements/id-mapping-2026-12.csv`. Its doc comment says why: the radio list is a Studio
  addition, not plain GFM.
- The fixtures (`fixture.ts`) keep using the constant, so the unit tests follow it.
- Which code file the example shows (answer 2b): a second constant next to `EXAMPLE_SWRS_ID`,
  for example `EXAMPLE_CODE_FILE = "src/core/render/radioGroups.ts"` (the file that builds the radio
  group, marker above `convertRadioGroups`), is tried first; if that file is missing or no longer
  holds the marker of the id, the existing rule applies (the first file of `implemented_in_files`
  that holds the marker, today `src/core/render/checkboxMarkers.ts`). The test excerpt keeps the
  existing rule (first file of `tested_in_files` that holds the marker).

### 2. The marker excerpts (`test/site/requirementsViewer/home.ts`)

- Marker reading: a marker line matches the id when its token is the id itself or the id followed
  by `#<fragment>` (`@tests_req <ID>#S1`); a longer id that only starts with it
  (`...-040` against `...-0401`) never matches. The verbs stay `@implements_req` and `@tests_req`.
- Colouring: each excerpt is rendered by `highlightCodeBlocks` from `src/core/render/highlight.ts`
  (no second highlighter, no new dependency). The language comes from the file extension (`.ts`,
  `.tsx`, `.js`, `.mjs`, `.cjs`, `.py`, `.css`, `.json`, `.md`, ... to the shiki language names it
  already knows); an unknown extension gives plain text that keeps the line wrappers and the
  highlighted line. The excerpt keeps its real line numbers (`data-myst-line-start` = the first
  line of the excerpt in the file) and marks the marker line with `data-myst-emphasize-lines`, so
  exactly that line carries `myst-code-line-emphasized`.
- The `<pre>` keeps `tabindex="0" role="region" aria-label="Marker in <file>"`, and the caption
  keeps `<file>:<line>`.
- Look (answer 2c): the marker line is a tinted band across the whole line, and the excerpt shows
  the file's real line numbers in a gutter (from `data-line-number`).
- Styles, light only, in the stylesheet the viewer writes (`write.ts` writes the shared site
  stylesheet then `viewer.css`): the token colour rules come from `codeColorRules` (generated, not
  copied by hand), scoped to the example's code (`.req-example code.shiki`), with the light rules
  winning; the band is a site token colour, readable under every token colour. Nothing changes
  outside `.req-example`.
- The sentence "The marker could not be read from this file when the site was built." is removed
  from `renderSnippet`, with its `req-missing` rule if nothing else uses it. When an excerpt cannot
  be found (file missing or unreadable, or no marker of the id in it), nothing replaces it (answer
  2a): no caption, no text for that excerpt; the statement, the scenario and the other excerpt
  stay.

### 3. The diagram (`diagram()` in `test/site/requirementsViewer/home.ts`, `viewer.css`)

Before drawing it, the coder reads the writing skill
(`skills/writing-for-markdown-okf-schema-studio/SKILL.md`, "SVG pictures", and
`references/svg.md`), the shared vocabulary (`.agents/glossary/common.md`) and "the docs
guidelines" as answer 2e defines them: `.agents/guidelines/owner-review.guidelines.md`,
`.agents/guidelines/writing-skill-maintenance.guideline.md`, and the site's own conventions in
`docs/`.

- Three rows, top to bottom:
  1. Requirements: StRS, SwRS, the dashed cross-cutting rules box.
  2. Sources: the Code box (`@implements_req`).
  3. Tests: the path test of the StRS (`@tests_req`, simulated VS Code host), the acceptance test
     (`@accepts_req`, real VS Code), the scenario test of the SwRS (`@tests_req`, any level).
- Same links and meanings as today: StRS to SwRS (derives); Code to SwRS; scenario test to SwRS;
  path test to StRS; acceptance test to StRS; cross-cutting rules to SwRS, dashed (cited with
  `depends_on`). Five solid arrows and one dashed arrow; no arrow joins two marker boxes, none leads
  from the code to a test.
- Geometry: every box of a row shares its top; no arrow crosses a box or another arrow; each arrow
  ends on the box it points at with its head. The box texts stay those of today (names, marker
  lines, note lines), each marker in its own `<text>`.
- Same style: the existing classes and `viewer.css` rules (`box`, `box-marker`, `box-cross`,
  `name`, `mono`, `note`, `arrow`, `arrow-cross`, `arrow-head`), the same box height and corner
  radius; a new class only if a row needs one, drawn with site tokens. The `viewBox` may change
  size; the SVG keeps scaling to the column width (`.req-diagram svg`).
- Row labels (answer 2d): each row carries a short label, "Requirements", "Code", "Tests", drawn
  in the diagram's existing style; the labels sit outside the boxes and no arrow crosses them.
- `<title>` keeps its text; `<desc>` describes the three rows and still names the three markers.
  The hint above the diagram is unchanged.

### 4. Requirements

The home page SwRS (today `SwRS-MDOKFSTUDIO-CORE-069`, its new id by the mapping):

- S1: "the marker comments of one real requirement read from its source and test files" becomes:
  the marker comments of one real requirement, syntax-coloured, the marker line highlighted with
  the file's line numbers, read from its source and test files (a marker with a scenario fragment
  included); the code excerpt prefers the file the example names, falling back to the first listed
  file holding the marker.
- S3: "a marker file that cannot be read shows its path only" becomes: an excerpt whose file
  cannot be read or holds no marker of the id is left out (no caption, no text), the rest of the
  example stays; the page never shows "could not be read".
- S7: the diagram holds three labelled rows (requirements, sources, tests) with the boxes and
  arrows listed above.
- Verification notes name the new and renamed tests; `@tests_req` markers on each of them;
  `@implements_req` stays on `homePage` (and on the snippet code if the coder moves it to a new
  file).
- The radio SwRS itself does not change.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Decisions (`02-answers.md`)

| Answer | Decision | Where |
| --- | --- | --- |
| home-radio-Q1 | Destination: running batch batch-01, after the restructure CR (`depends.json` already set) | Where it runs |
| 2a | An excerpt that cannot be found is left out; nothing replaces the removed sentence | What changes 2, Requirements S3, Evidence 4 |
| 2b | The code excerpt prefers `src/core/render/radioGroups.ts`, falling back to the existing rule | What changes 1, Requirements S1, Evidence 1 and 3 |
| 2c | The marker line is a tinted band, with the file's real line numbers | What changes 2, Evidence 2 and 6 |
| 2d | One short label per diagram row: "Requirements", "Code", "Tests" | What changes 3, Evidence 5 |
| 2e | "The docs guidelines" = `owner-review.guidelines.md`, `writing-skill-maintenance.guideline.md`, the site conventions in `docs/` | What changes 3 |

## Out of scope

- The renumbering itself, the scope moves and the texts of the requirements (CR-101 and the
  rewrite CR).
- Colouring code anywhere else on the site: the pages rendered from Markdown (`buildSite.ts`) and
  the behaviour pages of the viewer keep their current code look.
- Any change to the extension (`src/`), its preview or its code-block styles; the writing skill
  (no rendered syntax changes, so `writing-skill-maintenance.guideline.md` asks for nothing).
- A dark theme for the site.

## Evidence

1. `home.test.ts`, marker reading: `extractMarkerSnippet` finds `@tests_req <ID>#S1` and
   `@implements_req <ID>`, refuses a longer id that starts with `<ID>`, still refuses a marker after
   code on the same line. The preferred code file is used when it holds the marker; when it does
   not (or is missing), the first listed file holding the marker is used.
2. `home.test.ts`, the excerpt: for a TypeScript file under a temporary root, the example holds a
   `<code class="shiki ...">` with `sl-` or `sd-` token spans, exactly one
   `myst-code-line-emphasized`, on the marker line, whose `data-line-number` equals the line of the
   caption; the gutter shows the file's real line numbers (the first one equals the excerpt's first
   line in the file); the code text is escaped; an unknown extension gives plain lines with the
   same highlighted line and numbers.
3. `home.test.ts`, the shipped example at the head under test: with the repository root and the
   real requirement file of `EXAMPLE_SWRS_ID` (its `implemented_in_files` and `tested_in_files`
   read from `requirements/tiers/swrs/<scope>/<id>.md` at HEAD), both excerpts are found, the code
   one shows `src/core/render/radioGroups.ts` and the test one shows
   `test/core/render/radioGroups.test.ts` (or whichever file the requirement lists first with a
   marker). This test fails if a marker moves out of the excerpt or the id is renumbered without the
   constant.
4. `home.test.ts`: no home page body, with a model, without one, with unreadable files, contains
   "could not be read"; with one excerpt unfindable, its caption and `<pre>` are absent and the
   other excerpt is present; with both unfindable, no excerpt and no caption remain.
5. `home.test.ts`, "home: the diagram shows where each marker sits" (S7) updated: one text per
   marker box as today (1 `@implements_req`, 2 `@tests_req`, 1 `@accepts_req`); five `arrow` and
   one `arrow-cross`; the boxes fall in three rows (StRS, SwRS and the cross-cutting box share a
   top; the Code box alone below; the three test boxes share a third top); each arrow's end lies
   on the edge of its target box; no arrow segment crosses a box (checked from the `d` of the
   paths, which use only `M`, `H`, `V`); the three row labels "Requirements", "Code", "Tests" are
   present, each at the height of its row and crossed by no arrow; the `<desc>` names the three
   markers and the three rows.
6. A contrast test: every light token colour `codeColorRules` emits for the example, and the
   default code colour, read at least `MINIMUM_CONTRAST` against the `pre` background and against
   the highlighted line's band (`contrastRatio` from `codeTheme.ts`).
7. `model.test.ts` and `fixture.ts` follow the constant; `just requirements-lint` and
   `okfreq validate --check-links` pass; `just check` and `just preflight` pass.
8. The PR body shows a screenshot of the new diagram and of the example, taken from the site
   built locally with `just site-assemble` (it writes `out/site`), at the 1128 px window of
   `siteLayout.browser.test.ts`, with no username or home folder visible.

## Questions for the Chief of Staff

None: answers 2a to 2e settle the five questions of the first draft.

