# okfreq generate-report: one-page and multi-page HTML reports

Short name: `studio-import`. Destination: running batch `batch-02`. Points marked **(question N)**
are open; the questions are at the end.

## Goal

OKF Studio generates web pages from the okfreq reports, and it works very well. `okfreq` gets that
generation, in the command that already writes the reports. `okfreq generate-report` can write two
HTML reports: a single page with little detail, and a complete multi-page site in which a reader
goes from areas to use cases, to behaviours, to the code and tests, as in the Studio. Any project
that uses `okfreq` gets both from the installed Python package, without Node.

Code read for this specification: okf-schema `main` at 867ad5b (0.19.0); OKF Studio at abe058dd.

## Decisions of the grill

| Answer | Decision |
|---|---|
| Q1 Source | The generator comes from `C:/Users/gaeta/Projets/markdown-okf-schema-studio`. It was located there: `test/site/requirementsViewer/`, with the shared stylesheet in `test/site/siteTheme.ts`. |
| Q2 Port | Rewrite in Python, no Node dependency, rendering faithful to the Studio. |
| Q3 Entry | `okfreq report --html`, a self-contained HTML file. Replaced by Q4, Q5 and Q8: there is no `report` command. The single page stays a self-contained file. |
| Q4 Command | Augment the existing `okfreq generate-report`; no new command. The user: "why change report? can't we augment it?" |
| Q5 Outputs | Two HTML reports: a single page with little detail, and a complete multi-page output. |
| Q6 Diagrams | Embed Mermaid's browser script. |
| Q8 Options | `--html-single FILE` writes the single page, `--html-site DIR/` the complete site. |
| Q9 Home page | Neutral words, and an example taken from the project. |
| Q10 Source links | GitHub links when `origin` is on github.com, plain paths otherwise. |
| Q11 Areas | The okfreq scope identifier, no new configuration key. |
| Q12 Paths citing no behaviour | Drawn on the map like the Studio. Section 5 says how piled circles are avoided. |
| Q13 Implemented in, Tested by | Live markers. |

The answers have no Q7.

## What exists today

**Studio.** `write.ts` builds a static site: a home page, then one page per active area, use case
(StRS) and behaviour (SwRS). It reads the files written by `okfreq generate-report` and
`okfreq trace --json`.

| Studio file | Role |
|---|---|
| `model.ts` | Areas, active and retired requirements, scenarios, figures |
| `mainPaths.ts` | Reads the `### Main paths` section of a StRS |
| `home.ts`, `pages.ts` | Bodies of the home, area, use case and behaviour pages |
| `layout.ts` | The metro map of a use case (SVG), its list for narrow screens, the count of ways through it |
| `useCaseDiagram.ts` | Draws the Mermaid fence of `### Use case diagram`, in a headless Chromium |
| `searchIndex.ts`, `viewer.js` | Search, History, Play |
| `shell.ts`, `urls.ts`, `viewer.css`, `../siteTheme.ts` | Page frame, links and look (cream palette, light only, system fonts) |
| `cards.ts`, the redirect in `write.ts`, `../siteHeader.ts` | Parts of the Studio's own site, not of the requirements |

The Studio is under the MIT licence, with the same copyright holder as okf-schema.

**okf-schema.** `generate-report` (`src/okf_schema/okfreq/cli.py`) has `--output-json`, which also
writes the JSON Schema, and `--output-summary-md`. With neither, it writes the three files in
`dist/` beside the bundle. The data the Studio reads from its two files is already in memory:
`report(root)` and `marker_scan(root)` in `src/okf_schema/okfreq/core.py`.

## What changes

### 1. Command (`src/okf_schema/okfreq/cli.py`)

- `okfreq generate-report [PATH]` gains `--html-single FILE` and `--html-site DIR/`. They combine
  with each other and with the two existing options. When at least one output option is given, only
  what is asked for is written.
- `Generated: …` also lists the single file and the site's `index.html`.
- The existing options, their files, and `format_version` 2 do not change. The run with no option:
  **(question 3)**.
- Both HTML reports are built whole in memory before either is written. A bundle that cannot be
  read gives the existing `RequirementError` message and a non-zero exit, and no HTML file is
  written or replaced.
- A `FILE` that is a folder, or a `DIR` that is a file, is an error that names the path. Missing
  parent folders are created. A `DIR` that already has files: **(question 2)**.
- The help text and the docstring describe the options, with a `versionchanged` note.

### 2. Generator (`src/okf_schema/okfreq/`)

- A new Python module, for example `html_report.py`, with the stylesheet, the script and Mermaid as
  package files beside it. It has one write function per report, next to `write_json_report` and
  `write_markdown_report` in role, and writes through `_atomic_write`.
