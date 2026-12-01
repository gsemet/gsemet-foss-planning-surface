# One model for Mermaid, PlantUML and Vega: file directive, image link, shared options

Short name: `diagram-align`. Issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557
(shared with the sister CRs; this PR says "Part of #557"). Facts read at `origin/main` `860e9424`.
Decisions: the owner's answers diagrams-native-Q6, Q9 A and Q10 A
(`../excalidraw-drawio-rendering/02-answers.md`, series 2) and diagram-align-Q1 A and Q2 A
(`02-answers.md`, series 1). Revised after spec critic round 1 (`work/critic-1.md`, 8 findings, all
applied). Destination: batch-11.

## Goal

A writer can show a Mermaid diagram, a PlantUML diagram or a Vega / Vega-Lite chart in the same
three ways as an Excalidraw drawing after the sister CR: a fence in the page (exists), a directive
that names a file or holds the source, and an image link to the file. Every directive form honours
the shared options (`:alt:`, `:width:`, `:align:`, `:caption:`, `:label:` with its alias `:name:`)
and every kind behaves the same way on an error (layout), a theme change, a changed file, a refused
path, a click, the HTML export and the size limits. The fences and the `{uml}` / `{plantuml}`
directives behave as before, apart from the changes listed.

The `!include` bug of a diagram read from a file is not in this CR: it is
`1-inbox/plantuml-include-from-file` (short name `include-fix`), based on `origin/main` (owner,
diagram-align-Q1 A). See "Relation to include-fix".

## Dependency on the sister CR

This CR depends on `1-inbox/excalidraw-drawio-rendering` (short name `diagrams-native`), whose spec
(`../excalidraw-drawio-rendering/03-change-spec.md`, revised 2026-12-01) builds the common diagram
renderer. Its section "The interface the sister CRs plug into" is this CR's contract. Stack mode:
the sister's branch is the base of this CR's branch; this CR starts coding once the sister has
committed the common renderer (its first commit, with the fake-kind tests of its AC14), and rebases
whenever the sister's branch moves.

### The contract (from the sister's spec)

The sister's spec says A1 to A10 hold as written below. The coder writes in the round report, for
each one: holds against the sister's committed code, or differs and what was done.

- **A1. Kind registry.** This CR adds four descriptors to the registry (for example
  `src/core/render/diagramKinds.ts`), each with `ownPageModule: true`, so the page runtime leaves
  them alone and their page modules keep drawing them (Mermaid's lazy chunks, DIAG-129 S3; PlantUML's
  built-in engine or JAR, DIAG-024, with its host include requests; Vega's live view with tooltips,
  DIAG-123). The page engines are not rewritten.

  | id | label | fences | directives | extensions | sourceLanguage | options | script |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | `mermaid` | `Mermaid` | `mermaid` | `mermaid` | `.mmd` | `mermaid` (as today) | none | today's bundle and attribute, `type: "module"` |
  | `plantuml` | `PlantUML` | `plantuml` | `uml`, `plantuml` | `.puml` | as today | none | today's bundle and attribute, `type: "classic"`, `loadWhen: (s) => s.plantUmlRenderer === "builtin"` |
  | `vega-lite` | `Chart` | `vega-lite` | `vega-lite` | `.vl.json` | as today | none | today's Vega bundle and attribute, `type: "classic"` |
  | `vega` | `Chart` | `vega` | `vega` | `.vg.json` | as today | none | the same Vega bundle (injected once) |

  `plainImageSuffixes` is empty for all four. The fence languages and the bundle names are the ones
  `src/core/render/mystNormalize.ts` and `src/session/webview.ts` use today; the coder copies them,
  case rules included. The `label` is the word today's messages use (`mystNormalize.ts:59`:
  "Mermaid", "PlantUML", "Chart").

  **Script marker.** The sister's table gives Mermaid the marker `class="myst-mermaid-figure"`. Once
  the figure carries the step-4 markup, its class list is `myst-diagram-figure myst-mermaid-figure …`,
  so that exact string no longer matches. The four kinds take the default marker
  `data-diagram-kind="<id>"`, which the step-4 markup writes on every form (decision 6). The two Vega
  kinds share one script: the injection adds it once when either marker is present. The three
  hand-written checks of `webview.ts` (`injectMermaidRenderer` and the PlantUML and Vega checks) are
  removed; the registry loop replaces them.
