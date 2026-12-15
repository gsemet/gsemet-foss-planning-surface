# okfreq report --html: the requirements web page in one file

Short name: `studio-import`. Points marked **(question N)** are open; the questions are at the end.

## Goal

OKF Studio generates a web page from the okfreq reports, and it works very well. `okfreq` gets
that generation: `okfreq report --html` writes one self-contained HTML file in which a reader
goes through a project's requirements as in the Studio's viewer, from areas to use cases, to
behaviours, to the code and tests. Any project that uses `okfreq` gets it from the installed
Python package, without Node.

Code bases read for this specification: okf-schema `main` at 867ad5b (0.19.0); OKF Studio at
abe058dd.

## Decisions of the grill

1. **Source** (Q1): the generator comes from the OKF Studio project,
   `C:/Users/gaeta/Projets/markdown-okf-schema-studio`. It was located there:
   `test/site/requirementsViewer/`, with the shared stylesheet in `test/site/siteTheme.ts`.
2. **Port** (Q2): rewrite in Python, no Node dependency, rendering faithful to the Studio.
3. **Entry** (Q3): `okfreq report --html`, a self-contained HTML file.

Destination: running batch `batch-02`.

## What exists today

**Studio.** `write.ts` builds a static site of many pages: a home page, and one page per active
area, use case (StRS) and behaviour (SwRS). It reads `requirements-report.json`
(`okfreq generate-report`) and `requirements-trace.json` (`okfreq trace --json`).

| Studio file | Role |
|---|---|
| `model.ts` | Reads the report and the trace; areas, active and retired requirements, scenarios, figures |
| `mainPaths.ts` | Reads the `### Main paths` section of a StRS |
| `home.ts`, `pages.ts` | Bodies of the home, area, use case and behaviour pages |
| `layout.ts` | The metro map of a use case (SVG), its list for narrow screens, the count of ways through it |
| `useCaseDiagram.ts` | Draws the `### Use case diagram` Mermaid fence, with Mermaid in a headless Chromium |
| `searchIndex.ts`, `viewer.js` | Search, History, Play |
| `shell.ts`, `viewer.css`, `../siteTheme.ts` | Page frame and look (cream palette, light only, system fonts) |
| `cards.ts`, the redirect in `write.ts`, `../siteHeader.ts` | Parts of the Studio's site, not of the requirements |

`metroShapes.ts` is test data only. The Studio is under the MIT licence, with the same copyright
holder as okf-schema.

**okf-schema.** There is no `okfreq report` command. `okfreq generate-report`
(`src/okf_schema/okfreq/cli.py`) writes JSON, JSON Schema and Markdown. The data the Studio reads
from its two files is already in memory: `report(root)` and `marker_scan(root)` in
`src/okf_schema/okfreq/core.py`.

## What changes

### 1. Command (`src/okf_schema/okfreq/cli.py`)

- New command `okfreq report [PATH] --html`. `PATH` is resolved as in the other commands: a
  project or a requirements bundle, default `.`.
- It writes one HTML file and prints `Generated: <path>`, the line `generate-report` prints. Its
  path and how to change it: **(question 2)**. What `okfreq report` does without `--html`, and how
  it stands beside `generate-report`: **(question 1)**.
- A bundle that cannot be read fails as in `generate-report`: the `RequirementError` message on
  stderr, a non-zero exit, and no file written or replaced.
- `generate-report`, its options and outputs, and `format_version` 2 do not change.

### 2. Generator (new module in `src/okf_schema/okfreq/`)

- A Python module, for example `html_report.py`, with the stylesheet and the script as package
  files beside it. It builds the page from `report(root)` and `marker_scan(root)` directly, so no
  JSON file has to be generated first.
- It exposes a write function beside `write_json_report` and `write_markdown_report`, documented
  by the project's docstring guideline, and writes through `_atomic_write`.
- No new runtime dependency: no Node, no browser, no template engine.
- Every text taken from a requirement, a file path or the configuration is escaped, in the HTML
  and in the search data held in a `<script>` (a `</script>` in a title must not end it).

### 3. The file

One file means that the Studio's separate pages become views of one document:

