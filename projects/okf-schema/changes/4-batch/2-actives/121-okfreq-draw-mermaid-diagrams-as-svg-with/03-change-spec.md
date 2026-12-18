# okfreq: draw Mermaid diagrams as SVG with themable colours

## Goal

When `okfreq generate-report` writes an HTML report, okfreq draws each use case diagram as
SVG itself. Every site that shows the report then shows the same drawing without drawing it
again: okf-schema's own GitHub Pages site, its Read the Docs view and Markdown OKF Studio.
The drawing is black and white by default and fits any theme. Every colour in it is a CSS
custom property with a neutral default, so a host changes the look by setting variables
only: Studio sets its cream, a dark site sets dark values.

Acceptance (the user's): Studio draws none of its 104 diagrams itself, and it gets the same
cream look as today by setting variables only.

The work is part of 0.20.0, in the running batch batch-02, and 0.20.0 waits for it. It comes
last of the three okfreq CRs, after `okfreq-neutral-default-theme-and-a-guide` (whose
neutral colours are the drawing's defaults and whose guide receives the diagram variables;
`depends.json` records it) and after `okfreq-close-the-gaps-studio-found-in-it`.

## Where things stand on main 48d40f0

- `html_model.parse_use_case_diagram` (`src/okf_schema/okfreq/html_model.py`, line 369)
  takes the first ```` ```mermaid ```` fence of a use case's `### Use case diagram` section.
- `html_pages.use_case_page` writes
  `<figure class="ucd"><pre class="mermaid">…</pre><p class="ucd-fail" hidden>…</p></figure>`.
  `document()` (`html_pages.py`, about line 178) adds `mermaid.min.js` and `MERMAID_LOADER`,
  and the reader's browser draws with `MERMAID_THEME` (`html_pages.py`, line 47: theme
  `base`, white `#ffffff`, ink `#2b2a27`, border `#d9d9d9`, line `#595959`, secondary
  `#f5f5f5`, tertiary `#fafafa`).
- `html_report._site_from_model` writes `mermaid.min.js` beside the site when a diagram
  exists. `_chunks_from_model` never writes it, so a host shows the source or draws the
  diagram itself. The manifest gives the source as `pages[].diagram` (`html_manifest._page`).
- The single page (`html_single.render_single`, line 216) shows no diagram.
- `src/okf_schema/okfreq/html_assets/mermaid.min.js` is Mermaid 12.4.1, unmodified, with
  `mermaid.LICENSE` and `mermaid.NOTICE`. This is the pinned, shipped Mermaid 12 of
  mermaid-svg-Q2. Studio has 12.2.0 installed (same major version).
- `viewer.css` already holds `--okfreq-bg #ffffff`, `--okfreq-ink #2b2a27`,
  `--okfreq-line #d9d9d9`, `--okfreq-soft #595959`, `--okfreq-quote-bg #f5f5f5` and
  `--okfreq-paper #fafafa`: today's `MERMAID_THEME` maps onto them one to one.
- okf-schema's `requirements/` has no use case diagram. The example bundle
  `examples/okfreq-examples/` has one flowchart in `StRS-CORE-001.md`, written by the
  `refresh-okfreq-examples` recipe (`justfile`, about line 194).
- The documentation builds its report view with the local Sphinx extension
  `docs/source/_ext/okfreq_report.py`, which runs `okfreq generate-report <bundle>
  --html-chunks <folder>` (`run_okfreq`, line 36) and shows standard error only when the
  command fails. `.readthedocs.yaml` installs with `uv sync` and the `dev` group only.
- `.github/workflows/ci.yml` has the jobs `preflight`, `cross-platform`, `tag-release` and
  `publish-requirements-site`.

## Decisions this specification carries (from `02-answers.md`)

- okfreq draws at generation time. The host does not draw from the source, and okfreq has
  no drawing engine of its own. This replaces studio-share-Q14 and settles studio-share-Q31.
- It reuses Studio's engine (`test/site/requirementsViewer/useCaseDiagram.ts` in Studio,
  read-only reference): Mermaid, theme `base`, in a headless Chromium driven by Playwright.
  One browser per run, started only when a diagram exists:
  `mermaid.initialize({startOnLoad:false, securityLevel:"strict", theme:"base",
  themeVariables})`, then `await document.fonts.ready`, then one `mermaid.render(id, text)`
  per diagram.