- **A2. Shared file read.** The sister's `resolveDiagramFiles` reads the file of a directive with a
  path or of an image link, records the dependency (and the missing candidate), and stores
  `data.diagramFile` and `data.diagramFilePath` on the node, before every per-kind step. This CR moves
  `{uml}` / `{plantuml}` from `resolvePlantUmlFile` (`src/core/render/mystRenderer.ts`) onto it and
  deletes `resolvePlantUmlFile`; DIAG-068 S1 to S8 behave the same. The per-kind steps of this CR
  read `data.diagramFilePath`:
  - PlantUML: the include base of a diagram read from a file (today `plantUmlBase: read.path`) comes
    from `data.diagramFilePath`, for the directive and for the image link; a fence in a document
    pulled in by `{include}` keeps `plantUmlBase: sourcePath`. `data-plantuml-file` and
    `data-plantuml-base` are written as today.
  - Charts: the relative data URLs of a chart read from a file resolve next to
    `data.diagramFilePath` (decision 3); a fence or a directive body resolves next to the document, as
    today (DIAG-122).
- **A3. Refusal texts.** `describeDiagramFileRefusal(label, …)` and the eight texts of the sister's
  step-3 table, form `<Label> file X …` (its D6). PlantUML already uses it (its texts do not change);
  this CR gives it the labels `Mermaid` and `Chart`. The empty-directive text names the directive as
  written (`The {mermaid} directive needs …`, `{vega-lite}`, `{vega}`). DIAG-068 S4 and S5 and their
  tests do not change.
- **A4. Markup.** The sister's step-4 markup for every form of the four kinds: generic classes
  `myst-diagram-figure`, `myst-diagram`, `myst-diagram-source`, `data-diagram-kind`,
  `data-diagram-alt`, `data-okf-width`, `data-diagram-file`, the `align-*` class, the MyST figure
  container for `:caption:` and `:label:`. The kind classes and attributes of today stay next to the
  generic ones (`myst-mermaid-figure`, `myst-mermaid-diagram`, `myst-mermaid-source`,
  `myst-plantuml-*`, `data-plantuml-file`, `data-plantuml-base`, `myst-vega-*`,
  `data-myst-chart-kind`), because the page modules, styles and tests select them (decision 5). No
  `data-render-state` from the host.
- **A5. Image link and `{figure}` / `{image}`** (the sister's step 1 and D3), for each of `.mmd`,
  `.puml`, `.vl.json`, `.vg.json` (case-insensitive, relative, no query or fragment):
  - alone in its paragraph: drawn, the link text as `:alt:`;
  - the picture of a `{figure}` or `{image}` directive: drawn, with the directive's caption and label;
  - inside a sentence: stays a link to the file, with the warning diagnostic "A Mermaid image link is
    drawn only when it is alone in its paragraph." (the kind's label: `PlantUML`, `Chart`).

  `![x](data.json)` and the other extensions of "Out of scope" stay plain images, as on the base.
- **A6. Click** (the sister's D4): a diagram read from a file sits in `a.myst-diagram-file`; reading
  mode, a click opens the file; edit mode, Ctrl/Cmd+click opens it and a plain click opens the block's
  source editor (DIAG-127). A fence or a directive body has no link and keeps today's click (DIAG-127;
  the Mermaid source editor).
- **A7. Error display.** The runtime's display is for `ownPageModule: false` kinds only; the four
  kinds keep their texts (Mermaid DIAG-015, PlantUML DIAG-023, DIAG-032, DIAG-089, charts DIAG-123).
  The layout is shared (owner, diagram-align-Q2 A); see "Error display".
- **A8. Shared requirements.** The sister creates StRS DIAG-017 and the table SwRS DIAG-134 to
  DIAG-137; this CR adds its kinds as rows (see "Requirements").
- **A9. Size limits.** A diagram file: at most 5 MiB (`MAX_INCLUDED_FILE_BYTES`), under the render's
  include budget (2000 expansions, 10 MiB). The kind limits stay: PlantUML 1 MiB with its includes,
  8 levels, 64 files (DIAG-061); at most `MAX_CHART_FILES` (16) data files per chart (DIAG-122);
  Mermaid's own `maxTextSize` of 50,000 characters (`node_modules/mermaid/dist/chunks/mermaid.core/chunk-DSNLSHJZ.mjs:4676`,
  not overridden by `src/page/modules/mermaidPreview.ts:87-94`): over it Mermaid draws a picture that
  says "Maximum text size in diagram exceeded" (`MAX_TEXTLENGTH_EXCEEDED_MSG`, same file, line 1079),
  for a file exactly as for a fence today.