- It works from `report(root)` and `marker_scan(root)`: no JSON file has to exist first.
- No new runtime dependency: no Node, no browser, no template engine.
- Every text taken from a requirement, a path or the configuration is escaped, in HTML, in SVG and
  in the search data (a `</script>` in a title must not end a script).
- A scope or an ID becomes a folder name in the site. One that is not a plain folder name (it holds
  `/`, `\` or `..`, for example) is an error that names the requirement; nothing is written outside
  `DIR`.
- The pages hold only what they show. They do not embed the JSON report, whose frontmatter carries
  owner e-mail addresses, and they hold no absolute path of the machine.
- Markers are found with the project's own `markers:` configuration, and cited behaviours with its
  ID pattern, not with the Studio's fixed `SwRS-` form.

### 3. Single page (`--html-single`)

One file with little detail, in the Studio's look: stylesheet and any script inline, readable
offline. What it shows and leaves out: **(question 1)**.

### 4. Site (`--html-site`)

```text
DIR/index.html                  home
DIR/<scope>/index.html          one page per area
DIR/<scope>/<ID>/index.html     one page per active use case and behaviour
DIR/viewer.css, viewer.js, search-index.js
DIR/mermaid.min.js              only when a use case has a diagram
```

The site works on a web server and when opened from disk, offline. Links between pages, search
results included, are therefore relative and end in `index.html`: the Studio's `folder/` links
would open a folder listing from disk. Search data is loaded as a script, as in the Studio.

Structure, order, labels, figures, colours and fonts are those of the Studio at abe058dd:

- **Frame**: breadcrumb, History, Search with the `/` shortcut, and a footer with the date of the
  report and, where section 6 gives links, the commit.
- **Home**: the three layers with their counts, the areas table, the explanatory sections, the
  example, the figures, the table per area, the retired table.
- **Area**: colour, counts, linked percentage, the line of use cases.
- **Use case**: user need, use case diagram, "How it is split" with the metro map, Play, the
  legend, the narrow-screen list and the count of ways; the declared paths with Tested by, Accepted
  by or the waiver and its reason; the behaviours, with "not on the map" where it applies. A use
  case without main paths shows the Studio's hint instead of a map.
- **Behaviour**: the rule with SHALL in bold, its place in the paths, the scenarios (steps, tables
  and notes in source order) with Tested by and the "missing" tag, the exemption, Implemented in,
  Tested by, Known limits, Replaces, previous and next.
- **Retired requirements** (`superseded`, `deprecated`, `archived`): never counted as active, shown
  only with History on, with their replacements.
- **Search**: areas, use cases, behaviours and files; the Studio's ID rules (`block-14` finds
  BLOCK-014 and not BLOCK-140; a bare number matches the last part of an ID); ID matches first; 30
  results at most; arrows, Enter and Escape.
- **Play**: walks a path on the map; does nothing when the reader asks for reduced motion.
- **Without JavaScript** every page reads, and Search and Play are hidden. History still works on
  the page when the browser refuses `localStorage`; the choice is then not remembered.

Not carried over, because they belong to the Studio's site: the site header and its links, the
favicon, the social cards and their pictures, the redirect page, and the "report" or "trace file
was not generated" messages, since both are always computed.

A linked test is a marker, not proof that the test ran or passed, and the site says so. An empty
bundle gives readable pages with zero counts and `n/a` percentages.

### 5. Where the content differs from the Studio

**Home page (Q9).** The same sections in neutral words: nothing about the Studio, VS Code, the
VSIX or its CI, in the text and in the "How it works" figure with its description. It names the
commands that keep requirements in sync without claiming that the project's CI runs them. The
title is the `project:` value of the requirements, or the project folder's name when they do not
share one. The example is the first active behaviour with a scenario, code and a test, with its
two marker excerpts; with none, the section is absent. Other pages lose their Studio wording too,
and the test tags taken from the Studio's folders (`integration`, `visual`, …) are not shown.

**Areas (Q11).** An area's title is its scope identifier. There is no description, so the "Covers"
column goes. Areas follow the order of `scopes:` in `requirements/config.yml`, then any other scope
by name; they take the Studio's 16 colours in that order.

**Implemented in, Tested by (Q13).** These lists come from the live markers on every page, in the
search and in the figures, never from the generated frontmatter fields. A page therefore never
disagrees with its own figures, even when `okfreq update-coverage` is due.

**Main paths citing no behaviour (Q12).** The Studio draws a line between two states only when the
first cites a behaviour (`- SwRS-…: label`), and moves one column right only along a line. With no
citation, all the states of a path stay in column 0 of one row, so their circles pile up. This
repository's own requirements are in that case. The port avoids it so:

- Two consecutive steps are always joined. When the step cites a behaviour, the line is the
  Studio's, with its pill, dots and caption. When it does not, the line is plain: same path colour,
  no pill, dots, caption or link.
- A plain line counts like any other for columns, rows, shared states, climbs and drops, and Play
  walks it. Each state is thus one column right of the state before it, and no two circles share a
  position. Paths that cite behaviours at some steps only follow the same rule.
- The narrow-screen list shows the same states in order. A map that cites no behaviour leaves out
  the sentence that says its behaviours are tested one by one.
- A step written over several lines is read to its end; the Studio keeps only its first line.

A map whose paths cite a behaviour at every step but the last is drawn as in the Studio.

**Use case diagrams (Q6).** The Studio draws them at build time in a headless Chromium. Here the
reader's browser draws them, with Mermaid's script shipped in the package:

- The file is Mermaid's `mermaid.min.js` at the Studio's locked version, 12.4.1, unmodified, with
  its MIT licence and the version recorded beside it. The copy measured in the Studio's
  `node_modules` (12.2.0) is 5.5 MB; the package grows by about that much, unpacked.
- In the site it is one shared file, loaded only by pages that have a diagram, with no network
  request. Its settings are the Studio's: `securityLevel: "strict"` and the cream theme.
- The diagram is the first Mermaid fence of `### Use case diagram`, as in the Studio.
- Python cannot tell whether Mermaid accepts a fence, so a bad one no longer fails the build, as it
  does in the Studio. The page shows the fence's text instead, with a line saying that the diagram
  could not be drawn. Without JavaScript the text is shown too.

**Coverage modes.** The Studio uses the mode `linked-swrs-and-acceptance-paths`, the only one in
which `report(root)` counts paths and scenarios. Other projects may use the default. Figures that a
mode does not compute read `n/a`, not zero:

| `strs_test_coverage_mode` | Path and scenario figures, "missing" tags | Use case's tests |
|---|---|---|
| absent or `linked-swrs` (default) | `n/a`, no tag | validation tests, if any |
| `linked-swrs-and-validation-test` | `n/a`, no tag | validation tests |
| `linked-swrs-and-acceptance-paths` | as in the Studio | Tested by and Accepted by, per path |

### 6. Source links (Q10)

| `origin` of the project's Git repository | File paths | Commit in the footer |
|---|---|---|
| on github.com, HTTPS or SSH form | link to `https://github.com/<owner>/<repo>/blob/<commit>/<path>` | shown, linked |
| on another host | plain text | not shown |
| absent, or not a Git repository, or no `git` command | plain text | not shown |
| on github.com, but no commit yet | plain text | not shown |

Only the owner and the repository name are taken from the remote's address, so a token held in it
never reaches a page. When the project is a subfolder of its repository, `<path>` starts at the
repository's root. `<commit>` is the current commit, as in the Studio: a link works once that commit
is pushed.

### 7. Delivery surfaces (`.github/guidelines/product-maintenance.guidelines.md`)

- **Human documentation**: `docs/source/reference/okfreq-cli.md`, section "Generated coverage and
  reports", gains the two options: output, failures, limits, and the two forms the site reads in a
  StRS (the citing bullets of Main paths, and the `### Use case diagram` section).
  `docs/source/tutorials/okfreq-traceability.md` shows them once where it runs `generate-report`.
  `README.md` mentions HTML where it names the generated reports.
- **Agent skills**: `skills/okfreq/references/operations.md` and
  `skills/okfreq-gardening/SKILL.md`, where they run `generate-report`.
- **Scaffold guidance**: the shipped
  `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` names the report options,
  so it gains the new ones. Then `just refresh-requirements-guideline`; the installed copy is never
  edited.
- **Requirements**: one new SwRS created with `okfreq new swrs` in scope `okfreq`, deriving from
  StRS-OKFSCHEMA-OKFREQ-001, or two if one `SHALL` cannot hold both reports. Numbered scenarios
  cover the single page, the site, uncited paths, hostile text, the empty bundle and the unreadable
  bundle. Real markers in code and tests, an entry in `requirements/tiers/log.md`, new test files
  added to `scopes.okfreq.test_dirs` in `requirements/config.yml`.
- **Examples**: `examples/okfreq-examples/showcase.py` runs both options in its disposable project
  and checks the result. Checked-in output: **(question 4)**.
- **Project tasks and map**: `just requirements-report` also writes this repository's two HTML
  reports under `dist/`. `docs/source/explanation/project-feature-coverage.md` gains HTML in its
  row "JSON, JSON Schema and Markdown reports".

## Out of scope

- Any change in the OKF Studio repository, including moving its site to the new command.
- A new `okfreq report` command, or a new configuration key.
- A server, a hosted or published site, a dark theme.
- New content in the JSON, JSON Schema or Markdown reports.
- CI workflow files: the HTML reports are not added to the uploaded artifact.
- Rewriting this repository's main paths so that they cite behaviours.
- A check of Mermaid fences in `okfreq validate`.

## Evidence

Every check of a shipped file (command, module, stylesheet, script, Mermaid, documentation, skill,
example) reads that file at the head under test, not a copy.

1. **Unit tests**, Python, taking over the cases of the Studio's tests that still apply (`model`,
   `mainPaths`, `metroMap`, `home`, `pages`, `search`): active and retired counts; scenarios as
   steps, tables and notes; a state shared by two paths drawn once; a fourth path in the third
   colour; an unknown cited ID shown without a link; the waiver and its reason; the "missing" tag.