- mermaid-svg-Q1 (A): the browser comes from an optional extra, `okf-schema[diagrams]`
  (Python `playwright`, then `playwright install chromium`). Without it, the diagram keeps
  its Mermaid source and okfreq prints a warning that says what to install. The CI job that
  publishes okf-schema's own report fails instead. (Why a browser: Mermaid lays out by
  measuring text in a browser; no Python port exists, Node without a browser cannot measure
  text, mermaid-cli launches Chromium itself, and an online service would send the
  requirements outside.)
- mermaid-svg-Q2 (A): Mermaid 12, Studio's major version, pinned and shipped in the package:
  no network, the same drawing everywhere.
- mermaid-svg-Q3 (A): sentinel colours. Each colour role gets a unique sentinel in
  `themeVariables`; every role is set, so Mermaid derives none. In the style block and in
  attributes, each sentinel is replaced exactly by a `var(--okfreq-…)` with its neutral
  default. CSS rules on Mermaid's classes come on top. A test fails on any literal colour
  left in a drawing. (`var()` in `themeVariables` breaks Mermaid's colour maths, so the
  mapping is done on the drawn SVG.)
- mermaid-svg-Q4 (A): the same diagram gives the same SVG on two machines. Internal ids come
  from the requirement ID; a test compares with an example checked into the repository.
- mermaid-svg-Q5 (A): running batch batch-02; 0.20.0 waits for this CR, last of the three.
- mermaid-svg-Q6 (A): a diagram Mermaid refuses stops generation, as in Studio:
  `Cannot draw the use case diagram of <id> (<file>): <mermaid message>`.
- mermaid-svg-Q7 (A): byte-identical SVG on Linux (CI and publishing). On Windows and macOS
  the test checks the structure only: kinds, ids, no literal colour. Studio's font and look
  stay; no font is shipped.
- mermaid-svg-Q8 (A): dedicated variable names, each falling back to an existing
  `--okfreq-*` name and then its neutral default, for example
  `var(--okfreq-diagram-fill, var(--okfreq-bg, #ffffff))`.
- mermaid-svg-Q9 (A): on the site, without a browser at generation, keep today's behaviour:
  the reader's browser draws with `mermaid.min.js` beside the site.
- mermaid-svg-Q10 (A): a new `okfreq generate-report` option `--require-diagrams` turns the
  warning into an error, documented in `okfreq-cli.md`. The publishing job uses it.
- mermaid-svg-Q11 (A): add a use case diagram to `StRS-OKFSCHEMA-OKFREQ-001`. GitHub Pages
  and Read the Docs both draw it as SVG, so `.readthedocs.yaml` installs the extra and
  Chromium.
- mermaid-svg-Q12 (A): the single page gets a "Use case diagrams" section after the table of
  every active requirement, one figure per use case headed by its ID and title.
- mermaid-svg-Q13 (A): the text alternative is the diagram's own `accTitle`/`accDescr` when
  the source has one; otherwise `Use case diagram of <ID>: <title>`.
- mermaid-svg-Q14 (the user chose "always", not the recommended "Read the Docs only"): the
  docs build always passes `--require-diagrams`, on Read the Docs and in a local `just docs`
  alike. A contributor who builds the docs needs the `diagrams` extra and Chromium.
- mermaid-svg-Q15 (A): if the branch's first Read the Docs build shows that Read the Docs
  cannot run Chromium at all, this CR still ships. GitHub Pages shows the SVG, a follow-up CR
  is filed for the SVG on Read the Docs, and 0.20.0 does not wait for it. In that case only
  the Read the Docs build stops passing `--require-diagrams` (otherwise it fails); `just docs`
  keeps it. Correction recorded in `02-answers.md`: the docs report view is built from
  `--html-chunks`, which never writes `mermaid.min.js`, so there is no reader-side drawing of
  today to keep there.
