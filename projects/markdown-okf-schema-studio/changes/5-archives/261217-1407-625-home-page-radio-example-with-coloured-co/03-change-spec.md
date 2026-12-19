# Home page: radio example with coloured code, three-row diagram

Short name: `home-radio`

## Goal

The home page of the requirements site (`out/site/requirements/`, the page that explains how a
requirement is anchored to its code and to its tests) gets a better example and a clearer diagram:

1. "A real example" shows the radio choice list requirement, something Studio adds to Markdown,
   instead of the checkbox one. Its two excerpts (the code with `@implements_req`, the test with
   `@tests_req`) are syntax-coloured, and the line that carries the marker is highlighted. The
   sentence "The marker could not be read from this file when the site was built." never appears on
   the page again.
2. The "How it works" diagram has three rows: the requirements, the code, the tests. Its links,
   their meanings and the site's style stay the same.

## Where it runs

Running batch (batch-15), last of the requirements rework. `depends.json` names two change requests:

- `restructure-requirements-pure-gfm-scope`, which renumbers every requirement and delivers
  `requirements/id-mapping-2026-12.csv` (column `old_id` to the new id);
- `rewrite-requirement-texts-part-4-workspa`, the end of the rewrite stack (parts 1 to 4), which
  rewords the home page requirement and makes the wording checks of `just requirements-lint`
  blocking.

The change starts from a head that holds both: part 4's branch, or `main` once it is merged.

> [!IMPORTANT]
> The ids and line numbers below are those of `main` at cb488e09, before the rework. At the start of
> the work, read the new ids in the mapping and re-read the files: the restructure also edits
> `home.ts` and `model.ts`.

| Today | What it is | After the restructure |
| --- | --- | --- |
| `SwRS-MDOKFSTUDIO-GFM-040` | The radio choice list | scope `markdown-extensions`, token `MDEXT` |
| `SwRS-MDOKFSTUDIO-CORE-069` | The requirements home page | scope `delivery`, token `DELIV` |

The rewrite may split either one. The change then targets the requirements that hold, at that head,
the radio rendering and the home page scenarios called S1, S3 and S7 below.

## Current state (`main` at cb488e09)

- **The example.** `EXAMPLE_SWRS_ID` in `test/site/requirementsViewer/model.ts` is
  `SwRS-MDOKFSTUDIO-GFM-021`, the checkbox requirement. The restructure points it at the `editing`
  part of that requirement until this change replaces it. `exampleFrom` builds the statement, the
  first scenario and the two file lists.
- **The excerpts.** In `test/site/requirementsViewer/home.ts`, `findSnippet` takes the first listed
  file that holds a marker of the id, `extractMarkerSnippet` cuts one line before the marker and six
  after, and `renderSnippet` prints a plain `<pre><code>`, or the sentence above when nothing is found.
- **Why the sentence shows.** `MARKER_LINE` captures the whole token after the verb, and
  `extractMarkerSnippet` compares it with the bare id. A `@tests_req` marker ends with its scenario
  (`...-GFM-021#S1`), so no test marker ever matches.
- **The colouring that exists.** `highlightCodeBlocks(html)` in `src/core/render/highlight.ts`
  colours a `<pre><code class="language-x">` block and wraps each line in a
  `span.myst-code-line[data-line-number]`. It reads `data-myst-line-start` (first line number) and
  `data-myst-emphasize-lines` (numbers counted from that start, so real file line numbers), and adds
  `myst-code-line-emphasized`. It adds the class `shiki` only when it knows the language and the
  colouring succeeded. `src/core/render/codeTheme.ts` exports `codeColorRules`, `contrastRatio` and
  `MINIMUM_CONTRAST`. The site uses none of these for its styles today.
- **The radio requirement.** Its code files are `src/core/render/checkboxMarkers.ts`,
  `src/core/render/radioGroups.ts` (marker at line 147, above `convertRadioGroups`) and
  `src/core/security/html-sanitizer.ts`. Its first test file is
  `test/core/render/radioGroups.test.ts` (marker with `#S1` at line 35).
- **The diagram.** `diagram()` in `home.ts` draws six boxes and a dashed "Cross-cutting rules" box in
  a 960 x 536 SVG, with five solid arrows and one dashed arrow.
- **The style.** The site is light only (tokens in `test/site/siteTheme.ts`). `viewer.css` draws
  `pre` on `--paper`. `write.ts` writes the shared stylesheet, then `viewer.css`.

## What changes

### 1. The example requirement (`model.ts`)

