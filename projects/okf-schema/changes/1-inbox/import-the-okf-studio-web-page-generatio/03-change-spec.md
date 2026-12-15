# okfreq generate-report: one-page and multi-page HTML reports

Short name: `studio-import`. Destination: running batch `batch-02`, after `okf-03`
(`okf-0-3-compatibility-for-okf-schema-and`): this change starts from a `main` that contains it. No
question is open.

## Goal

OKF Studio generates web pages from the okfreq reports, and it works very well. `okfreq` gets that
generation, in the command that already writes the reports. `okfreq generate-report` can write two
HTML reports: a single page with little detail, and a complete multi-page site in which a reader
goes from areas to use cases, to behaviours, to the code and tests, as in the Studio. The single
page is for a reader such as a quality auditor, who understands at once what they see without
knowing `okfreq`. Any project that uses `okfreq` gets both from the installed Python package,
without Node.

Code read for this specification: okf-schema `main` at 867ad5b (0.19.0), before `okf-03`; OKF Studio
at abe058dd. What `okf-03` changes here is in "What exists today", from its specification.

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
| Q14 Single page | First a fixed SVG diagram: the levels StRS, SwRS, code and tests, with named links and counts. Then a sentence per box, the table per area, one line per requirement with its implemented and tested state, and a "how to read this page" panel of about five lines. Goal: a quality auditor understands at once what they see without knowing okfreq. |
| Q15 Existing site folder | Overwrite everything in the `--html-site` folder, no warning. |
| Q16 Other tiers | A page like a behaviour's, listed under the tier's name; nothing goes missing silently. |
| Q17 Defaults | `generate-report` with no option writes no HTML. The example's HTML reports are not checked in under `examples/okfreq-examples/dist/`; `showcase.py` proves the options. |
| Q18 Folder contents | Files the new site does not generate stay; the command deletes nothing. The documentation tells the user to empty the folder first for a clean site. |
| Q19 Retired requirements on the single page | Only active requirements are listed, with one sentence giving the number of retired ones. Coverage figures count the active ones only. |
| Q20 Retired behaviours | Both HTML reports ignore retired behaviours when they decide a use case's state, so they may differ from the JSON and Markdown reports. |
| Q21 After `okf-03` | `okf-03` moves the JSON report to `format_version` 3, with `superseded_by` as one ID and a new `replaced_by`. This change lands after it and reads both. |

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

`report(root)` decides a use case's tested state (`stakeholder_test_coverage`) from all the behaviours
that derive from it, retired ones included.

**After `okf-03`.** `report(root)` has `format_version` 3. For each requirement it gives
`superseded_by`, the ID of the main replacement, and `replaced_by`, the list of the other
replacements' IDs. Before, `superseded_by` was the list of them all. `supersedes`, the inverse, stays
a list of IDs and covers both fields. A file that still holds a list in `superseded_by` is a
validation error, and the list is no longer read.

## What changes

### 1. Command (`src/okf_schema/okfreq/cli.py`)

- `okfreq generate-report [PATH]` gains `--html-single FILE` and `--html-site DIR/`. They combine
  with each other and with the two existing options. When at least one output option is given, only
  what is asked for is written.
- `Generated: …` also lists the single file and the site's `index.html`.
- The existing options and their files stay as `okf-03` leaves them, `format_version` 3 included.
  With no option the command writes the same three files as before, and no HTML (Q17).
- Both HTML reports are built whole in memory before either is written. A bundle that cannot be
  read gives the existing `RequirementError` message and a non-zero exit, and no HTML file is
  written or replaced.
- A `FILE` that is a folder, or a `DIR` that is a file, is an error that names the path. Missing
  parent folders are created.
- A `DIR` that already has files is overwritten (Q15): no warning, no confirmation, no refusal.
  Every generated file replaces the one at the same path. Every other file in `DIR` stays, and the
  command deletes nothing (Q18). The page of a requirement that is gone or retired since the last
  run therefore still opens at its old address, but no page or search result of the new site links
  to it.
- The help text and the docstring describe the options, with a `versionchanged` note.

### 2. Generator (`src/okf_schema/okfreq/`)

- A new Python module, for example `html_report.py`, with the stylesheet, the script and Mermaid as
  package files beside it. It has one write function per report, next to `write_json_report` and
  `write_markdown_report` in role, and writes through `_atomic_write`.
- It works from `report(root)` and `marker_scan(root)`: no JSON file has to exist first.
- Retired requirements are those whose lifecycle is `superseded`, `deprecated` or `archived`, read
  from the project's configured lifecycle field. Every figure of both reports, percentages included,
  is counted from the active records of `report(root)`. Its `totals` and `scopes` are not used: they
  also count a retired requirement that has no marker exemption.
