# okfreq: draw Mermaid diagrams as SVG with themable colours

## Goal

When `okfreq generate-report` writes an HTML report, okfreq draws each use case diagram as
SVG itself. Every site that shows the report then shows the same drawing without drawing it
again: okf-schema's own site, its Read the Docs view and Markdown OKF Studio. The drawing is
black and white by default and fits any theme. Every colour in it is a CSS custom property
with a neutral default, so a host changes the look by setting variables only. Studio sets its
cream and a dark site sets dark values.

Acceptance (the user's): Studio draws none of its 104 diagrams itself, and it gets the same
cream look as today by setting variables only.

The work is part of 0.20.0, in the running batch batch-02. It comes after
`okfreq-neutral-default-theme-and-a-guide`, whose neutral colours are the drawing's defaults
and whose guide gets the diagram variables, and after
`okfreq-close-the-gaps-studio-found-in-it`. 0.20.0 waits for this CR.

## Where things stand on main 48d40f0

- `html_model.parse_use_case_diagram` takes the first ```` ```mermaid ```` fence of a use
  case's `### Use case diagram` section (`src/okf_schema/okfreq/html_model.py`, about line 369).
- `html_pages.use_case_page` writes it as
  `<figure class="ucd"><pre class="mermaid">…</pre><p class="ucd-fail" hidden>…</p></figure>`.
  `document()` adds `mermaid.min.js` and `MERMAID_LOADER` to the page, and the reader's
  browser draws the diagram with `MERMAID_THEME` (theme `base`, hex colours).
- `html_report._site_from_model` writes `mermaid.min.js` beside the site when a diagram
  exists. `_chunks_from_model` never writes it, so a host shows the source text or draws the
  diagram itself. The manifest gives the source as `pages[].diagram`
  (`html_manifest._page`).
- The single page (`html_single.render_single`) shows no diagram.
- `src/okf_schema/okfreq/html_assets/mermaid.min.js` is Mermaid 12.4.1, unmodified, with
  `mermaid.LICENSE` and `mermaid.NOTICE` beside it. This is the pinned, shipped Mermaid 12
  that mermaid-svg-Q2 asks for. Studio has 12.2.0 installed (same major version).
- okf-schema's own bundle `requirements/` has no use case diagram today. The example bundle
  `examples/okfreq-examples/` has one flowchart in `StRS-CORE-001.md`, written by the
  `refresh-okfreq-examples` recipe (`justfile`, about line 194).

## Decisions this specification carries (from `02-answers.md`)

- okfreq draws at generation time. The host does not draw from the source, and okfreq has
  no drawing engine of its own. This replaces studio-share-Q14 and settles studio-share-Q31.
- It reuses Studio's engine: Mermaid with theme `base`, in a headless Chromium driven by
  Playwright. One browser per run, started only when a diagram exists. The steps are
  `mermaid.initialize({startOnLoad:false, securityLevel:"strict", theme:"base",
  themeVariables})`, then `await document.fonts.ready`, then one `mermaid.render(id, text)`
  per diagram.
- mermaid-svg-Q1 (A): the browser comes from an optional extra, `okf-schema[diagrams]`
  (Python `playwright`, then `playwright install chromium`). Without it, the diagram keeps
  its Mermaid source and okfreq prints a warning that says what to install. The CI job that
  publishes okf-schema's own report fails instead of warning.
- mermaid-svg-Q2 (A): Mermaid 12, Studio's major version, is pinned and shipped in the
  package. The drawing uses no network and comes out the same everywhere.
- mermaid-svg-Q3 (A): colours use sentinels. Each colour role gets a unique sentinel in
  `themeVariables`. Every role is set, so Mermaid derives none. In the style block and in
  attributes, each sentinel is replaced exactly by `var(--okfreq-<name>, <neutral default>)`.
  CSS rules on Mermaid's classes come on top. A test fails on any literal colour left in a
  drawing. (Passing `var()` through `themeVariables` breaks Mermaid's colour maths, so the
  mapping is done on the drawn SVG.)
- mermaid-svg-Q4 (A): the same diagram gives the same SVG on two machines. Internal ids come
  from the requirement ID. A test compares a drawing with an example checked into the
  repository. See open question 1.
- mermaid-svg-Q5 (A): running batch batch-02. 0.20.0 waits for this CR, which is the last of
  the three.
- mermaid-svg-Q6 (A): when Mermaid refuses a diagram, generation stops, as in Studio, with
  `Cannot draw the use case diagram of <id> (<file>): <mermaid message>`.
- The intent's list: draw all three kinds in Studio's 104 real diagrams. These are
  `sequenceDiagram` (74), `stateDiagram-v2` (21) and `flowchart LR` (9), with the syntax they
  use: `participant … as …`, `alt`/`opt`/`note`, `state "…" as …`, `[*]`, labelled and
  dotted links, and the `[(` and `{{` shapes. None of them uses subgraph, classDef, style,
  click or init.
- Each drawing has a role and a text alternative for screen readers. The Mermaid source
  stays in the manifest.
- The single page, the site, the chunks and okf-schema's own published report show the
  drawings.

## What changes

### Drawing (new module `src/okf_schema/okfreq/html_diagrams.py`)

- It draws every active use case diagram of the model in one Chromium. The browser starts
  only when at least one diagram exists. It runs Python Playwright's sync API on a blank
  page and loads the packaged `html_assets/mermaid.min.js` with `add_script_tag(content=…)`,
  so there is no network access and no file URL. Then come the
  `initialize` / `fonts.ready` / `render` steps above, with `securityLevel:"strict"` and
  Studio's other settings left as they are (for example HTML labels in flowcharts).
- The `render` id is `ucd-<requirement ID>`. Mermaid prefixes its internal ids (markers,
  gradients, clip paths) with that id, so two drawings on one page never clash and nothing
  depends on run order or randomness. A drawing must contain no id or value that comes from
  the time, a counter or chance.
- `themeVariables`: `background` is transparent. Every colour role of the base theme that
  the three kinds read gets its own sentinel, which is a fixed hex value used for nothing
  else: the primary, secondary and tertiary colours and borders, text, line, note, actor,
  signal, label box, loop, activation, sequence number, edge label background, cluster,
  title, node border, main background, state, transition, composite, alt background, special
  state, inner end and error colours. `fontFamily` is Studio's
  `system-ui,-apple-system,"Segoe UI",Roboto,sans-serif`. The coder lists the roles from
  Mermaid 12.4.1's base theme and the test of literal colours proves that none was missed.
- After `render`, each sentinel in the SVG's `<style>` and in every `style`, `fill`,
  `stroke`, `color`, `stop-color` and `flood-color` attribute (`#rrggbb`, `#rgb` and
  `rgb(…)` spellings, in any case) is replaced exactly by
  `var(--okfreq-<name>, <neutral default>)`. Each default is the neutral value of
  `okfreq-neutral-default-theme-and-a-guide` for the same name (see open question 2 for the
  names).
- The root `<svg>` gets `role="img"` and an `aria-label`. Its text is
  `Use case diagram of <ID>: <title>` (open question 7). Mermaid's own
  `aria-roledescription` stays.
- Failure: when Mermaid rejects a diagram, generation raises
  `RequirementError("Cannot draw the use case diagram of <id> (<file>): <mermaid message>")`.
  `<file>` is the requirement's path relative to the bundle. The reports are built in memory
  before anything is written (`build_html_reports`), so no file is written.
- No browser: when `playwright` cannot be imported, or Chromium will not start, okfreq
  draws nothing and prints one warning to standard error, after which the run succeeds:
  `okfreq: the use case diagrams are left as Mermaid source: install okf-schema[diagrams] and run "playwright install chromium" to draw them.`
  That is one warning per run, not one per diagram. The publishing job's failure is open
  question 4.
- Hostile text stays text. A label holding `<b>`, `<script>` or `&` reaches the SVG
  escaped by Mermaid's strict mode. The page holds no `<script>` element that came from a
  diagram.

### Pages, bodies and the single page

- Site (`html_pages.use_case_page`, `document`): when the diagram is drawn, the figure is
  `<figure class="ucd">` plus the SVG. The page has no `mermaid.min.js` script and no
  `MERMAID_LOADER`, and `html_report._site_from_model` does not write `mermaid.min.js`. When
  it is not drawn (no browser), see open question 3.
- Chunks (`body`, `_chunks_from_model`): the body holds the same `<figure class="ucd">` with
  the SVG. When it is not drawn, the body keeps today's `<pre class="mermaid">` and
  `ucd-fail` line. `mermaid.min.js` is still never written.
- Manifest (`html_manifest`): `pages[].diagram` keeps the Mermaid source. Format 1 and
  `format_version` stay as they are. There are additions only, and no field is removed.
- Single page (`html_single.render_single`): each use case with a diagram shows its drawing.
  Where it goes is open question 6. The page stays self-contained: it loads nothing and has
  no script, and its inline `CSS` holds the diagram rules of the stylesheet. Without a
  browser it shows the source as preformatted text.
- Stylesheet (`html_assets/viewer.css`, and the single page's CSS): add the rules on
  Mermaid's classes that Q3 calls for, in the stylesheet's existing low-specificity form
  `:where(.okfreq-report .ucd svg …):not(x-o …)`, so that a host rule naming a class still
  wins (SwRS-OKFSCHEMA-OKFREQ-019). Keep `.ucd svg{max-width:100%;height:auto}` and the
  fallback rule for `.mermaid:not([data-processed])`.
- `MERMAID_THEME` and `MERMAID_LOADER` stay only if the answer to open question 3 keeps
  drawing in the browser. Otherwise they are removed. The existing cream test
  (`test_no_cream_value_is_left_in_the_stylesheet_the_frame_the_diagram_theme_or_the_single_page`)
  then checks the drawing's defaults instead.

### Packaging, development setup and CI

- `pyproject.toml`: add `[project.optional-dependencies] diagrams = ["playwright>=<the
  version uv.lock resolves>"]`. The base dependencies do not change. `uv.lock` is
  refreshed.
- `justfile` `dev`: also install the extra and Chromium
  (`uv sync --all-groups --all-extras`, then `uv run -- playwright install chromium`). This
  matches Studio's `just dev`, which works on Windows without admin rights. A missing Chromium
  in the tests fails with a message naming `just dev`.
- `.github/workflows/ci.yml`:
  - `preflight` (ubuntu-latest, Python 3.12 and 3.13): `uv sync --all-groups --all-extras`,
    then `uv run --no-sync -- playwright install --with-deps chromium`, before
    `just preflight`.
  - `cross-platform` (macos-latest, windows-latest): the same sync, then
    `playwright install chromium` (no `--with-deps`). Open question 1 can change this.
  - `publish-requirements-site`: the same sync and Chromium install. With no browser, the job
    fails as open question 4 decides.
  - These runners differ from a local machine: no Chromium cache (each job downloads it, so
    expect about 150 MB and several tens of seconds per job), `--with-deps` needs `apt` with
    sudo (GitHub's Ubuntu runners have it), and the system fonts are not the developer's.
    Only the first CI run proves the download time, the Linux dependency install and the
    SVG comparison on each system.
- `.readthedocs.yaml`: unchanged while `requirements/` has no diagram. If open question 5
  adds one, Read the Docs needs the extra and Chromium in its build too.
- `mermaid.NOTICE`: its last line says how Mermaid is used now: drawn at generation and, if
  open question 3 keeps it, written beside a site that could not be drawn.

### Requirements (`requirements/`)

- New SwRS `requirements/tiers/swrs/okfreq/SwRS-OKFSCHEMA-OKFREQ-020.md`, "Draw use case
  diagrams at generation". It derives from `StRS-OKFSCHEMA-OKFREQ-001` and has these
  scenarios: S1 draw the three kinds; S2 colours as variables, no literal colour; S3 same
  SVG from the same source (ids from the requirement ID); S4 role and text alternative;
  S5 no browser gives the source and the warning; S6 a diagram Mermaid refuses stops
  generation with the message; S7 hostile text stays text. It lists
  `documentation_files`, `agent_skill_files` and `example_files` with the files below.
- Amend SwRS-OKFSCHEMA-OKFREQ-016 S-scenario of the site, which today says
  "only because a diagram exists, `mermaid.min.js`" (about line 100). Amend the
  cream-palette scenario (about line 188), which names "the diagram theme". Amend
  SwRS-OKFSCHEMA-OKFREQ-018 S1 (bodies hold the SVG; `mermaid.min.js` is still not written)
  and its manifest scenario (`diagram` is still the source). Add the diagram variables and
  classes to SwRS-OKFSCHEMA-OKFREQ-019 S1 and S5.
- Add the markers `@implements_req` and `@tests_req …#S<n>`. Run
  `okfreq update-coverage requirements`, `okfreq lint requirements --prose --check-links
  --project-root .` and the other checks of `requirements/guidelines/project.guidelines.md`.
  Append an entry to `requirements/tiers/log.md`.

### Human documentation (`docs/source/`)

- `reference/okfreq-report-formats.md`: rewrite the "Diagrams" section
  (`(okfreq-formats-diagrams)=`) and the body rule at about line 88. A drawn diagram is an
  inline `<svg role="img">` in `figure.ucd`, and an undrawn one keeps `<pre class="mermaid">`.
  Also cover the manifest `diagram` field, the table of diagram variables with their
  defaults, Mermaid's classes that may be styled, and the `mermaid.min.js` note at about
  line 63.
- `reference/okfreq-cli.md` and `reference/requirements-report.md`: when diagrams are
  drawn, the warning, the error message, and the extra.
- `installation.md`: the `diagrams` extra, `playwright install chromium`
  (`--with-deps` on Linux CI), and what happens without it.
- The how-to guide added by `okfreq-neutral-default-theme-and-a-guide` gets a section on
  diagrams: what arrives drawn, which variables to set, a worked example with Studio's cream
  values from `02-answers.md`, light and dark, and what to check.
- `explanation/project-feature-coverage.md`: a row for diagram drawing and its evidence.

### Standalone agent skill (`skills/okfreq/`)

- `references/embedding.md`: rewrite "Diagrams" (about line 381), the class rows `ucd`,
  `mermaid` and `ucd-fail` (about lines 158-160), the variables table and the
  checklist line "Diagrams: the source reads as text, or the drawing shows" (about line 516).
- `references/operations.md` and `SKILL.md`: say how to install the extra and what the
  warning means, and route to `references/embedding.md` for the variables. Check that every
  file is shipped in the wheel (`okf_schema/skills`).

### Examples (`examples/`)

- `justfile` `refresh-okfreq-examples` also writes the drawn SVG of `StRS-CORE-001`'s
  flowchart to `examples/okfreq-examples/dist/requirements-use-case-diagram.svg`. This is the
  checked-in example that mermaid-svg-Q4 compares against. `requirements-manifest.json` is
  regenerated.
- `examples/okfreq-examples/showcase.py`: at about line 361 it asserts that the chunks have
  no `mermaid.min.js`. Keep that assertion and add one that the use case body holds an
  `<svg role="img">` whose colours are all `var(--okfreq-…)`.

## Out of scope

- A drawing engine for Mermaid written in-house, a port to Python, a Node-only renderer and
  an online service, which would send the requirements outside.
- Changing Studio's code. Studio's own trial is how it accepts this CR.
- Diagram kinds other than the three, and subgraph, classDef, style, click and init
  (Studio's diagrams use none of them). These are drawn if Mermaid draws them, but they are
  not tested.
- A dark theme shipped by okfreq. The defaults stay neutral, and a dark host sets the
  variables.
- Fonts as variables: the measured font is part of the layout (see open question 1).
- The contract changes of `okfreq-close-the-gaps-studio-found-in-it` and the neutral
  defaults of `okfreq-neutral-default-theme-and-a-guide`, which those CRs deliver.

## Evidence

Run each check at the head under test, against the shipped files (`html_assets/…`,
`examples/okfreq-examples/dist/…`, `skills/…`), not against copies.

1. Three kinds: a test bundle has one use case for each kind. Its sources use every listed
   piece of syntax: `participant X as Y`, `alt`/`else`, `opt`, `note over`,
   `state "…" as s1`, `[*] --> s1`, a labelled link, a dotted link (`-.->` or `-->>`), a
   `[(db)]` node and a `{{decision}}` node. `--html-site`, `--html-chunks` and
   `--html-single` each give one `<svg role="img" aria-label="Use case diagram of <ID>: …">`
   per use case, and no `<pre class="mermaid">`.
2. No literal colour: in every drawing from check 1, outside the fallback of a `var()`,
   there is no `#hex`, no `rgb(`/`rgba(`/`hsl(`, and no named colour other than `none`,
   `transparent` and `currentColor`. Every colour is `var(--okfreq-<name>, <default>)`, and
   each default equals that name's default in `viewer.css`.
3. Same SVG: two runs on the same machine give identical bytes. The test of the example
   compares the drawing with `examples/okfreq-examples/dist/requirements-use-case-diagram.svg`
   byte for byte. On the systems where open question 1 says it must hold, the CI jobs pass.
4. Ids: every `id` in a drawing starts with `ucd-<ID>`. Two use cases on the single page
   have no shared id.
5. No browser: with `playwright` made unimportable (monkeypatched) and with Chromium made to
   fail at launch, the run succeeds. The warning appears exactly once on standard error. The
   bodies keep `<pre class="mermaid">` with the source, and the site does what open
   question 3 says.
6. Refusal: a use case whose fence is `flowchart LR\n  a -->` stops the run with exit code 1
   and `Cannot draw the use case diagram of <ID> (<file>): ` followed by Mermaid's message.
   No file is written.
7. Hostile text: a label with `<script>alert(1)</script>` and `<b>` gives no `<script`
   inside the figure, and the text is readable.
8. Manifest: `pages[].diagram` is still the exact source, `format_version` is still 1, and
   `examples/okfreq-examples/dist/requirements-manifest.json` matches what the command
   writes.
9. Studio's cream, by variables only: a Playwright test draws each of the three sources
   twice. The first drawing uses Studio's cream `themeVariables` from `02-answers.md`
   directly, the way Studio draws today. The second is okfreq's drawing in a page where only
   the `--okfreq-*` diagram variables are set to the cream values the guide documents. A
   screenshot of each figure differs by at most 1% of pixels. Studio's trial on 734 pages
   reported 0 to 0.68%.
10. Dark: the same page with dark values set shows no default (neutral) colour in the
    figure's computed fills and strokes.
11. The single page: it still has no `<script>` and no external resource, and it shows the
    drawings where open question 6 says.
12. CI: the `preflight`, `cross-platform` and `publish-requirements-site` jobs are green
    with Chromium installed. The publish job is red when the browser is missing (open
    question 4). Show this locally with the command the job runs and the browser absent.
13. Docs and skill: `just docs` builds, and `tests/test_docs_okfreq_report.py` still passes,
    with `test_the_diagram_page_has_its_script_and_blocks` updated so that the drawn page
    has an SVG and no Mermaid script. `skills/okfreq/references/embedding.md` is in the
    built wheel.
14. `just preflight` passes: style, lint, requirements lint, release notes check, typecheck
    (`ty` and `mypy` with `playwright` installed) and tests, with coverage still at least
    95%. Its generated diffs are reviewed.

Host and default matrix (the outcome depends on the browser being present):

- extra and Chromium present, any OS: drawn SVG in the site, chunks and single page.
- extra absent: source kept, one warning, exit 0. The publishing job fails (question 4).
- extra present, Chromium not installed or not starting: same as extra absent.
- a diagram Mermaid refuses, browser present: exit 1 with the message, nothing written.
- no diagram in the bundle: no browser started, no warning, even without the extra.

## Questions for the Chief of Staff

1. Same SVG across systems. Mermaid lays out text with the fonts the browser finds, and
   `system-ui` is Segoe UI on Windows and something else on macOS and Linux, so widths and
   coordinates differ. The comparison with a checked-in SVG (Q4) cannot pass in both
   `preflight` (Linux) and `cross-platform` (Windows, macOS). Options:
   (A) ship one open font with okfreq and use it for both measuring and display, which adds
   an asset that hosts must load too;
   (B) "same SVG on two machines" means two machines of the same system: compare bytes on
   Linux only (the CI and publishing system), and on Windows and macOS check only the
   structure (kinds, ids, no literal colour);
   (C) compare after rounding the coordinates.
   B is recommended: it keeps Studio's font and look.
2. Variable names. Should the drawing reuse the existing names (`--okfreq-bg`, `-ink`,
   `-line`, `-soft`, `-quote-bg`, `-paper`, onto which today's `MERMAID_THEME` already maps
   one to one), or get dedicated ones such as `--okfreq-diagram-fill`, `-text`, `-border`,
   `-line`, `-alt`, `-note`, each falling back to an existing name and then its neutral
   default (`var(--okfreq-diagram-fill, var(--okfreq-bg, #ffffff))`)? Dedicated names are
   recommended: Studio's diagram cream (#fbf8f1, #d6cdbd, …) is not proven equal to its page
   variables, and a dark host still gets dark drawings for free.
3. No browser, on the site: keep drawing in the reader's browser as today (`mermaid.min.js`
   written beside the site, `MERMAID_LOADER`, `ucd-fail`), or show only the source text, as
   in the chunks? Keeping today's behaviour is recommended, so that nobody loses a drawing.
4. How the publishing job fails without a browser. Options: (A) a new
   `okfreq generate-report` option, for example `--require-diagrams`, that makes the
   warning an error (documented in `okfreq-cli.md`); (B) the job checks okfreq's standard
   error for the warning. A is recommended.
5. okf-schema's own report has no diagram, because `requirements/` has none. Add a use case
   diagram to `StRS-OKFSCHEMA-OKFREQ-001`, so that the Pages site and the Read the Docs view
   show a drawing? That also needs the extra and Chromium in `.readthedocs.yaml`
   (apt packages for Chromium's libraries).
6. The single page lists requirements in tables. Where do the drawings go: (A) a "Use case
   diagrams" section after the table "Every active requirement", one figure per use case
   headed by its ID and title; or (B) a row under each use case in that table? A is
   recommended.
7. Text alternative: is `Use case diagram of <ID>: <title>` right, or should a diagram's own
   `accTitle`/`accDescr` win when the source has one?
8. Studio's `mermaid-samples.md` is not in the CR folder. Should it be copied under
   `references/`, so the coder's fixtures can use real samples?