2. **Uncited paths**: on StRS-OKFSCHEMA-OKFREQ-001 as shipped, and on prepared paths, no two
   circles of a map share a position and every step of a path has its line. Prepared paths are
   needed for mixed, shared and looping paths, which no shipped requirement holds.
3. **Output as a whole**, from the command run on this repository: every internal link has its
   target and ends at a file, ids are unique in each page, nothing is loaded from the network, and
   no owner e-mail or absolute path appears. The single page refers to no other file.
4. **Options**: each HTML option alone, both, and both with the JSON and Markdown options write
   exactly the files asked for. The tests of the existing options still pass.
5. **Hostile text**: a title, a scenario and a diagram holding `<script>`, `</script>`, `&` and
   quotes are shown as text; a scope or ID that would leave `DIR` is refused.
6. **Failures**: an unreadable requirement gives the message and a non-zero exit, and existing HTML
   files keep their content.
7. **Matrices**: one test per row of the coverage mode table and of the source link table, plus the
   SSH form, a remote address holding a token, and a project in a subfolder of its repository.
8. **Live markers**: with frontmatter lists left out of date on purpose, the pages show the markers.
9. **Installed wheel**: `tests/test_acceptance_okfreq.py`, in the test of
   StRS-OKFSCHEMA-OKFREQ-001#S3, runs both options from the installed product on a project with a
   use case diagram. This proves that the stylesheet, the script, Mermaid and its licence ship.