- mermaid-svg-Q16 (the user chose B over the recommended A): in the Q15 case, this CR makes
  the Read the Docs report view draw in the reader's browser: the docs extension copies
  `mermaid.min.js` and loads it on the report pages, so a reader sees a drawing, not the
  Mermaid source, even without Chromium at build time. The follow-up CR still owns the SVG on
  Read the Docs.
- Fixtures: Studio's 104 use case diagrams (74 `sequenceDiagram`, 21 `stateDiagram-v2`,
  9 `flowchart LR`) are in `references/studio-use-case-diagrams.md` (one `## <StRS id>` per
  diagram), and the largest of each kind in `references/studio-mermaid-samples.md`.
- From the intent: all three kinds are drawn with the syntax Studio uses:
  `participant … as …`, `actor`, `alt`/`else`/`opt`, `Note over`, `state "…" as …`,
  `[*]`, `direction LR`, `State: description` lines, labelled and dotted links, and the
  `[(` and `{{` shapes. None uses subgraph, classDef, style, click or init. Each drawing has
  a role and a text alternative. The Mermaid source stays in the manifest. The single page,
  the site, the chunks and okf-schema's own published report show the drawings.

## What changes

### Drawing (new module `src/okf_schema/okfreq/html_diagrams.py`)

- It draws every active use case diagram of the model in one Chromium, started only when at
  least one diagram exists. It uses Python Playwright's sync API on a blank page and loads
  the packaged `html_assets/mermaid.min.js` with `add_script_tag(content=…)`: no network, no
  file URL. Then the `initialize` / `fonts.ready` / `render` steps above, with
  `securityLevel:"strict"` and Studio's other settings as they are.
- The `render` id is `ucd-<requirement ID>`. Mermaid prefixes its internal ids (markers,
  gradients, clip paths) with it, so two drawings on one page never clash. A drawing holds no
  id or value that comes from the time, a counter or chance.
- `themeVariables`: `background` transparent; `fontFamily` Studio's
  `system-ui,-apple-system,"Segoe UI",Roboto,sans-serif`; every colour role of Mermaid
  12.4.1's base theme that the three kinds read gets its own sentinel, a fixed hex value used
  for nothing else (primary, secondary and tertiary colours, borders and text, line, note,
  actor, signal, label box, loop, activation, sequence number, edge label background,
  cluster, title, node border, main background, state, transition, composite, alt
  background, special state, inner end, error). The coder lists the roles from the shipped
  `mermaid.min.js`; the literal-colour test proves none was missed.