- `EXAMPLE_SWRS_ID` becomes the new id of the radio requirement. Its comment says why: the radio list
  is a Studio addition, not plain GFM.
- A second constant next to it names the preferred code file, `src/core/render/radioGroups.ts`. The
  code excerpt comes from that file when it holds a marker of the id, otherwise from the first listed
  file that does. The test excerpt keeps the existing rule.
- `fixture.ts` keeps using the constant, so the fixtures follow.

### 2. The excerpts (`home.ts`, `viewer.css`, `write.ts`)

- **Reading.** A marker matches when its token is the id, or the id followed by `#` and a fragment. A
  longer id that starts with the same characters does not match.
- **Colouring.** `highlightCodeBlocks` renders each excerpt: no second highlighter, no new
  dependency. The file extension gives the language. With an unknown extension the code stays plain,
  with the same line numbers and the same highlighted line.
- **Marker line.** A tinted band spans the whole line, also when the code scrolls sideways. A gutter
  shows the file's real line numbers, drawn by CSS from `data-line-number`, so copied text does not
  contain them.
- **Styles.** All new rules are scoped to `.req-example`. The token colours are generated by
  `codeColorRules`, never copied by hand, and the light ones win. The rules of the band and the gutter
  do not depend on the class `shiki`, which is absent from plain code. The band uses a site token:
  `--code-bg` is the natural one, because the light token colours are already adjusted for it.
- **Nothing found.** When the file is missing, unreadable or holds no marker of the id, the excerpt is
  left out: no caption, no code, no replacement text. The rest of the example stays.
- **Unchanged.** The captions with `<file>:<line>`, and `tabindex`, `role` and `aria-label` on the
  `<pre>`. The CSS class `req-missing` stays too: the notice "requirements report was not generated"
  uses it.

### 3. The diagram (`diagram()` in `home.ts`, `viewer.css`)

Before drawing, read the writing skill (`skills/writing-for-markdown-okf-schema-studio/SKILL.md`,
"SVG pictures", and `references/svg.md`), `.agents/glossary/common.md`,
`.agents/guidelines/owner-review.guidelines.md`,
`.agents/guidelines/writing-skill-maintenance.guideline.md` and the site's conventions in `docs/`.

| Row label | Boxes |
| --- | --- |
| Requirements | StRS, SwRS, the dashed "Cross-cutting rules" box |
| Code | the code (`@implements_req`) |
| Tests | the path test on the simulated VS Code host (`@tests_req`), the acceptance test in real VS Code (`@accepts_req`), the scenario test of any level (`@tests_req`) |

The links are those of today:

| From | To | Line |
| --- | --- | --- |
| StRS | SwRS | solid |
| Code | SwRS | solid |
| Scenario test | SwRS | solid |
| Path test | StRS | solid |
| Acceptance test | StRS | solid |
| Cross-cutting rules | SwRS (`depends_on`) | dashed |

- The boxes of a row share the same top. No arrow crosses a box, a row label or another arrow, and
  each arrow head ends on the box it points at.
- The box texts stay those of today. Each marker keeps its own `<text>`.
- The existing classes, box height and corner radius are kept. The row labels sit outside the boxes
  and get their own class, so that the label "Code" is not confused with the box "Code".
- The `viewBox` may change; the picture still scales to the column width.
- `<title>` and the hint above the diagram stay. `<desc>` describes the three rows and still names the
  three markers.

### 4. Requirements and documents

The scenarios of the home page requirement change in meaning as follows. The final wording follows
`requirements/guidelines/project.guidelines.md` as the rework leaves it, with file names and constants
in the Verification notes, and passes the blocking checks of `just requirements-lint` with no new
exception.

| Scenario | New behaviour |
| --- | --- |
| S1 | The example shows the code and test markers of one real requirement, in coloured code, with the marker line highlighted and the file's line numbers. A marker that names a scenario counts. |
| S3 | An excerpt whose file cannot be read, or holds no marker of the requirement, is left out. The rest of the example stays. |
| S7 | The diagram shows three labelled rows (Requirements, Code, Tests) with the boxes and links above. |

- The Verification notes state the preferred code file and its fallback, and name the tests.
- `@implements_req` stays on `homePage`, and goes with the excerpt code if it moves to a new file.
  Each new or changed test carries its `@tests_req <id>#S<n>`.
- The radio requirement does not change.
- Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.
- `CONTRIBUTING.md` (the paragraph on `out/site/requirements/`) is corrected only if a sentence
  becomes wrong. `CHANGELOG.md` gets its "Unreleased" line if the pull request is a `feat` or a `fix`.