- **A10. Export** by snapshot of the page as shown (`src/page/modules/exportSnapshot.ts`): a diagram
  from a file or a link is exported like a fence (DIAG-128). A Vega chart is exported as its static
  SVG, without tooltips. The kinds of this CR need no change to `DIAGRAM_SELECTOR` (their kind classes
  are already in it; the generic class is the sister's).

**If the sister's committed code differs** from its spec on one of these points: the coder follows
the code when it reaches the same behaviour, and writes the difference in the round report. If the
difference changes what the owner decided (for example, a click on a file diagram does not open the
file, or PlantUML's refusal texts change), the coder stops and reports to the Chief of Staff before
going on.

### `{mermaid}` is the one diagram directive the MyST parser knows

The sister's spec (step 1, D8) relies on a diagram directive being unknown to the parser: it then
comes out as a `mystDirective` node whose `value` keeps its option lines, and
`splitDiagramDirective` reads them. That holds for `{uml}`, `{plantuml}`, `{vega-lite}` and `{vega}`.
It does not hold for `{mermaid}`:

- `mystParse` (myst-parser) always applies mystmd's `defaultDirectives`, which hold `mermaid`
  (`node_modules/myst-directives/dist/mermaid.js`: body required, no argument, options = class,
  label/name, enumeration). A directive passed in the parse options with the same name is warned as
  a duplicate and ignored (the first registration wins, `myst-parser/dist/directives.js`).
- So, at `860e9424`: `{mermaid} a.mmd` with no body becomes a `mystDirectiveError` ("required body
  not provided for directive: mermaid"); with a body, the argument is warned ("unexpected argument")
  and dropped; `:alt:`, `:width:`, `:align:`, `:caption:` are warned ("unexpected option") and
  dropped; `:label:` / `:name:` become the node's `label` / `identifier`.

Required outcome: a `{mermaid}` directive gives exactly what `splitDiagramDirective` gives for the
same lines (path, shared options, body), the same markup as the other kinds, and none of the mystmd
messages above as a diagnostic. The coder chooses the mechanism, with these constraints: every
`mystParse` call site (`mystEngine.ts`, `mystRenderer.ts`, `mystBlockTransforms.ts`,
`mystContextTags.ts`) gets the same result, or the result is read only after parsing from the
directive's source lines (its position) through `splitDiagramDirective`; no fork or patch of
myst-parser or myst-directives. The PR body says which mechanism and why. The `{mermaid}` body form
and its tests (`test/core/mapping/rawCopy.test.ts`, `test/core/preview/contentPatch.test.ts`,
`test/core/render/mystFeatures.test.ts`) do not change, apart from the generic markup of A4.

## Decisions taken without the owner (to list under "Autonomous decisions" in the PR body)

1. **Every kind also takes a body in its directive form** (the sister's D1): `{vega-lite}` and
   `{vega}` with the spec in the body, `{mermaid}` with a body as today. With a path and a body that
   is not only options, the body is drawn; a body made only of option lines takes the file
   (DIAG-068 S2).
2. **A directive picks the kind from its name**, whatever the file is called
   (`{vega-lite} data/c.json` works). An image link picks the kind from the extension only.
3. **Relative paths inside a diagram file resolve next to that file**: the PlantUML `!include`, as
   today (DIAG-068 S8), and, new, the relative data URLs of a chart file:
   `{vega-lite} charts/c.vl.json` whose spec names `data.csv` reads `charts/data.csv`, under the
   rules of DIAG-122.
4. **Fences take no options**, as today and as the sister.
5. **The kind classes stay next to the generic ones** (A4): the page modules, the CSS and the tests
   select them; dropping them is a later clean-up, not this CR.
6. **The script marker is `data-diagram-kind="<id>"`** for the four kinds (A1), because the exact
   class strings of today stop matching once the figure has two classes.
7. **The PR does not close issue #557**: "Part of #557". draw.io closes it.

The label rule (`:label:` with the alias `:name:`, `:label:` wins with a warning) is the sister's
(mystmd's rule), not a decision of this CR.

## What changes

### Directives

- `{mermaid} path.mmd`, with or without a body, with the shared options (see the section above).
  An absolute path is refused (A3).
- `{uml}` / `{plantuml}`: the shared options are shown. Today they are accepted and ignored
  (`plantUmlFileRequest` in `src/core/render/mystNormalize.ts`, the Known issue of DIAG-068). The
  option lines at the top of a body are options, not diagram source. Everything else stays the same:
  the file read (now the shared one), `data-plantuml-file`, `data-plantuml-base`, the include base of
  nested diagrams, the empty-`{uml}` text (now from the shared table, same words), the JAR receiving
  the file text.
- `{vega-lite} [path]` and `{vega} [path]` (new): they draw the chart in the file or in the body.
  `chartKindOf` (`src/core/render/chartData.ts`) learns the directive and link forms through the
  registry. The data files of a chart read from a file resolve next to it (decision 3).

### Image links

A5, for the four extensions. The file is read by the shared read (A2), so a refused or missing file
shows the same text as the directive (A3).

### Error display (owner, diagram-align-Q2 A)

Each kind keeps its page module and its error texts, word for word. The layout is the sister's:

- the error box carries the generic class `myst-diagram-error` next to its kind class
  (`myst-mermaid-error`, `myst-plantuml-error`, `myst-vega-error`);
- it holds the kind's message paragraph; an engine reason, where the kind has one, is in a closed
  `details` under it (Mermaid already; the chart's `details` is open today, `chartError.ts:16`, and
  becomes closed; PlantUML has no separate reason and keeps its one paragraph);
- the source panel is shown, closed, under the box (as CR-521 left it).

A test that asserts the chart's `details` open changes with the reason "diagram-align-Q2 A, shared
layout". No other error assertion changes.

### Sizing

Each of the three page modules calls the sister's `sizeDrawnDiagram(diagram)` after it draws
(Mermaid's `img`, PlantUML's picture, Vega's view), so `:width:` and `:align: left|right` apply as for
an Excalidraw drawing. If `sizeDrawnDiagram` selects only an `img` and Vega's live view is an `svg`
inside a view element (DIAG-123: never an image), the coder extends the selection to that element in
the shared function, with a test, and reports it.

### Shared behaviours

For each kind, in each form (fence, directive with body, directive with file, image link): the error
layout above; the theme (DIAG-005, DIAG-023, DIAG-126); a changed or created file redraws (the
dependency of A2; PlantUML's include watch, DIAG-053); one refusal text per reason (A3); the click
(A6); the export (A10; Vega tooltips in the preview only, DIAG-123); the size limits (A9); the engine
script loads only when the page holds a figure of its kind, from any form (A1, DIAG-129).

### Architecture and size

- New code goes into new modules. `src/core/render/mystNormalize.ts` (609 lines),
  `src/core/render/mystRenderer.ts` (624) and `src/session/webview.ts` (364) shrink or take only the
  calls to the new modules; nothing goes over the 800-line ratchet and the baseline does not grow.
- The layering holds: core does not import the page or the host. No new dependency.

## Relation to include-fix

`1-inbox/plantuml-include-from-file` makes the host accept the include bases a render writes
(`plantUmlBases`, equal to the set of `data-plantuml-base` values of the HTML). This CR's branch does
not need it: no test of this CR runs a top-level `!include` of a diagram file through the host. The
render tests of this CR check only that `data-plantuml-base` is the file's path, for the directive
and for the image link.

Whichever of the two merges second adds one case: a `.puml` image link writes a base that is in
`plantUmlBases` (include-fix's equality test gains that row), and the image link's base is served. If
include-fix is on `origin/main` when this CR's stack rebases, this CR adds it. The writing skill and
`docs/user/plantuml.md` say nothing about `!include` from a `.puml` file; include-fix owns that text.

## Requirements

Rules: `requirements/guidelines/requirements.guidelines.md`, the okfreq baseline it links to, and
`requirements/guidelines/project.guidelines.md` ("During a change"). Run okfreq as
`uv run --no-sync --group requirements okfreq`. Markers at the code point and on each test, at most
3 IDs per block. Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

**No approved requirement changes** (owner, diagram-align-Q2 A). StRS DIAG-001 and DIAG-006 are
`approved` and their `derived_by` is generated: no new SwRS derives from them and their text is not
touched. Every requirement edited below is `proposed`. If the coder finds an approved requirement that
must change, the coder stops and reports it to the Chief of Staff.

Rows in the sister's SwRS (derived from StRS DIAG-017), one row per kind (`mermaid`, `plantuml`,
`vega-lite`, `vega`) in each table:

- **DIAG-134** (directive with a path, image link, image-link rules): the directive names and the
  extension; alone in a paragraph, in `{figure}` / `{image}`, inside a sentence (link and
  diagnostic); `.json` stays a plain image.
- **DIAG-135** (shared options): the four kinds, with a file and with a body.
- **DIAG-136** (file read, refusal, redraw): labels `Mermaid`, `PlantUML`, `Chart`.
- **DIAG-137** (click): the four kinds.
- **StRS DIAG-017**: check only; if its description lists kinds, it gains the four.

Changed:

- **SwRS DIAG-068:** remove the Known issue; S2 changes from "the caption is not shown" to the caption
  shown under the figure (an assertion whose intent changes: the reason is decision diagrams-native-Q6,
  written in the test and the PR body); S4 and S5 do not change (A3); the file read is the shared one
  (Verification notes).
- **SwRS DIAG-121:** remove the Known issue ("a MyST directive for charts does not exist"); add a
  scenario: a `{vega-lite}` / `{vega}` directive with a body draws the chart. S3 (a `json` fence stays
  code) is kept.
- **SwRS DIAG-122:** add a scenario: a chart file's data resolves next to the file.
- **SwRS DIAG-123, DIAG-015, DIAG-023:** the error scenarios name the shared layout (`myst-diagram-error`,
  reason closed); DIAG-123's chart `details` is closed. Texts unchanged.
- **SwRS DIAG-129:** the table's Mermaid, PlantUML and Vega rows come from the registry; the marker is
  `data-diagram-kind`; Vega's script is injected once for either chart kind.
- **Proposed StRS DIAG-009** (PlantUML files): the "PUML files" bullet adds the image link and the
  shown options. **Proposed StRS DIAG-015** (charts): the description adds the `{vega-lite}` /
  `{vega}` directives and the image links. Main paths cite only SwRS that derive from them or that
  they `depends_on`.
- **Check only, change only where this CR changes the behaviour:** SwRS DIAG-001, DIAG-032, DIAG-089,
  DIAG-127, DIAG-128.
- A behaviour no row or scenario above holds gets a new proposed SwRS from the next free number
  (after the sister's and draw.io's), derived from StRS DIAG-017 (or DIAG-009 / DIAG-015 if specific
  to a kind).
- Deprecated, not touched: DIAG-069 to DIAG-074 and the others superseded.
- `test/shared/e2eGroups.ts`: the `diagrams` group scope names the file directives and image links of
  the four kinds.

## Documentation and skill

- `skills/writing-for-markdown-okf-schema-studio/SKILL.md`: the rows "Diagrams" (line 43) and
  "Charts" (line 44), changed in place, after the sister's change to the Diagrams row: `{mermaid}
  file.mmd`, `{uml} file.puml`, `{vega-lite} c.vl.json`, `{vega} c.vg.json`, the image links
  `![alt](file.mmd|.puml|.vl.json|.vg.json)` (alone in a paragraph), the options `:alt: :width:
  :align: :caption: :label:`, and that a plain `.json` link is not drawn. At most 160 lines; extra
  text goes to `references/examples.md`. Every example renders without a diagnostic in
  `test/core/render/writingSkill.test.ts`; an example naming a file needs the test to provide it,
  otherwise only the table names the file forms. Rules: the writing-skill maintenance guideline.
- `docs/user/plantuml.md` (options shown, image link), `docs/user/charts.md` (directives, image links,
  data next to the chart file), the Mermaid section of `docs/user/README.md` (file directive, image
  link, options).
- `CHANGELOG.md` "Unreleased": one `feat` line (file directives and image links for Mermaid, PlantUML
  and Vega, with the shared options).

## Acceptance criteria and how the Verifier proves them

The Verifier works at the pushed head, with commands and their output. The base is the sister CR's
branch head that this CR sits on (a detached worktree for the before state).

| # | Criterion | Proof |
| --- | --- | --- |
| AC1 | `{mermaid} a.mmd`, `{vega-lite} c.vl.json`, `{vega} c.vg.json`, `{uml} a.puml` and `{plantuml} a.puml` draw the file; `{mermaid}`, `{vega-lite}`, `{vega}` with a body draw the body | render tests in `test/core/render/` (generic and kind classes, `data-diagram-kind`, the file text, the dependency, `data.diagramFilePath`); a visual scenario in the `diagrams` group, cream and dark, drawn pictures |
| AC2 | `{mermaid}` with a path, no body, and the shared options gives no mystmd diagnostic (no "required body", "unexpected argument", "unexpected option") and the same result as `splitDiagramDirective`; every `mystParse` call site agrees | render tests on the diagnostics list; a test per call site or one test of the post-parse reading |
| AC3 | Image links, for each of the four extensions: alone in a paragraph, drawn with the link text as alt; in `{figure}` and in `{image}`, drawn with the figure's caption; inside a sentence, a link with the kind's warning diagnostic; `![x](d.json)` renders exactly as on the base | render tests (a table: 4 extensions x 4 cases), the `.json` control compared with the base output; the visual scenario |
| AC4 | The shared options on the four directives, with a file and with a body: alt, width, align, caption numbered, `{ref}` / `{numref}` to `:label:` and to `:name:`, `:label:` wins over `:name:` with a warning; `:align: right` with `:width: 40%` floats each kind's figure at that width after its module draws (`sizeDrawnDiagram`) | render tests per kind and option; the `:caption:` test of `plantUmlFile.test.ts` now expects a caption (reason next to it); page tests per module that the drawn picture gets the width; a screenshot of the visual scenario |
| AC5 | Refusals (absolute, URL, outside the roots, missing, over 5 MiB, include budget, empty directive) give the step-3 texts with labels `Mermaid`, `PlantUML`, `Chart` on each kind and form; a missing file draws once created; Restricted Mode reads only the document's folder | render tests (table test per kind); the DIAG-068 S4/S5 tests pass unchanged |
| AC6 | Size limits: a `.mmd` file over 50,000 characters (under 5 MiB) draws Mermaid's "Maximum text size in diagram exceeded" picture, as a fence of the same text on the base; a chart file with more than 16 data files and a `.puml` file past DIAG-061's limits give today's messages | page test for the `.mmd` (the same result as the fence); render tests for the chart and PlantUML cases |
| AC7 | A changed file redraws, for each kind; a chart file's data resolves next to the file; a `.puml` image link and directive write `data-plantuml-base` equal to the file's path | render tests (dependencies of each form, the data path, the base attribute); DIAG-053 tests pass unchanged |
| AC8 | Errors: each kind's error box has `myst-diagram-error`, its text unchanged, its reason (if any) in a closed `details`, the source panel shown closed; the theme is followed | page tests for a broken `.mmd`, `.puml` and `.vl.json` file; the existing DIAG-015/023/032/089/121/123 tests pass (only the chart `details` assertion changes, with its reason); the visual scenario shows one broken file per kind, cream and dark |
| AC9 | A click on a diagram read from a file opens the file (reading mode click; edit mode Ctrl/Cmd+click); a plain click in edit mode and a click on a fence do what they do on the base | page tests through `pageInput.ts` per kind; DIAG-127 tests unchanged |
| AC10 | The HTML export holds the drawing of each form; a Vega chart from a file has tooltips in the preview and none in the export | export tests (as `test/page/chartCsp.test.ts`) for a file-based chart and a file-based Mermaid figure |
| AC11 | Scripts: each engine script loads only with a figure of its kind, from a fence, a directive only or a link only; Mermaid as `type="module"`; PlantUML only with the built-in renderer; Vega once for both chart kinds; the hand-written checks of `webview.ts` are gone | DIAG-129 tests extended; `git grep -n -e injectMermaidRenderer -e "myst-mermaid-figure" -e "myst-plantuml-figure" -e "myst-vega-figure" -- src/session/webview.ts` prints nothing |
| AC12 | No regression on fences and `{uml}` | every existing test that names Mermaid, PlantUML or Vega passes; `git diff <base>..HEAD -- test/` shows no assertion removed or weakened, except the DIAG-068 S2 caption, the chart `details` open state, and exact-markup assertions that only gain the generic classes and attributes of A4, each listed in the PR body with its reason |
| AC13 | Requirements | `just requirements-lint`, `just requirements-update` (no diff after it), `okfreq validate --check-links --project-root .`; `git diff <base> -- requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-001.md requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-006.md` is empty |
| AC14 | Writing skill | `writingSkill.test.ts` passes; `SKILL.md` at most 160 lines; the table names the four file directives and the image links |
| AC15 | Contract A1 to A10 and the `{mermaid}` mechanism | the round report says, for each, holds or differs and what was done; the Verifier checks each "holds" against the sister's code at the base |
| AC16 | Gates | `just check` (with `check-limits`) and `just preflight` (static stage on Windows); the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`) green at the head: visual, integration, acceptance |

## Process notes

- **Early heavy CI applies**: the CR adds visual scenarios.
- **Blast radius 3**: render pipeline, page modules and webview injection all change; the Inspector
  uses Opus. Rounds: the default limit of 3.
- **Stack**: the base is the sister CR's branch. Rebase whenever it moves.
- **Issue #557**: the comment for the sister and this CR was approved by the owner and posted on
  2026-12-01 (`../excalidraw-drawio-rendering/02-answers.md`). The Driver posts nothing on the issue;
  the PR says "Part of #557" (decision 7).

## Out of scope

- The `!include` fix (`1-inbox/plantuml-include-from-file`).
- Other extensions: `.mermaid`, `.plantuml`, `.pu`, `.iuml`, a plain `.json`.
- Options on fences; editing a diagram in the preview (2-backlog/P4/drawio-block); new PlantUML or
  Vega engine features; the JAR pipeline beyond receiving the file text; moving the four kinds onto
  the page runtime (`ownPageModule: false`).
- Removing the kind classes (decision 5). Re-recording feature clips.

## Questions for the Chief of Staff

None blocking. Two points go back to the sister's spec, so both specs agree:

- its interface table gives Mermaid the marker `class="myst-mermaid-figure"`, which its own step-4
  markup stops matching (this spec: decision 6);
- its step 1 and D8 assume no diagram directive is known to the parser; `{mermaid}` is (this spec:
  "`{mermaid}` is the one diagram directive the MyST parser knows"). If the sister prefers to own the
  mechanism in its shared code, this CR uses it.