- A use case's tested state is decided again for the two HTML reports, without its retired behaviours
  (Q20). The rule is that of the project's coverage mode (table in section 5), applied to what the
  `stakeholder_test_coverage` of its record holds once the retired behaviours are taken out of
  `linked_swrs`. A use case whose behaviours are all retired has none left, so it is not tested. The
  result is the one used everywhere in both reports: list, areas, figures. `report(root)` does not
  change, so the JSON and Markdown reports keep their own state.
- The replacements of a retired requirement are its `superseded_by` and its `replaced_by` together
  (Q21), as `report(root)` gives them. The old list form gets no reading of its own here.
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

One file in the Studio's look, with its stylesheet inline, readable offline, without JavaScript and
when printed. It is written for a reader who does not know `okfreq` (Q14). Under the project's title
and the date of the report, in this order:

1. **The diagram.** An SVG drawn by the Python code, not by Mermaid, which the single page does not
   need. Its four boxes and four links are the same for every project; only the counts change. It
   has a title and a description for screen readers, and stays readable at phone width.

   | Box | Count |
   |---|---|
   | Use cases (StRS) | active StRS |
   | Behaviours (SwRS) | active SwRS |
   | Code | files that hold an implementation marker of an active SwRS |
   | Tests | files that hold a test or acceptance marker of an active StRS or SwRS |

   | Link, from → to | Name | Count |
   |---|---|---|
   | Behaviours → Use cases | derives from | active SwRS that derive from an active StRS, of all active SwRS |
   | Code → Behaviours | implements | implemented SwRS, of those that need markers |
   | Tests → Behaviours | tests | tested SwRS, of those that need markers |
   | Tests → Use cases | tests | active StRS with at least one test or acceptance marker, of all active StRS |

2. **A sentence per box**, saying what it is in plain words: what a user does and gets, from start
   to end; one rule the software follows, small enough to test on its own; the files that implement
   the behaviours; the tests that check them.
3. **The table per area**: the Studio's columns and total line, without links.
4. **One line per active requirement**, grouped by area: ID, title, implemented, tested. Each use
   case is followed by its behaviours, indented. A behaviour appears once, under its first active use case.
   When that use case is in another area, or when there is none, the behaviour is listed after the
   use cases of its own area, with the IDs it derives from. Requirements of another tier follow,
   under the tier's name. One sentence under the list gives the number of retired requirements, all
   tiers together, and says that they are not listed or counted above (Q19). Numbers in
   `retired_ids` are not part of it: those requirements no longer have a file.
5. **How to read this page**, a panel of about five lines:
   - each line of the list is one requirement, and a use case is followed by its behaviours;
   - "implemented" means that a source file names the requirement in a marker;
   - "tested" means that a test names it; it does not say that the test ran or passed;
   - when a use case counts as tested, in plain words for the project's coverage mode, and that its
     retired behaviours do not count;
   - what "exempt" and `n/a` mean.

The states are words, never a colour alone: "yes" or "no", "exempt" for a requirement with a marker
exemption, and `n/a` where `report(root)` computes none. A use case's implemented state is always
`n/a`, since its behaviours are what is implemented. Its tested state is the one of section 2, so a
retired behaviour, which the page does not list, never makes it "no" (Q20).

The page leaves out scenarios, file lists, metro maps, use case diagrams, search, History and Play:
they are in the site.

### 4. Site (`--html-site`)