- After `render`, each sentinel in the SVG's `<style>` and in every `style`, `fill`,
  `stroke`, `color`, `stop-color` and `flood-color` attribute (`#rrggbb`, `#rgb` and
  `rgb(…)` spellings, any case) is replaced exactly by its variable. The variables (Q8),
  with today's neutral values; each final default is the value that
  `okfreq-neutral-default-theme-and-a-guide` gives the fallback name in `viewer.css`:

  | Variable | Falls back to | Neutral default | Roles it covers (Studio's cream value) |
  |---|---|---|---|
  | `--okfreq-diagram-fill` | `--okfreq-bg` | `#ffffff` | primary colour, node and actor fills (`#fbf8f1`) |
  | `--okfreq-diagram-text` | `--okfreq-ink` | `#2b2a27` | every text colour (`#2b2a27`) |
  | `--okfreq-diagram-border` | `--okfreq-line` | `#d9d9d9` | borders (`#d6cdbd`) |
  | `--okfreq-diagram-line` | `--okfreq-soft` | `#595959` | links, arrows, signals, markers (`#5e5850`) |
  | `--okfreq-diagram-alt` | `--okfreq-quote-bg` | `#f5f5f5` | secondary colour, alt and loop boxes, edge labels (`#efe9dd`) |
  | `--okfreq-diagram-note` | `--okfreq-paper` | `#fafafa` | tertiary colour, notes, composite states (`#f5f1e8`) |

  Example: `fill="var(--okfreq-diagram-fill, var(--okfreq-bg, #ffffff))"`. A role Mermaid
  needs and this table does not cover (for example the error colour) goes to the closest
  row; the coder adds a variable only if a role cannot share one, and the guide lists it.
- Accessibility (Q13): the root `<svg>` always gets `role="img"`. When the source has
  `accTitle`/`accDescr`, Mermaid's own `<title>`, `<desc>`, `aria-labelledby` and
  `aria-describedby` are kept and no `aria-label` is added. Otherwise the root gets
  `aria-label="Use case diagram of <ID>: <title>"`. Mermaid's `aria-roledescription` stays.
- Refusal (Q6): generation raises
  `RequirementError("Cannot draw the use case diagram of <id> (<file>): <mermaid message>")`,
  `<file>` relative to the bundle. Reports are built in memory before anything is written
  (`build_html_reports`), so nothing is written.
- No browser (Q1): when `playwright` cannot be imported, or Chromium does not start, okfreq
  draws nothing, prints one warning per run to standard error and succeeds:
  `okfreq: the use case diagrams are left as Mermaid source: install okf-schema[diagrams] and run "playwright install chromium" to draw them.`
  With `--require-diagrams` (Q10) the same condition stops the run with exit code 1 and
  `okfreq: --require-diagrams: <the same text>`, and nothing is written. A bundle without a
  diagram starts no browser and prints nothing, with or without the option.
- Hostile text stays text: a label holding `<b>`, `<script>` or `&` reaches the SVG escaped
  by Mermaid's strict mode; no `<script>` element comes from a diagram.

### Command (`okfreq generate-report`)

- New flag `--require-diagrams` (Q10), accepted with every HTML output (`--html-site`,
  `--html-chunks`, `--html-single`), meaningless and accepted without effect for the
  Markdown report. Its help text: "Fail instead of warning when the use case diagrams cannot
  be drawn (okf-schema[diagrams] and Chromium missing)."

### Pages, bodies and the single page

- Site (`html_pages.use_case_page`, `document`): when drawn, the figure is
  `<figure class="ucd">` plus the SVG; the page has no `mermaid.min.js` script and no
  `MERMAID_LOADER`, and `html_report._site_from_model` does not write `mermaid.min.js`.
  When not drawn (Q9), the site is exactly today's: `<pre class="mermaid">`, `ucd-fail`,
  `mermaid.min.js` beside the site and `MERMAID_LOADER`. `MERMAID_THEME` and
  `MERMAID_LOADER` therefore stay, for this case only; `MERMAID_THEME`'s colours stay equal
  to the neutral defaults of the table.
- Chunks (`body`, `_chunks_from_model`): the body holds the same `<figure class="ucd">` with
  the SVG. Not drawn: today's `<pre class="mermaid">` and `ucd-fail`. `mermaid.min.js` is
  still never written.
- Manifest (`html_manifest`): `pages[].diagram` keeps the Mermaid source; format 1 and
  `format_version` unchanged; no field removed.
- Single page (`html_single.render_single`, Q12): after the table under
  `<h2>Every active requirement</h2>` (line 301) and its retired-count line, a section
  `<h2>Use case diagrams</h2>` holds one `<figure class="ucd">` per active use case with a
  diagram, in the table's order, each preceded by a heading with its ID and title (for
  example `<h3><span class="id">StRS-…</span> Title</h3>`, in the page's existing heading
  style). The section is absent when no diagram exists. The page stays self-contained (no
  script, nothing loaded); its inline CSS holds the diagram rules of the stylesheet. Not
  drawn: each figure shows the source as preformatted text.