- Every home, area, use case and behaviour page is a section of the file. Each has its own
  fragment (a requirement's is its full ID), so a view can be linked, and Back works. The script
  shows one view at a time, as the Studio shows one page at a time. Without JavaScript all
  sections read one after another, and Search and Play are hidden.
- Stylesheet, script and search data are inline. Opening the file from disk, offline, makes no
  network request. Links that leave the file are only those of **(question 5)**.
- Element ids are unique across the views, and Play acts on the map of the view it is in: the
  Studio's script assumes one map per page.
- History still works when the browser refuses `localStorage` to a local file; the choice is then
  simply not remembered.
- The file holds only what the pages show. It does not embed the JSON report, whose frontmatter
  carries owner e-mail addresses, and it holds no absolute path of the machine.

### 4. Rendering, faithful to the Studio

Same structure, order, labels, figures, colours and fonts as the Studio at abe058dd:

- **Frame**: breadcrumb, History, Search with the `/` shortcut, and a footer with the date of the
  report. The commit in the footer follows **(question 5)**.
- **Home**: the three layers with their counts, the areas table, the explanatory sections, the
  figures, the table per area, the retired table. Wording and example: **(question 4)**.
- **Area**: colour, counts, linked percentage, the line of use cases. Titles and descriptions:
  **(question 6)**.
- **Use case**: user need, use case diagram **(question 3)**, "How it is split" with the metro
  map, Play, the legend, the narrow-screen list and the count of ways; the declared paths with
  Tested by, Accepted by or the waiver and its reason; the behaviours, with "not on the map" where
  it applies. A use case without main paths shows the Studio's hint instead of a map. Paths that
  cite no behaviour: **(question 7)**.
- **Behaviour**: the rule with SHALL in bold, its place in the paths, the scenarios (steps,
  tables and notes in source order) with Tested by and the "missing" tag, the exemption,
  Implemented in, Tested by, Known limits, Replaces, and previous and next. Source of the file
  lists: **(question 8)**.
- **Retired requirements** (`superseded`, `deprecated`, `archived`): never counted as active,
  shown only with History on, with their replacements.
- **Search**: areas, use cases, behaviours and files; the Studio's ID rules (`block-14` finds
  BLOCK-014 and not BLOCK-140; a bare number matches the last part of an ID); ID matches first; 30
  results at most; arrows, Enter and Escape.
- **Play**: walks a path on the map, and does nothing when the reader asks for reduced motion.

Not carried over, because they belong to the Studio's site: the site header and its links, the
favicon, the social cards and their pictures, the redirect page. The Studio's "trace file was not
generated" messages go too, since the trace is always computed.

The page keeps saying what the report says: a linked test is a marker, not proof that the test
ran or passed. An empty bundle gives a readable page with zero counts and `n/a` percentages.

### 5. Delivery surfaces (`.github/guidelines/product-maintenance.guidelines.md`)

- **Human documentation**: `docs/source/reference/okfreq-cli.md`, section "Generated coverage and
  reports", gains the command: output, failure, limits. `docs/source/tutorials/okfreq-traceability.md`
  shows it once. `README.md` only if it lists the reports.
- **Agent skills**: `skills/okfreq/references/operations.md` gains the command beside
  `generate-report`; `skills/okfreq-gardening/SKILL.md` where it names the reports.
- **Scaffold guidance**: `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`
  only if it names the report commands. Then `just refresh-requirements-guideline`; the installed
  copy is never edited.
- **Requirements**: one new SwRS created with `okfreq new swrs` in scope `okfreq`, deriving from
  StRS-OKFSCHEMA-OKFREQ-001, with numbered scenarios for the nominal page, the self-contained
  file, hostile text, the empty bundle and the unreadable bundle. Real markers in the code and
  tests, an entry in `requirements/tiers/log.md`, new test files added to `scopes.okfreq.test_dirs`
  in `requirements/config.yml`.
- **Examples**: `examples/okfreq-examples/showcase.py` runs the command. `just
  refresh-okfreq-examples` writes the page in `examples/okfreq-examples/dist/`, with the date and
  version fixed as it does for the JSON and Markdown reports.
- **Project tasks and map**: `just requirements-report` also writes this repository's page in
  `dist/`. `docs/source/explanation/project-feature-coverage.md` gains the capability in its
  "JSON, JSON Schema and Markdown reports" row.

## Out of scope

- Any change in the OKF Studio repository, including moving its site to the new command.
- A multi-page site, a server, a hosted or published page, a dark theme.
- New content in the JSON, JSON Schema or Markdown reports.
- CI workflow files: the page is not added to the uploaded artifact.

## Evidence

Every check of a shipped file (command, module, stylesheet, script, documentation, skill, example)
reads that file at the head under test.