```text
DIR/index.html                  home
DIR/<scope>/index.html          one page per area
DIR/<scope>/<ID>/index.html     one page per active requirement, whatever its tier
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
  only with History on, with their replacements: "superseded by" names them all, the main one and
  those of `replaced_by`, in ID order as in the Studio, each active one linked. "Replaces", on the
  page of any of them, names the retired requirement.
- **Search**: areas, use cases, behaviours and files; the Studio's ID rules (`block-14` finds
  BLOCK-014 and not BLOCK-140; a bare number matches the last part of an ID); ID matches first; 30
  results at most; arrows, Enter and Escape.
- **Play**: walks a path on the map; does nothing when the reader asks for reduced motion.
- **Without JavaScript** every page reads, and Search and Play are hidden. History still works on
  the page when the browser refuses `localStorage`; the choice is then not remembered.

Not carried over, because they belong to the Studio's site: the site header and its links, the
favicon, the social cards and their pictures, the redirect page, and the "report" or "trace file
was not generated" messages, since both are always computed.

In both reports, a linked test is a marker, not proof that the test ran or passed, and the pages say
so. An empty bundle gives readable pages with zero counts and `n/a` percentages.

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

**Other tiers (Q16).** `requirements/config.yml` can declare tiers besides StRS and SwRS, for example
an architecture tier between the two. The Studio skips their requirements. Here:

- Each active one has a page like a behaviour's, whose label is its tier's name instead of
  "Behaviour". The page names what it derives from and what derives from it.
- The area page lists them after the use cases, one group per tier under the tier's name, and
  search finds them under that name. The home page gives each tier's count below the three layers.
  An area that holds only such requirements is still an area.
- A behaviour that derives from no active use case is listed on its area page too. The Studio's
  pages reach it only by search.
- The figures for use cases and behaviours stay those of StRS and SwRS. Another tier has its own
  line: how many, implemented, tested. `report(root)` computes coverage only for tiers that no other
  tier derives from, and `marker_scan(root)` lists no file for the others, so those read `n/a`.
  SwRS follow the same rule in a project that puts a tier below them.
- The single page names each of these tiers with its count in a line under the diagram, whose four
  boxes do not change, and lists their requirements as section 3 says.
- Retired requirements of these tiers are treated like the others.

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

**Coverage modes.** The Studio's project uses the mode `linked-swrs-and-validation-test`, this
repository `linked-swrs-and-acceptance-paths`. As in the Studio, the path and scenario figures, the
"missing" tags and the per-path Tested by and Accepted by do not depend on the mode: they come from
the `scenarios:` a requirement declares and from the `scenario_markers` of `marker_scan(root)`.
`report(root)` counts paths in the last mode only, so its path figures are not used. The figures read
`n/a`, not zero, when no active requirement concerned declares a scenario. The mode decides only
what follows, where "behaviours" are the active ones (Q20):

| `strs_test_coverage_mode` | A use case counts as tested when | Its test markers that name no path |
|---|---|---|
| absent or `linked-swrs` (default) | it has behaviours and all are tested | listed under Tested by |
| `linked-swrs-and-validation-test` | the same, and a test names the use case itself | listed under Tested by |
| `linked-swrs-and-acceptance-paths` | it has behaviours, all are tested or exempt, and every path is accepted or waived | listed only when it declares no path, since they do not count otherwise |

**Retired behaviours and a use case's state (Q20).** The Studio shows the state of `report(root)`,
which counts retired behaviours. The two HTML reports do not, so their "StRS covered" figure can be
higher than the Studio's: on the Studio's own requirements at abe058dd, 7 of 102 active use cases
instead of 2. Nothing changes for this repository, which has no retired requirement. The sentence
under that figure says that retired behaviours do not count, beside the Studio's words on the
coverage mode.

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
  It also says that files already in `DIR` are overwritten without a warning, that the others stay,
  and that the user empties the folder first for a clean site (Q18). It says why a use case can read
  as tested in HTML and as missing in JSON and Markdown: HTML ignores retired behaviours (Q20).
  `docs/source/tutorials/okfreq-traceability.md` shows the options once where it runs
  `generate-report`. `README.md` mentions HTML where it names the generated reports, and so does the
  figure `docs/source/_static/okfreq-authored-generated.svg`.
- **Agent skills**: `skills/okfreq/references/operations.md` and
  `skills/okfreq-gardening/SKILL.md`, where they run `generate-report`. The first also gives that
  difference between the reports, so that an agent does not take it for a fault.
- **Scaffold guidance**: the shipped
  `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` names the report options,
  so it gains the new ones. Then `just refresh-requirements-guideline`; the installed copy is never
  edited.
- **Requirements**: one new SwRS created with `okfreq new swrs` in scope `okfreq`, deriving from
  StRS-OKFSCHEMA-OKFREQ-001, or two if one `SHALL` cannot hold both reports. Numbered scenarios
  cover the single page, the site, an existing site folder, retired requirements, another tier,
  uncited paths, hostile text, the empty bundle and the unreadable bundle. Real markers in code and
  tests, an entry in `requirements/tiers/log.md`, new test files added to `scopes.okfreq.test_dirs` in
  `requirements/config.yml`.
- **Examples**: `examples/okfreq-examples/showcase.py` runs both options in its disposable project
  and checks the result. No HTML report is checked in under `examples/okfreq-examples/dist/`, and
  `just refresh-okfreq-examples` writes none (Q17).
- **Project tasks and map**: `just requirements-report` also writes this repository's two HTML
  reports under `dist/`. `docs/source/explanation/project-feature-coverage.md` gains HTML in its
  row "JSON, JSON Schema and Markdown reports".

## Out of scope

- Any change in the OKF Studio repository, including moving its site to the new command.
- A new `okfreq report` command, or a new configuration key.
- A server, a hosted or published site, a dark theme.
- New content in the JSON, JSON Schema or Markdown reports, or in the files written with no option.
- HTML reports checked in with the examples.
- CI workflow files: the HTML reports are not added to the uploaded artifact.
- Rewriting this repository's main paths so that they cite behaviours.
- A check of Mermaid fences in `okfreq validate`.
- An option that empties the site folder, or a warning about old files in it.
- A change to what `report(root)` counts: the use case states of the JSON and Markdown reports stay as
  they are (Q20).
- The supersession format itself, `format_version` 3 and the migration of existing requirements: they
  belong to `okf-03`.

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
   exactly the files asked for; no option writes the same three files as before and no HTML, with
   `format_version` 3. A second run
   into the same `DIR`, after a requirement changed, replaces the pages without a message; a
   foreign file and the page of a requirement that is gone are still there, byte for byte, and
   nothing in the new site links to them. The tests of the existing options still pass.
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
10. **Faithful to the Studio**, once at delivery, on a disposable clone of the Studio at abe058dd; its
    repository is never written to.
    - The Studio's 606 superseded requirements hold the old list in `superseded_by` (592 with one ID,
      14 with several), which `okf-03` no longer reads. In the clone, and only there, they are put in
      the new form first: one path, the other IDs in `replaced_by`, and the two properties in the
      clone's base schema. Which one becomes the main one does not matter here, since both sites
      name them all in ID order.
    - The Studio's side of the comparison is its own generated site, built from the untouched
      requirements with okf-schema 0.19.0, the version its lock file holds.
    - The figures, and the text of the home page, one area, one use case with several paths and a
      diagram, one behaviour, and one behaviour that replaces a retired one, are compared. Each
      difference is listed, and is one that this specification names. "StRS covered" is one of them:
      7 of 102, and 2 of 102 in the Studio (Q20).
11. **In a browser**, once at delivery, opened from disk, on this repository's reports and those of
    the clone of check 10, at a wide and a narrow width: navigation, Search, History, Play, maps with and without
    cited behaviours, a diagram, a diagram Mermaid refuses, and a reading without JavaScript. No
    browser dependency is added to the project. Screenshots show neither the user name nor the home
    folder.
12. **Single page**: on this repository, the parts come in the order of section 3, every active
    requirement has exactly one line, and the diagram's counts equal those counted from the active
    records of `report(root)`, from `marker_scan(root)` for the files, and those of the table's total
    line where it has the same figure. On prepared bundles: an exempt behaviour, a behaviour without
    a use case, one whose use case is in another area, and retired requirements. No shipped
    requirement is retired, so a prepared bundle holds one of each retired lifecycle, one of them
    without a marker exemption: none has a line, the sentence gives their number, and every figure
    of both reports, the use cases' tested state included, is the same as without them; only the
    counts of retired requirements differ. Once at delivery, pictures of the page at a wide and a
    narrow width go with the delivery report, so that the user judges whether an auditor understands
    it at once.
13. **Other tiers**: a prepared bundle with a tier between StRS and SwRS, and one with a tier below
    SwRS, since no shipped requirement has another tier. Every active requirement has its page, is
    reached by links from the home page, and has its line in the single page; uncomputed states read
    `n/a`.
14. **Retired behaviours and replacements**, on prepared bundles, since no shipped requirement is
    retired:
    - in each coverage mode, a use case whose active behaviours meet the rule and which has an
      untested retired one is tested in both HTML reports, while the JSON report of the same run
      says `missing`; one whose behaviours are all retired is not tested;
    - a requirement superseded by `okfreq supersede OLD NEW1 NEW2 NEW3`: the site names the three
      replacements with their links, and the page of each one names the retired requirement under
      "Replaces". The same with a single replacement and no `replaced_by`.
15. `okfreq update-coverage --check`, `okfreq validate` and `okfreq lint --check` are clean on
    `requirements`, and `just preflight` passes with its 95% coverage threshold. The delivery report
    gives the size of the wheel before and after.

Host: the content does not depend on it; paths in the pages are relative to the project or the
repository, with `/`. The installed-product tests skip Windows, so checks 1 to 8, and the tests of
checks 12 to 14, also run there, in the existing `cross-platform` CI job.

## Questions for the Chief of Staff

None.