## Decisions

| Answer | Decision | Where |
| --- | --- | --- |
| Q1 | The relayed specification was studied again: the code facts hold, the planning context was stale and is replaced | Where it runs, Current state |
| Q2 | Runs after the restructure and rewrite part 4; ids read through the mapping; the home page requirement re-read at the starting head; new texts follow the guidelines and the blocking checks | Where it runs, 4 |
| 3(a) | An excerpt not found is left out and nothing replaces the sentence | 2, S3 |
| 3(b) | The code excerpt prefers `src/core/render/radioGroups.ts`, then the first listed file holding the marker | 1 |
| 3(c) | The marker line is a tinted band, with the file's real line numbers | 2 |
| 3(d) | Row labels "Requirements", "Code", "Tests" | 3 |
| 3(e) | "The docs guidelines" are `owner-review.guidelines.md`, `writing-skill-maintenance.guideline.md` and the site's conventions in `docs/` | 3 |
| Q3 | Grilled enough; running batch, after the other requirements rework | Where it runs |

## Out of scope

- The renumbering, the scope moves and the rewording of the other requirements.
- Colouring code elsewhere on the site, and a dark theme for the site.
- Any change to `src/`, to the preview or to its code blocks. No rendered syntax changes, so the
  writing skill stays as it is.

## Evidence

Tests 1 to 5 are in `test/site/requirementsViewer/home.test.ts`.

1. **Marker reading.** `@implements_req <id>` and `@tests_req <id>#S1` are found. A longer id with the
   same start and a marker placed after code on its line are refused. The preferred file wins when it
   holds the marker; otherwise the first listed file that holds it is used.
2. **The shipped example.** The test reads, at the head under test, `EXAMPLE_SWRS_ID`, the requirement
   file that carries it under `requirements/tiers/swrs/`, and the source and test files it lists. Both
   excerpts are found. The code one comes from `src/core/render/radioGroups.ts`, the test one from the
   first listed test file that holds a marker. Each has coloured tokens and exactly one highlighted
   line, which is the marker line in the real file and the line of the caption.
3. **Cases the shipped files cannot hold** (prepared files in a temporary folder, paired with test 2):
   - a missing file and a file without marker: that excerpt has no caption and no `<pre>`, the other
     one stays;
   - both missing: no excerpt remains, the statement and the scenario stay;
   - an unknown extension: plain escaped code, with the line numbers and the highlighted line.
4. **The sentence is gone.** No home page, with or without a report, contains "could not be read".
   The existing test "marker snippets come from the repository files and fall back to the path"
   asserts that sentence. Its assertion changes because the intent changed, and the pull request says
   so (constitution, section 3).
5. **The diagram** ("home: the diagram shows where each marker sits"), from the SVG that `diagram()`
   produces:
   - three rows of boxes with equal tops, and the three row labels, each level with its row;
   - one `@implements_req`, two `@tests_req` and one `@accepts_req` text in the boxes;
   - five solid arrows and one dashed, each head within 2 px of the edge of its target box;
   - no arrow crosses a box, a label or another arrow;
   - `<desc>` names the three rows and the three markers.
6. **Contrast.** Every light token colour the site emits, the default code colour and the gutter
   numbers reach `MINIMUM_CONTRAST` on the `pre` background, and on the band.
7. **In Chromium** (`test/site/siteLayout.browser.test.ts`, job `viewer-graph`), on the written home
   page with the shipped example: the marker line's background differs from its neighbours', the band
   reaches the end of the longest line when the code scrolls, the line number is visible, and the page
   does not scroll sideways.
8. **The built site.** After `just site-assemble`, `out/site/requirements/index.html` holds both
   excerpts and the three row labels, and not the sentence.
9. **Gates.** `just requirements-lint`, `just check` and `just preflight` pass. On Windows,
   `just preflight` runs only the static and security stages, so `just ci-viewer-graph` is run as well
   and the pull request's CI confirms it.
10. **Screenshots** in the pull request: the example and the diagram, before and after, from the built
    site in a 1128 px wide window. The marker line must be easy to spot: on `--paper`, a `--code-bg`
    band is a light tint. No image shows the username or the home folder.

## Questions for the Chief of Staff

1. The example opens with "This requirement is read from the report and the repository as they stand:
   its statement, a scenario, then the two comments that tie it to the code and to the test." When an
   excerpt is left out, "the two comments" is no longer true. Should the sentence stay as it is, or
   name only what is shown? Recommended: name only what is shown. Evidence 2 keeps the shipped page
   out of this case, so the question does not block the start.