1. **Unit tests**, Python, taking over the cases of the Studio's tests that still apply (`model`,
   `mainPaths`, `metroMap`, `home`, `pages`, `search`): active and retired counts; scenarios as
   steps, tables and notes; a state shared by two paths drawn once; a fourth path in the third
   colour; an unknown cited ID shown without a link; the waiver and its reason; the "missing" tag.
2. **The file itself**: parsed from the command's output, every internal link has its target, ids
   are unique, nothing is loaded from outside, and no owner e-mail or absolute path appears.
3. **Hostile text**: a title and a scenario holding `<script>`, `</script>`, `&` and quotes are
   shown as text.
4. **Failures**: an unreadable requirement gives the message and a non-zero exit, and an existing
   output file keeps its content.
5. **Installed wheel**: `tests/test_acceptance_okfreq.py` runs `okfreq report --html` from the
   installed product, in the test of StRS-OKFSCHEMA-OKFREQ-001#S3. This proves that the stylesheet
   and the script ship in the wheel.
6. **Faithful to the Studio**, once at delivery: the command runs on the Studio's own requirements
   at abe058dd, with the output written outside that repository. The figures, and the text of the
   home page, one area, one use case with several paths and one behaviour, are compared with the
   Studio's generated site. Each difference is listed, and is one this specification names.
7. **In a browser**, once at delivery, on this repository's page and the Studio's, at a wide and a
   narrow width: navigation and Back, Search, History, Play, the maps, and a reading without
   JavaScript. No browser dependency is added to the project. Screenshots show neither the user
   name nor the home folder.
8. `okfreq update-coverage --check`, `okfreq validate` and `okfreq lint --check` are clean on
   `requirements`, and `just preflight` passes with its 95% coverage threshold.

Host: the content does not depend on it (paths in the page are project-relative with `/`). The
acceptance tests skip Windows, so checks 1 to 4 also run there, in the existing `cross-platform`
CI job.

## Questions for the Chief of Staff

1. **`report` beside `generate-report`.** `report` does not exist today. Is it a new command that
   writes only the HTML page, or a new name for `generate-report`? And what does `okfreq report` do
   without `--html`?
   Recommended: a new command, `generate-report` unchanged, and without `--html` a usage error that
   names the option.
2. **Where the file goes.** Recommended: `--html` is a plain switch, the default file is
   `requirements-report.html` in the `dist/` folder where `generate-report` writes by default, and
   `--output FILE` changes it. The alternative, `--html FILE`, makes the file name compulsory.
3. **Use case diagrams.** The Studio draws them with Mermaid in a headless Chromium, installed
   through Node. Python has no equivalent, so "no Node" and "faithful" conflict here. Options:
   (a) ship Mermaid's browser script in the package and inline it only when a use case has a
   diagram: faithful, but 5.5 MB more in the package and in such a page, and a vendored file to
   keep up to date; (b) show the Mermaid source as text; (c) leave the diagram out.
   Recommended: (a) if these diagrams matter to you, otherwise (b).
4. **Wording of the home page.** The Studio's text names the Studio, VS Code, its CI and one fixed
   example requirement (`SwRS-MDOKFSTUDIO-GFM-021`), and each test file carries a tag taken from
   the Studio's folders (`integration`, `visual`, `sphinx`, `build`, else `unit`).
   Recommended: the same sections in neutral words, titled with the `project:` field of the
   requirements, or the project folder's name when they do not share one; as the example, the first
   active behaviour that has a scenario, code and a test; no test tag.
5. **Links to source files.** The Studio links each file to GitHub at the current commit.
   Recommended: the same when the project's `origin` remote is on github.com, and plain paths
   without a commit otherwise.
6. **Area names.** The Studio takes titles and descriptions from a table in its own code. An
   okfreq scope has only its identifier (`core`, `okfkb`).
   Recommended: show the identifier, no description, and no new configuration key.
7. **Main paths written the okfreq way.** The map needs steps that cite a behaviour
   (`- SwRS-…: label`). The shipped guideline asks only for numbered steps, and this repository's
   own requirements cite none: the Studio's code would pile all their circles on one spot, and it
   cuts a step that runs over two lines.
   Recommended: show such a path as the Studio's narrow-screen list, without a map, and read a step
   to its end.
8. **Implemented in and Tested by lists.** The Studio reads them from the frontmatter, which is
   out of date until `okfreq update-coverage` runs, while its figures come from the live markers.
   Recommended: live markers for both, so a page never disagrees with its own figures.