10. **Faithful to the Studio**, once at delivery: `--html-site` runs on the Studio's own
    requirements at abe058dd, with the output written outside that repository. The figures, and the
    text of the home page, one area, one use case with several paths and a diagram, and one
    behaviour, are compared with the Studio's generated site. Each difference is listed, and is one
    that this specification names.
11. **In a browser**, once at delivery, opened from disk, on this repository's reports and the
    Studio's, at a wide and a narrow width: navigation, Search, History, Play, maps with and without
    cited behaviours, a diagram, a diagram Mermaid refuses, and a reading without JavaScript. No
    browser dependency is added to the project. Screenshots show neither the user name nor the home
    folder.
12. `okfreq update-coverage --check`, `okfreq validate` and `okfreq lint --check` are clean on
    `requirements`, and `just preflight` passes with its 95% coverage threshold. The delivery report
    gives the size of the wheel before and after.

Host: the content does not depend on it; paths in the pages are relative to the project or the
repository, with `/`. The installed-product tests skip Windows, so checks 1 to 8 also run there, in
the existing `cross-platform` CI job.

## Questions for the Chief of Staff

1. **What the single page shows.** The answer says "little detail" and no more.
   Recommended: the project's title and date, the Studio's figures and table per area, then for each
   area its use cases and, under each, its behaviours, one line each: ID, title, and whether it is
   implemented and tested. No scenarios, file lists, maps, use case diagrams, search or retired
   requirements. Without diagrams the file does not need Mermaid; with them, it would grow by
   5.5 MB.
2. **A `DIR` that already has files.** A second run must not leave pages of requirements that no
   longer exist, nor delete files that are not its own.
   Recommended: the site keeps a small list of the files it wrote; the next run replaces them,
   removes those no longer generated, and touches nothing else. The alternatives are to overwrite
   and leave old pages, or to refuse a folder that is not empty.
3. **`generate-report` with no option.** Today it writes JSON, JSON Schema and Markdown in `dist/`.
   Does it also write the HTML reports?
   Recommended: no, they are written only when asked for, so existing uses do not change.
4. **Example output in the repository.** `examples/okfreq-examples/dist/` holds the JSON and
   Markdown reports, refreshed by `just refresh-okfreq-examples`. Do the HTML reports go there too?
   Recommended: no. The site is many files, and its links carry the commit, so every refresh would
   change them; `showcase.py` proves the options instead.
5. **Tiers other than StRS and SwRS.** okfreq lets a project configure other tiers; the Studio knows
   only these two.
   Recommended: a requirement of another tier gets a page like a behaviour's, listed in its area
   under its tier's name, so that none is silently missing. The alternative is to leave them out and
   say so on the home page.