- Stylesheet (`html_assets/viewer.css` and the single page's CSS): the rules on Mermaid's
  classes that Q3 calls for, in the existing low-specificity form
  `:where(.okfreq-report .ucd svg …):not(x-o …)`, so a host rule naming a class still wins
  (SwRS-OKFSCHEMA-OKFREQ-019). Keep `.ucd svg{max-width:100%;height:auto}` and the rule for
  `.mermaid:not([data-processed])`.
- The cream test
  (`test_no_cream_value_is_left_in_the_stylesheet_the_frame_the_diagram_theme_or_the_single_page`,
  `tests/test_okfreq_html_report.py`, line 1935) also checks the drawing's defaults.

### Packaging, development setup, CI and Read the Docs

- `pyproject.toml`: `[project.optional-dependencies] diagrams = ["playwright>=<the version
  uv.lock resolves>"]`. Base dependencies unchanged. `uv.lock` refreshed.
- `justfile` `dev`: also install the extra and Chromium (`uv sync --all-groups
  --all-extras`, then `uv run -- playwright install chromium`), as Studio's `just dev` does,
  without admin rights on Windows. A test that needs Chromium and cannot launch it fails
  with a message naming `just dev`.
- `.github/workflows/ci.yml`:
  - `preflight` (ubuntu-latest, 3.12 and 3.13): `uv sync --all-groups --all-extras`, then
    `uv run --no-sync -- playwright install --with-deps chromium`, before `just preflight`.
    The byte comparison runs here (Q7).
  - `cross-platform` (macos-latest, windows-latest): the same sync, then
    `playwright install chromium` (no `--with-deps`). Structure checks only (Q7).
  - `publish-requirements-site`: the same sync and install as `preflight`; its
    `okfreq generate-report` command gets `--require-diagrams` (Q10).
  - These runners have no Chromium cache (each job downloads about 150 MB, several tens of
    seconds), `--with-deps` needs `apt` with sudo (GitHub's Ubuntu runners have it), and
    their fonts are not the developer's. Only the first CI run proves the download time,
    the Linux dependency install and the byte comparison.
- `.readthedocs.yaml` (Q11): install the `diagrams` extra with the `dev` group, add
  Chromium's system libraries through `build.apt_packages` (Read the Docs gives no sudo),
  and run `playwright install chromium` in a build job before Sphinx (for example
  `post_install`).
- Sphinx extension (`docs/source/_ext/okfreq_report.py`, `run_okfreq`, line 36), Q14: the
  command it runs always gets `--require-diagrams`, so a docs build without Chromium fails
  with okfreq's error inside the existing
  `okfreq report: okfreq generate-report failed: …` message instead of showing the source.
  This holds for Read the Docs and for `just docs`, which `just preflight` runs (line 36 of
  the `justfile`), so every CI job that runs `just preflight` needs Chromium, as above.
- Read the Docs without Chromium (Q15, Q16): only if the branch's first Read the Docs build
  proves that Chromium cannot run there, the extension (`docs/source/_ext/okfreq_report.py`
  and `docs/source/_templates/okfreq-report.html`) gets both of these changes, and only then:
  - `run_okfreq` leaves `--require-diagrams` out when Read the Docs builds (its `READTHEDOCS`
    environment variable is set) and keeps it everywhere else.
  - Reader-side drawing (Q16): when at least one body of the manifest holds a
    `<pre class="mermaid">` (an undrawn diagram), `copy_assets` also copies `mermaid.min.js`
    into `requirements-report/`, and the template loads it on the report pages, followed by a
    small loader equivalent to okfreq's site loader (`MERMAID_LOADER` in `html_pages.py`):
    `mermaid.initialize({startOnLoad:false, securityLevel:"strict", theme:"base",
    suppressErrorRendering:true, themeVariables})` with the neutral values of
    `MERMAID_THEME`, then `mermaid.run({querySelector:".ucd .mermaid"})`, showing the body's
    `.ucd-fail` note when drawing fails. The extension still imports no okfreq code: it takes
    the packaged file `okf_schema/okfreq/html_assets/mermaid.min.js` of the installed
    `okf-schema` as a file (for example `importlib.resources.files("okf_schema")`), as the
    report formats reference tells a host to bring its own Mermaid script. With every body
    drawn as SVG, nothing is copied and no Mermaid script is added. A report page loads
    Mermaid once: if `sphinxcontrib.mermaid` (in `docs/source/conf.py`) also injects its own
    script on these collected pages (they have no doctree), the coder prevents the double
    load and says how in the PR.
  The PR description says this case happened, with the link to the failing build, and a
  follow-up CR is filed for the SVG on Read the Docs. If Read the Docs runs Chromium, the
  extension has neither change.
- `mermaid.NOTICE`: its last line says how Mermaid is used now: drawn at generation, and
  written beside a site when it could not be drawn.

### okf-schema's own requirements (`requirements/`)

- Q11: add a `### Use case diagram` section with one ```` ```mermaid ```` fence to
  `requirements/tiers/strs/okfreq/StRS-OKFSCHEMA-OKFREQ-001.md`, drawing its three paths
  (S1 set up and author, S2 trace markers and refresh coverage, S3 audit with validate and a
  report), in one of the three kinds. It is authored stakeholder content: the coder drafts
  it from the existing "Main paths" text and adds nothing the text does not say.
- New SwRS (next free number in `requirements/tiers/swrs/okfreq/`, `SwRS-OKFSCHEMA-OKFREQ-020`
  on main today), "Draw use case diagrams at generation", deriving from
  `StRS-OKFSCHEMA-OKFREQ-001`, with scenarios: S1 draw the three kinds; S2 colours as
  variables, no literal colour; S3 same SVG from the same source on Linux, ids from the
  requirement ID; S4 role and text alternative (`accTitle`/`accDescr` or the default
  text); S5 no browser gives the source and one warning, and the site keeps drawing in the
  reader's browser; S6 `--require-diagrams` turns that into an error; S7 a diagram Mermaid
  refuses stops generation with the message; S8 hostile text stays text; S9 the single page
  shows the "Use case diagrams" section. It lists `documentation_files`,
  `agent_skill_files` and `example_files` with the files below.
- Amend SwRS-OKFSCHEMA-OKFREQ-016: the site scenario that writes `mermaid.min.js` "only
  because a diagram exists" (about line 100) now does so only when the diagram is not drawn;
  the palette scenario (about line 188) that names "the diagram theme". Amend
  SwRS-OKFSCHEMA-OKFREQ-018 S1 (bodies hold the SVG; `mermaid.min.js` still not written) and
  its manifest scenario (`diagram` is still the source). Add the diagram variables and
  classes to SwRS-OKFSCHEMA-OKFREQ-019 S1 and S5.
- Markers `@implements_req` and `@tests_req …#S<n>`; run `okfreq update-coverage
  requirements`, `okfreq lint requirements --prose --check-links --project-root .` and the
  other checks of `requirements/guidelines/project.guidelines.md`; append an entry to
  `requirements/tiers/log.md`.

### Human documentation (`docs/source/`)

- `reference/okfreq-report-formats.md`: rewrite the "Diagrams" section
  (`(okfreq-formats-diagrams)=`), the body rule (about line 88) and the `mermaid.min.js`
  note (about line 63): a drawn diagram is an inline `<svg role="img">` in `figure.ucd`; an
  undrawn one keeps `<pre class="mermaid">` (and, on the site, the browser draws it). Add the
  manifest `diagram` field, the variables table above with defaults and fallbacks, the
  Mermaid classes a host may style, and the single page's "Use case diagrams" section.
- `reference/okfreq-cli.md`: `--require-diagrams`, the warning and the error messages, and
  the extra. `reference/requirements-report.md`: when diagrams are drawn and what the
  published report needs.
- `CONTRIBUTING.md` (repository root): `just docs` and `just preflight` need the `diagrams`
  extra and Chromium, which `just dev` installs (Q14).
- `installation.md`: the `diagrams` extra, `playwright install chromium` (`--with-deps` on
  Linux CI) and what happens without it.
- The how-to guide added by `okfreq-neutral-default-theme-and-a-guide` gets a "Diagrams"
  section: what arrives drawn, the six variables, a worked example with Studio's cream
  values (the table's last column), a dark example, and what to check (no literal colour,
  the figure follows the variables).
- `explanation/project-feature-coverage.md`: a row for diagram drawing and its evidence.

### Standalone agent skill (`skills/okfreq/`)

- `references/embedding.md`: rewrite "Diagrams" (about line 381), the class rows `ucd`,
  `mermaid` and `ucd-fail` (about lines 158-160), the variables table, and the checklist
  line "Diagrams: the source reads as text, or the drawing shows" (about line 516).
- `references/operations.md` and `SKILL.md`: how to install the extra, what the warning
  means, when to pass `--require-diagrams`; route to `references/embedding.md` for the
  variables. Every file is shipped in the wheel (`okf_schema/skills`).

### Examples (`examples/`)

- `justfile` `refresh-okfreq-examples` also writes the drawn SVG of `StRS-CORE-001`'s
  flowchart to `examples/okfreq-examples/dist/requirements-use-case-diagram.svg`, the
  checked-in example of Q4/Q7, and regenerates `requirements-manifest.json`. The recipe
  runs on Linux for a byte-exact file; on another system it states that the file is
  compared on Linux only.
- `examples/okfreq-examples/showcase.py` (about line 361): keep the assertion that the
  chunks have no `mermaid.min.js`; add one that the use case body holds an `<svg role="img">`
  whose colours are all `var(--okfreq-…)`.

### Test fixtures (`tests/`)

- Copy `references/studio-use-case-diagrams.md` and `references/studio-mermaid-samples.md`
  of the CR folder into the test fixtures (for example
  `tests/fixtures/okfreq/studio_use_case_diagrams.md`), with a line saying they are the use
  case diagrams of Markdown OKF Studio, kept as real-world samples.

## Out of scope

- An in-house drawing engine for Mermaid, a Python port, a Node-only renderer and an online
  service.
- Changing Studio's code; Studio's own trial is how it accepts this CR.
- Diagram kinds other than the three, and subgraph, classDef, style, click and init: drawn
  if Mermaid draws them, not tested.
- A dark theme shipped by okfreq; a dark host sets the variables.
- Shipping a font or making the font a variable: the measured font is part of the layout
  (Q7 keeps Studio's font).
- The contract changes of `okfreq-close-the-gaps-studio-found-in-it` and the neutral
  defaults of `okfreq-neutral-default-theme-and-a-guide`, which those CRs deliver.

## Evidence

Run each check at the head under test against the shipped files (`html_assets/…`,
`examples/okfreq-examples/dist/…`, `skills/…`, `.readthedocs.yaml`, `ci.yml`), never copies.

1. Three kinds: a test bundle has one use case per kind, built from the three samples of
   `studio-mermaid-samples.md` plus a flowchart with a `[(db)]` node, a `{{decision}}` node,
   a labelled link and a dotted link. `--html-site`, `--html-chunks` and `--html-single` each
   give one `<svg role="img">` per use case and no `<pre class="mermaid">`.
2. Studio's 104: a test draws every diagram of the fixture copy of
   `studio-use-case-diagrams.md` in one run; all 104 give an SVG with no literal colour.
   This is the "Studio draws none itself" half of the acceptance.
3. No literal colour: in every drawing of checks 1 and 2, outside the fallback of a `var()`,
   no `#hex`, no `rgb(`/`rgba(`/`hsl(`, and no named colour other than `none`,
   `transparent` and `currentColor`. Every colour is one of the table's variables, and each
   final default equals that fallback name's value in the shipped `viewer.css`.
4. Same SVG (Q7): two runs on one machine give identical bytes. On Linux, the drawing of
   `StRS-CORE-001` equals `examples/okfreq-examples/dist/requirements-use-case-diagram.svg`
   byte for byte; on Windows and macOS the test is skipped with that reason and a structure
   test runs instead (kind, ids, no literal colour). Green in `preflight` and
   `cross-platform`.
5. Ids: every `id` in a drawing starts with `ucd-<ID>`; two use cases on the single page
   share no id.
6. Text alternative (Q13): a source with `accTitle: …` and `accDescr: …` keeps Mermaid's
   `<title>`/`<desc>` and has no `aria-label`; one without has
   `aria-label="Use case diagram of <ID>: <title>"`; both have `role="img"`.
7. No browser: with `playwright` made unimportable (monkeypatched), and separately with
   Chromium failing at launch, the run succeeds; the warning appears exactly once on
   standard error; bodies and the single page keep the source; the site has
   `<pre class="mermaid">`, `mermaid.min.js` beside it and `MERMAID_LOADER`, as on main.
   A bundle without a diagram prints no warning and starts no browser.
8. `--require-diagrams`: same conditions, exit code 1, the error on standard error, no file
   written. With the browser present, the option changes nothing.
9. Refusal: a fence `flowchart LR\n  a -->` stops the run with exit code 1 and
   `Cannot draw the use case diagram of <ID> (<file>): ` followed by Mermaid's message;
   nothing written.
10. Hostile text: a label with `<script>alert(1)</script>` and `<b>` gives no `<script`
    inside the figure, and the text reads as written.
11. Manifest: `pages[].diagram` is the exact source, `format_version` is still 1, and
    `examples/okfreq-examples/dist/requirements-manifest.json` matches what the command
    writes.
12. Studio's cream by variables only: a Playwright test draws each of the three samples
    twice: once with Studio's cream `themeVariables` from `02-answers.md` directly (Studio's
    way today), once as okfreq's drawing in a page that sets only the six
    `--okfreq-diagram-*` variables to the cream column of the table. Screenshots of each
    figure differ by at most 1% of pixels (Studio's trial over 734 pages: 0 to 0.68%).
13. Dark: the same page with dark values set shows no neutral default among the figure's
    computed fills and strokes.
14. Single page: a "Use case diagrams" section follows the table of every active
    requirement, one figure per use case with its ID and title, in the table's order; no
    section without diagrams; still no `<script>` and no external resource.
15. Own report: `StRS-OKFSCHEMA-OKFREQ-001` has a use case diagram;
    `okfreq generate-report requirements --html-site <dir> --require-diagrams` passes and
    its page holds an `<svg role="img">`; the merge into main publishes it on GitHub Pages
    (the job log shows the option); a Read the Docs build of the branch shows the SVG in
    the report view (link to the build in the PR). Q15 case only: the PR links the first
    Read the Docs build that failed for lack of Chromium; in the later green build, the
    report page of `StRS-OKFSCHEMA-OKFREQ-001` opened in a browser shows the diagram drawn
    by the reader's browser (an `<svg>` inside `figure.ucd`, no Mermaid source shown as
    text, `.ucd-fail` hidden), with a screenshot in the PR; the follow-up CR is named in the
    PR.
16. Docs build strictness (Q14): a test of `docs/source/_ext/okfreq_report.py` (with
    `subprocess.run` replaced) shows that `run_okfreq` passes `--require-diagrams`, and that
    a failure of the command with okfreq's `--require-diagrams` error stops the build with
    an `ExtensionError` holding that text. Locally, `just docs` with Chromium removed from
    reach fails with that error. In the Q15 case, the same test shows that the option is
    left out when `READTHEDOCS` is set and kept when it is not.
17. Reader-side drawing on Read the Docs (Q16), Q15 case only: a test of the extension with
    a chunks folder whose use case body holds `<pre class="mermaid">` shows that
    `copy_assets` writes `requirements-report/mermaid.min.js`, byte-identical to the shipped
    `src/okf_schema/okfreq/html_assets/mermaid.min.js`, and that the rendered report page
    loads it once, followed by the loader; with a body holding the SVG, no `mermaid.min.js`
    is written and the page loads no Mermaid script. The page loads no Mermaid script from
    the network.
18. CI: `preflight`, `cross-platform` and `publish-requirements-site` are green with
    Chromium installed (their `just preflight` runs `just docs` with `--require-diagrams`).
    Locally, the publishing job's command with the browser absent fails as check 8 says.
19. Docs and skill: `just docs` builds; `tests/test_docs_okfreq_report.py` passes, with
    `test_the_diagram_page_has_its_script_and_blocks` (line 121) updated for a drawn page
    (an SVG, no Mermaid script); `skills/okfreq/references/embedding.md` is in the built
    wheel.
20. `just preflight` passes (style, lint, requirements lint, release notes check, typecheck
    with `ty` and `mypy` and `playwright` installed, tests, coverage at least 95%), and its
    generated diffs are reviewed.

Host and default matrix:

- extra and Chromium present, any system: SVG in site, chunks and single page.
- extra absent: source kept, one warning, exit 0; the site draws in the reader's browser.
- extra present, Chromium missing or not starting: same as extra absent.
- either of the two above with `--require-diagrams`: exit 1, nothing written.
- a diagram Mermaid refuses, browser present: exit 1 with the message, nothing written.
- no diagram in the bundle: no browser, no warning, even without the extra.
- docs build (`just docs`, Read the Docs) without Chromium: fails with okfreq's error (Q14);
  Read the Docs alone is exempt, only in the Q15 case, and its report view then draws in the
  reader's browser with the copied `mermaid.min.js` (Q16).

## Questions for the Chief of Staff

None. The previous version's only question (what the Read the Docs view shows in the Q15
case) is settled by mermaid-svg-Q16 B.
