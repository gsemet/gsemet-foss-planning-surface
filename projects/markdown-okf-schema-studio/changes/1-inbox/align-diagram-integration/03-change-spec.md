# One model for Mermaid, PlantUML and Vega: file directive, image link, shared options

Short name: `diagram-align`. Issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557
(shared with the sister CRs; this PR says "Part of #557"). Facts read at `origin/main` `860e9424`.
Decisions: the owner's answers diagrams-native-Q6, Q9 A and Q10 A
(`../excalidraw-drawio-rendering/02-answers.md`, series 2) and diagram-align-Q1 A and Q2 A
(`02-answers.md`, series 1). Revised after spec critic round 1 (`work/critic-1.md`, 8 findings, all
applied), then aligned with the sister's spec as revised after its critic rounds 2 and 3 (its table
"The interface the sister CRs plug into", its step 4 for the bodies parsed by later passes, its
step 5 for kinds sharing a bundle). Revised after spec critic round 2 (`work/critic-2.md`, 5
findings, the Chief of Staff's decisions applied on this CR's side; the sister's spec is unchanged).
Destination: batch-11.

## Goal

A writer can show a Mermaid diagram, a PlantUML diagram or a Vega / Vega-Lite chart in the same
three ways as an Excalidraw drawing after the sister CR: a fence in the page (exists), a directive
that names a file or holds the source, and an image link to the file. Every directive form honours
the shared options (`:alt:`, `:width:`, `:align:`, `:caption:`, `:label:` with its alias `:name:`)
and every kind behaves the same way on an error (layout), a theme change, a changed file, a refused
path, a click, the HTML export and the size limits. The fences and the `{uml}` / `{plantuml}`
directives behave as before, apart from the changes listed.

The `!include` bug of a diagram read from a file is not in this CR: it is CR-526
(`4-batch/2-actives/526-plantuml-include-from-file`, short name `include-fix`), running in batch-11
on `origin/main` (owner, diagram-align-Q1 A). See "Relation to include-fix".

## Dependency on the sister CR

This CR depends on `1-inbox/excalidraw-drawio-rendering` (short name `diagrams-native`), whose spec
(`../excalidraw-drawio-rendering/03-change-spec.md`) builds the common diagram renderer. Its section
"The interface the sister CRs plug into" (the table and the paragraph under it) is this CR's
contract; its column "What `diagram-align` adds" is this CR's list of work. Stack mode: the sister's
branch is the base of this CR's branch; the sister bases on the main that holds include-fix; this CR
starts coding once the sister has committed the common renderer (its first commit, with the
fake-kind tests of its AC14), and rebases whenever the sister's branch moves.

The sister leaves the Mermaid, PlantUML and Vega fences and `{uml}` / `{plantuml}` on today's markup,
code and script checks. **This CR moves them**: after it, no form of the four kinds is on today's
markup, and the normalize rules "mermaid diagram", "vega chart" and "plantuml diagram"
(`src/core/render/mystNormalize.ts`) and `normalizeDiagram` are gone or reduced to what the new pass
calls.

### The contract (from the sister's spec)

The sister's spec says A1 to A10 hold as written below. The coder writes in the round report, for
each one: holds against the sister's committed code, or differs and what was done.

- **A1. Kind registry.** This CR adds four descriptors to the registry (for example
  `src/core/render/diagramKinds.ts`), each with `ownPageModule: true`, so the page runtime leaves
  them alone and their page modules keep drawing them (Mermaid's lazy chunks, DIAG-129 S3; PlantUML's
  built-in engine or JAR, DIAG-024, with its host include requests; Vega's live view with tooltips,
  DIAG-123). The page engines are not rewritten.

  | id | label | cssName | sourceSummary | fences | directives | extensions | attributes | fileMessageClass | script |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | `mermaid` | `Mermaid` | default (`mermaid`) | default ("Diagram source") | `mermaid` | `mermaid` | `.mmd` | none | none | today's bundle and attribute, `type: "module"` |
  | `plantuml` | `PlantUML` | default (`plantuml`) | default | `plantuml` | `uml`, `plantuml` | `.puml` | rules for `data-plantuml-file`, `data-plantuml-base` if the prefix rule does not already keep them | `"myst-plantuml-error"` | today's bundle and attribute, `type: "classic"`, `loadWhen: (s) => s.plantUmlRenderer === "builtin"` |
  | `vega-lite` | `Chart` | `vega` | "Chart source" | `vega-lite` | `vega-lite` | `.vl.json` | rules for `data-myst-chart-kind`, `-files`, `-errors` if needed | none | today's Vega bundle and attribute, `type: "classic"` |
  | `vega` | `Chart` | `vega` | "Chart source" | `vega` | `vega` | `.vg.json` | as `vega-lite` | none | the same Vega bundle (injected once) |

  `options` is empty and `plainImageSuffixes` is empty for all four. `sourceLanguage` is what the
  source panel uses today. The fence languages, the bundle names, the class stems and the summaries
  are the ones `src/core/render/mystNormalize.ts` (`normalizeDiagram`, lines 55 to 95: stem `vega` for
  charts, summary "Chart source" for charts and "Diagram source" otherwise) and
  `src/session/webview.ts` use today; the coder copies them, case rules included. The `label` is the
  word today's messages use (`mystNormalize.ts:59`: "Mermaid", "PlantUML", "Chart"). Today's
  `data-myst-*` and `data-plantuml-*` attributes pass the sanitizer by prefix
  (`ALLOWED_ATTRIBUTE_PREFIXES`, `html-sanitizer.ts:94`); `attributes` rules are added only where the
  coder finds the diagram plug-in's rules need them.

  **Script marker.** The four kinds use the default `markers`, `[data-diagram-kind="<id>"]`, which
  the common markup writes on the diagram `div` of every form. Since this CR moves every form of the
  four kinds onto the common markup, no kind lists today's class string
  (`class="myst-mermaid-figure"` …) as an extra marker. The two Vega kinds share one script by the
  sister's step-5 rule: kinds naming the same `bundle` get one script tag, injected when any marker
  of any of them matches, and must agree on `attribute`, `type` and `loadWhen` (both: today's Vega
  attribute, `classic`, no `loadWhen`); the sister's registry unit test fails if two descriptors with
  the same `bundle` disagree, and it covers `vega-lite` and `vega` once registered. The three hand-written checks of
  `webview.ts` (`injectMermaidRenderer` and the PlantUML and Vega checks, lines 315 to 328) are
  removed; the registry loop replaces them.
- **A2. Shared file read.** The sister's `resolveDiagramFiles` runs in the "includes" pass, before
  every per-kind step, reads the file of a directive with a path or of an image link, records the
  dependency (and the missing candidate), and stores `data.diagramFile` and `data.diagramFilePath` on
  the node. This CR moves `{uml}` / `{plantuml}` from `resolvePlantUmlFile`
  (`src/core/render/mystRenderer.ts`) onto it and deletes `resolvePlantUmlFile`; DIAG-068 S1 to S8
  behave the same. The per-kind steps of this CR stay in the "includes" walk (`expandIncludes`) after
  `resolveDiagramFiles` and read `data.diagramFilePath`:
  - PlantUML: the include base of a diagram read from a file (today `resolvePlantUmlFile` sets
    `node.data.plantUmlBase = read.path`, `mystRenderer.ts:209`) comes from `data.diagramFilePath`,
    for the directive and for the image link; a diagram of a document pulled in by `{include}` keeps
    the included document's path as its base (today `expandIncludes` sets `plantUmlBase:
    sourcePath`, `mystRenderer.ts:292`). Those two lines only set the base on the node; nothing is
    collected there. The step sets `node.data.diagramAttributes` with `data-plantuml-file` and
    `data-plantuml-base`, written as today. `plantUmlBases` (include-fix) is collected where the
    "diagram figures" pass writes `data-plantuml-base` onto the diagram `div` (see "Relation to
    include-fix").
  - Charts: `resolveChartFiles` runs for every chart form (as today for fences); the relative data
    URLs of a chart read from a file resolve next to `data.diagramFilePath` (decision 3); a fence or
    a directive body resolves next to the document, as today (DIAG-122). The step sets
    `node.data.diagramAttributes` with `data-myst-chart-kind`, `data-myst-chart-files` and
    `data-myst-chart-errors`, written as today (`mystNormalize.ts:174-177`).
  - Mermaid has no per-kind step.
- **A3. Refusal texts and markup.** `describeDiagramFileRefusal(label, …)` and the eight texts of the
  sister's step-3 table, form `<Label> file X …` (its D6). PlantUML already uses it (its texts do not
  change); this CR gives it the labels `Mermaid` and `Chart`. The empty-directive text names the
  directive as written (`The {mermaid} directive needs …`, `{vega-lite}`, `{vega}`). The refusal
  markup is the sister's: `div.myst-diagram-file-error.myst-<cssName>-file-error >
  p.myst-diagram-file-message`, plus the descriptor's `fileMessageClass`. For PlantUML that is
  `div.myst-diagram-file-error.myst-plantuml-file-error > p.myst-diagram-file-message.myst-plantuml-error`,
  so today's selectors (`plantUmlFile.test.ts`, the DIAG-032 style test) still match. Mermaid's is
  `….myst-mermaid-file-error > p.myst-diagram-file-message`, the charts' `….myst-vega-file-error > p…`.
  DIAG-068 S4 and S5 and their tests do not change.
- **A4. Markup.** Every form of the four kinds (fence, directive with a path, directive with a body,
  image link, `{figure}` / `{image}`) is built by the sister's **"diagram figures" AST pass** of
  `mystRenderer.ts` (after "includes" and "toctrees", before "figure captions"), which calls
  `splitDiagramDirective` and builds a MyST figure container, so numbering, `{ref}` and `{numref}`
  resolve as for `{figure}`. The diagram directive plug-in's `render` is not used (it only carries
  the sanitizer rules). The markup is the sister's step 4 with the descriptor's `cssName` and
  `sourceSummary`: generic classes `myst-diagram-figure`, `myst-diagram`, `myst-diagram-source` next
  to `myst-<cssName>-figure`, `myst-<cssName>-diagram`, `myst-<cssName>-source` (so
  `myst-mermaid-*`, `myst-plantuml-*` and `myst-vega-*` for both chart kinds, as today);
  `data-diagram-kind` (the `id`: `vega-lite` or `vega`), `data-diagram-alt`, `data-okf-width`,
  `data-diagram-file`, the `align-*` class; the per-kind attributes of A2 merged from
  `node.data.diagramAttributes` after the generic ones, never overwriting one. The kind classes stay
  because the page modules, styles and tests select them (decision 5). No `data-render-state` from
  the host, with one exception: the PlantUML JAR path (`useJar` on), where the host draws the
  diagram and `injectPlantUmlDiagrams` (`src/core/render/plantUmlRenderer.ts:465-498`) sets
  `data-render-state` on the diagram `div` after the sanitizer, as today (DIAG-105; see "Sizing and
  alt").

  **Bodies parsed after the pass.** Two later passes parse new Markdown: "version admonitions"
  (`expandVersionAdmonitions`, `mystBlockTransforms.ts:294`) and the one-block raw `<details>` case
  of "raw details and kbd" (`mystBlockTransforms.ts:191`). The sister makes each apply the "diagram
  figures" conversion to the body it parses. Today the four kinds' fences in a `{versionadded}`,
  `{deprecated}` or raw `<details>` body draw, because their normalize rules run later, in
  "normalize nodes"; once this CR removes those rules, they draw only through that hook. So a
  `mermaid`, `plantuml`, `vega-lite` or `vega` fence and a `{mermaid}` / `{uml}` / `{vega-lite}`
  body there keep drawing (AC12). A file form there (directive with a path, image link) gets the
  fallback "`<Label> file X could not be read.`", because "includes" has already run, as
  `{uml} a.puml` inside `{versionadded}` gives today. A chart fence there keeps today's data
  behaviour (its data files are read in "includes", which has run).
- **A5. Image link and `{figure}` / `{image}`** (the sister's step 1, step 4 and D3), for each of
  `.mmd`, `.puml`, `.vl.json`, `.vg.json` (case-insensitive, relative, no query or fragment):
  - alone in its paragraph: drawn, the link text as `:alt:`; it becomes the figure in place of its
    paragraph, before "bare block images" could wrap it;
  - the picture of a `{figure}` or `{image}` directive: **one figure, never nested**. `{figure}
    a.mmd` (or a `{figure}` around the image link) gives one `figure`: the `{figure}`'s own element
    (its `id`, `align-*` class, number and `figcaption` as today) gains `myst-diagram-figure
    myst-<cssName>-figure`, its image is replaced by `a.myst-diagram-file > div.myst-diagram` and the
    source `details`, and its `:width:` and `:alt:` go to `data-okf-width` and `data-diagram-alt`.
    `{image} a.mmd` gives the markup of `{mermaid} a.mmd` with the image's `:alt:`, `:width:` and
    `:align:`, and no caption;
  - inside a sentence: stays a link to the file, with the warning diagnostic "A Mermaid image link is
    drawn only when it is alone in its paragraph." (the kind's label: `PlantUML`, `Chart`).

  `![x](data.json)` and the other extensions of "Out of scope" stay plain images, as on the base.
- **A6. Click** (the sister's D4): a diagram read from a file sits in `a.myst-diagram-file`; reading
  mode, a click opens the file; edit mode, Ctrl/Cmd+click opens it and a plain click opens the block's
  source editor (DIAG-127). A fence or a directive body has no link and keeps today's click (DIAG-127;
  the Mermaid source editor).
- **A7. Error display.** The runtime's display and its `unavailable` state are for
  `ownPageModule: false` kinds only. The sister raises `unavailable` on an event (the `error` event of
  `script[<attribute>]`, or the window's `load` with no drawer registered for the kind), never on a
  timeout; with `ownPageModule: true` the four kinds never receive it: their modules keep today's
  behaviour when their engine is missing or fails, and their texts (Mermaid DIAG-015, PlantUML
  DIAG-023, DIAG-032, DIAG-089, charts DIAG-123). The layout is shared (owner, diagram-align-Q2 A);
  see "Error display".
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

### `{mermaid}`: the name mystmd defines

`{mermaid}` is one of mystmd's default directives (`myst-directives` `dist/mermaid.js`: body
required, no argument, options `label`, `name`, `class`), so, at `860e9424`, `{mermaid} a.mmd` with
no body becomes a `mystDirectiveError` ("required body not provided for directive: mermaid"), and
with a body the argument and the options `:alt:`, `:width:`, `:align:`, `:caption:` are warned and
dropped.

The mechanism is the sister's (its step 1, "A name mystmd already defines", and D8; the Chief of
Staff's decision on its critic-2 finding 3): this CR adds `mermaid` to `MYSTMD_DIAGRAM_DIRECTIVES`
(empty in the sister), and `loadEngine` removes it from mystmd's `defaultOptions.directives` for
every parse through `withoutMystDirectives`. `{mermaid}` then comes out as a `mystDirective` that
`splitDiagramDirective` reads like the other kinds, at every `mystParse` site (`mystEngine.ts`,
`mystRenderer.ts`, `mystBlockTransforms.ts`, `mystContextTags.ts`) and in nested parses. The
sister's drift test then requires `mermaid` in the constant, since the Mermaid descriptor lists it.
No fork or patch of myst-parser or myst-directives.

Consequences for the `{mermaid}` body form, which keeps drawing as today:

- `:label:` / `:name:` follow the shared label rule (below) instead of mystmd's directive; the label
  becomes the figure's `id` and a `{ref}` / `{numref}` target.
- `:class:`, accepted by mystmd and never written by today's markup (`normalizeDiagram`), becomes an
  unknown option: a warning diagnostic, ignored (decision 8). No test, doc or skill example uses it
  at `860e9424`.
- Its tests (`test/core/mapping/rawCopy.test.ts`, `test/core/preview/contentPatch.test.ts`,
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
6. **The script marker is the default `data-diagram-kind="<id>"`** for the four kinds (A1), with no
   extra class-string marker, because every form moves onto the common markup.
7. **The PR does not close issue #557**: "Part of #557". draw.io closes it.
8. **`:class:` on `{mermaid}` warns as an unknown option**: the shared option set has no `class`,
   and today's markup never wrote it.
9. **A chart without `:alt:` is labelled "Chart diagram"** on its `svg` (`aria-label`, with
   `role="img"`): the diagram `div`'s `aria-label`, the text charts carry today (DIAG-121). Mermaid
   and PlantUML keep "Mermaid diagram" and "PlantUML diagram" (Chief of Staff, critic-2 finding 2).

**The label rule** is the sister's, which is mystmd's (`labelDirectiveOption` in `myst-directives`;
`myst-parser` `dist/inlineAttributes.js` lines 43 to 59): `:label:` is the option and `:name:` its
alias; with both, `:label:` wins and a warning diagnostic says that `:name:` was ignored. It applies to
the four kinds, `{mermaid}` included. Not a decision of this CR.

## What changes

### Directives

- `{mermaid} path.mmd`, with or without a body, with the shared options (see the section above).
  An absolute path is refused (A3).
- `{uml}` / `{plantuml}`: the shared options are shown. Today they are accepted and ignored
  (`plantUmlFileRequest` in `src/core/render/mystNormalize.ts`, the Known issue of DIAG-068). The
  option lines at the top of a body are options, not diagram source (`splitDiagramDirective`).
  Everything else stays the same: the file read (now the shared one), `data-plantuml-file`,
  `data-plantuml-base`, the include base of nested diagrams, the empty-`{uml}` text (now from the
  shared table, same words), the JAR receiving the file text.
- `{vega-lite} [path]` and `{vega} [path]` (new): they draw the chart in the file or in the body.
  `chartKindOf` (`src/core/render/chartData.ts`) learns the directive and link forms through the
  registry. The data files of a chart read from a file resolve next to it (decision 3).

### Fences

The `mermaid`, `plantuml`, `vega-lite` and `vega` fences move onto the "diagram figures" pass and the
common markup (A4), with no options (decision 4). Their drawing, texts and click do not change.

### Image links

A5, for the four extensions. The file is read by the shared read (A2), so a refused or missing file
shows the same text as the directive (A3).

### Error display (owner, diagram-align-Q2 A)

Each kind keeps its page module and its error texts, word for word. The layout is the sister's:

- Mermaid and the charts: the error box `div.myst-mermaid-error` (`mermaidError.ts`) and
  `div.myst-vega-error` (`chartError.ts`) gains the generic class `myst-diagram-error`; it holds the
  kind's message paragraph and the engine reason in a closed `details` under it (Mermaid already;
  the chart's `details` is open today, `chartError.ts:16`, and becomes closed).
- PlantUML, two cases, as on the base:
  - **Error picture.** On a syntax error the built-in engine draws its own error picture; the page
    shows it as the drawn `img`, with state `error`, and writes no box (DIAG-032, commits `63977dfe`
    to `011f0f5e`). This does not change: no `myst-diagram-error` element, the source panel shown.
  - **Message.** Where the page module writes a message instead of a picture (`showMessage`,
    `src/page/modules/plantumlDiagram.ts:221`: source too large, unsupported diagram, a failed
    draw) and where the JAR path writes one (`injectPlantUmlDiagrams`, the `p` for a result in
    `error` or `unavailable`), the element stays a `p` and keeps the class `myst-plantuml-error`, and
    gains `myst-diagram-error`: `p.myst-plantuml-error.myst-diagram-error`. PlantUML has no separate
    reason, so no `details`.
- The source panel `details` is shown, closed, when the diagram's state is `error` or
  `unavailable` (as CR-521 left it), in both shapes of the sister's markup, for the four kinds:
  `figure > div.myst-diagram + details` (fence, directive with a body) and
  `figure > a.myst-diagram-file > div.myst-diagram` with the `details` a sibling of the `a`
  (directive with a path, image link, `{figure}` / `{image}` naming a file). Today's rules
  (`src/core/preview/styles/contentBlockStyles.ts:459-461`, the kind diagram `~` the kind `details`)
  match only the first shape: in the second, the `details` is not a sibling of the diagram `div`. If
  the sister's `diagramStyles.ts` already has a rule that shows `details.myst-diagram-source` for both
  shapes, this CR uses it and adds nothing; otherwise this CR adds to
  `src/core/preview/styles/diagramStyles.ts`:

  ```css
  #sphinx-myst-preview-content .myst-diagram:is([data-render-state="error"], [data-render-state="unavailable"]) ~ details.myst-diagram-source,
  #sphinx-myst-preview-content a.myst-diagram-file:has(> .myst-diagram:is([data-render-state="error"], [data-render-state="unavailable"])) ~ details.myst-diagram-source {
    display: block;
  }
  ```

  The `:has()` is on the link, with a child combinator, never on the figure (the comment at
  `contentBlockStyles.ts:456-458` rules out a `:has()` on the figure); the link holds only the
  diagram `div`. Both selectors outrank the kinds' hiding rules (`details.myst-<cssName>-source {
  display: none }`). Today's three kind rules stay (decision 5).

A file refusal (A3) is a different element, `p.myst-diagram-file-message`, written by the host; it
does not get `myst-diagram-error`. A test that asserts the chart's `details` open changes with the
reason "diagram-align-Q2 A, shared layout". No other error assertion changes, apart from exact-markup
assertions on the PlantUML message `p` that gain `myst-diagram-error`.

### Sizing and alt

Each page module of the four kinds (Mermaid, PlantUML, and the Vega module for `vega-lite` and
`vega`) calls the sister's `sizeDrawnDiagram(diagram, drawn)` after each draw (and redraw, theme
change included), with its drawn element: Mermaid's `img` (`mermaidPreview.ts:99`), PlantUML's `img`
(`plantumlDiagram.ts:210`), Vega's inline `svg` (the view uses `renderer: "svg"`, `vegaView.ts:72`;
the module puts it in the page at `vegaPreview.ts:65`). The sister's `applyFigureSizes` selects
`.myst-diagram svg[data-okf-width]` and floats `figure.myst-diagram-figure`, and its fill rule
covers `:is(img, svg)`, so `:width:` and `:align: left|right` apply to every kind as for an
Excalidraw drawing. Nothing is added to the shared function.

**`:alt:` reaches the drawn picture.** Each of these modules copies the diagram `div`'s
`data-diagram-alt` to its drawn element after each draw and redraw:

- Mermaid: the `img`'s `alt`, in place of the hard-coded "Mermaid diagram"
  (`mermaidPreview.ts:101`), which stays the `alt` when the `div` has no `data-diagram-alt`;
- PlantUML (built-in engine): the `img`'s `alt`, in place of the hard-coded "PlantUML diagram"
  (`plantumlDiagram.ts:212`), which stays the default; the engine's error picture takes it too;
- Vega (both chart kinds): the inline `svg` gets `role="img"` and `aria-label` set to
  `data-diagram-alt`, or, without it, to the diagram `div`'s `aria-label` ("Chart diagram", the text
  charts carry today, DIAG-121) (decision 9). Vega's SVG renderer writes neither attribute on its
  root `svg` (`vega-scenegraph`, `SVGRenderer.initialize` and `resize`), so they hold across its
  redraws; the module sets them after each mount.

**PlantUML through the JAR** (`useJar` on). The host draws the diagram: `injectPlantUmlDiagrams`
(`src/core/render/plantUmlRenderer.ts:465-498`) replaces the diagram `div`'s children with an `img`
and sets `data-render-state`, and the page module does not draw it. So the host gives the same
result as `sizeDrawnDiagram` and the alt copy: the `img` it injects carries the diagram `div`'s
`data-okf-width` and, as `alt`, its `data-diagram-alt` (default "PlantUML diagram", as today). The
content patch's `applyFigureSizes` (`contentPatch.ts:119`) then finds `img[data-okf-width]` in the
page and, through the sister's `closest("figure.myst-diagram-figure")`, floats the figure; the
sister's fill rule makes the `img` fill it. AC4 holds with the JAR as with the built-in engine. Its
message `p` follows "Error display".

### Shared behaviours

For each kind, in each form (fence, directive with body, directive with file, image link,
`{figure}` / `{image}`): the error layout above; the theme (DIAG-005, DIAG-023, DIAG-126); a changed
or created file redraws (the dependency of A2; PlantUML's include watch, DIAG-053); one refusal text
per reason (A3); the click (A6); the export (A10; Vega tooltips in the preview only, DIAG-123); the
size limits (A9); the engine script loads only when the page holds a figure of its kind, from any
form (A1, DIAG-129).

### Architecture and size

- `plantUmlBases` leaves the normalize walk: if include-fix still passes it through `NodeVisit`,
  `normalizeNode` and `walk` (`mystNormalize.ts`) when this CR starts, this CR removes that argument
  and the "normalize nodes" pass calls `walk(state.ast, state.diagnostics)` again (see "Relation to
  include-fix").
- New code goes into new modules. `src/core/render/mystNormalize.ts` (609 lines),
  `src/core/render/mystRenderer.ts` (624) and `src/session/webview.ts` (364) shrink or take only the
  calls to the new modules; nothing goes over the 800-line ratchet and the baseline does not grow.
- The layering holds: core does not import the page or the host. No new dependency.

## Relation to include-fix

CR-526 (`4-batch/2-actives/526-plantuml-include-from-file`) lands on main first; the sister bases on
the main that holds it, so this CR's base holds it too. include-fix adds `plantUmlBases` (the
`data-plantuml-base` values a render wrote) on `SourceRenderOutput` and `RenderStage`; the host
accepts them as `from` of an include request. The bases are set on the node in "includes"
(`mystRenderer.ts:209`, `resolvePlantUmlFile`, and `:292`, `expandIncludes`, at `860e9424`), but
include-fix collects them where they are written to the HTML: in its worktree on 2026-12-01
(uncommitted), the "plantuml diagram" rule of `mystNormalize.ts` adds `node.data.plantUmlBase` to a
`plantUmlBases` set that `walk`, `normalizeNode` and `NodeVisit` pass down from the render state
(`mystRenderer.ts`, the "normalize nodes" pass). The sister's spec still says "collected where
`resolvePlantUmlFile` sets `plantUmlBase`"; the code above is what this CR follows.

This CR collects the bases wherever include-fix finally does, moved to where this CR writes the
attribute:

- If include-fix still collects in the "plantuml diagram" normalize rule, this CR deletes that rule
  (see "Dependency on the sister CR"), so it moves the collection to the step that writes
  `data-plantuml-base` onto the diagram `div`: the "diagram figures" pass's conversion, where it
  merges `node.data.diagramAttributes` (A4). The conversion adds the `data-plantuml-base` value it
  writes to the render state's `plantUmlBases`. The two later passes that call the conversion
  ("version admonitions", raw `<details>`) pass the same set; their diagrams carry no base, since
  "includes" has run, so they add nothing. The `plantUmlBases` argument leaves `walk`,
  `normalizeNode` and `NodeVisit`.
- If include-fix collects somewhere this CR keeps (for example from the final HTML), the collection
  stays there.
- Either way the list equals the set of `data-plantuml-base` values of the HTML: a PlantUML file read
  by `resolveDiagramFiles` (its `data.diagramFilePath`) and a diagram of an included document (that
  document's path). include-fix's test 1 (`test/core/render/plantUmlFile.test.ts`, the real render
  whose `plantUmlBases` equals the `data-plantuml-base` values of the HTML) guards it and passes
  unchanged.
- This CR adds the `.puml` image link's base: the link's `data.diagramFilePath` is written as its
  `data-plantuml-base` and so goes into `plantUmlBases`, and the host serves an `!include` of that
  diagram. A new test (not a change to test 1) renders a `.puml` image
  link and checks the equality, and a session test in the shape of include-fix's test 3
  (`test/session/diagReq.plantuml.requirements.test.ts`) serves an include whose `from` is the
  link's base.

The writing skill and `docs/user/plantuml.md` say nothing more about `!include` from a `.puml` file
than include-fix wrote.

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
  extension; alone in a paragraph, in `{figure}` / `{image}` (one figure), inside a sentence (link and
  diagnostic); `.json` stays a plain image.
- **DIAG-135** (shared options): the four kinds, with a file and with a body; the label rule.
- **DIAG-136** (file read, refusal, redraw): labels `Mermaid`, `PlantUML`, `Chart`.
- **DIAG-137** (click): the four kinds.
- **StRS DIAG-017**: check only; if its description lists kinds, it gains the four.

Changed:

- **SwRS DIAG-068:** remove the Known issue; S2 changes from "the caption is not shown" to the caption
  shown under the figure (an assertion whose intent changes: the reason is decision diagrams-native-Q6,
  written in the test and the PR body); S4 and S5 do not change (A3); the file read is the shared one
  (Verification notes); include-fix's S8 text stays, with the image link's base added if S8 lists
  the bases.
- **SwRS DIAG-121:** remove the Known issue ("a MyST directive for charts does not exist"); add a
  scenario: a `{vega-lite}` / `{vega}` directive with a body draws the chart. S3 (a `json` fence stays
  code) is kept.
- **SwRS DIAG-122:** add a scenario: a chart file's data resolves next to the file.
- **SwRS DIAG-123, DIAG-015, DIAG-023:** the error scenarios name the shared layout (`myst-diagram-error`,
  reason closed); DIAG-123's chart `details` is closed. Texts unchanged.
- **SwRS DIAG-032:** the error picture of the built-in engine is unchanged (state `error`, no box);
  the message paragraph is `p.myst-plantuml-error.myst-diagram-error`; the source disclosure of a
  diagram read from a file (inside `a.myst-diagram-file`) is shown on an error as for a fence.
- **SwRS DIAG-105** (JAR results): the injected image takes the diagram's `data-diagram-alt` as its
  alt text (default "PlantUML diagram") and its `data-okf-width`; the message paragraph also has the
  class `myst-diagram-error`.
- **SwRS DIAG-135** (shared options, the sister's): its `:alt:` rows say where each kind puts it: the
  drawn image's alt (Mermaid, PlantUML, built-in and JAR), the chart `svg`'s `aria-label` with
  `role="img"`; without `:alt:`, "Mermaid diagram", "PlantUML diagram", "Chart diagram".
- **SwRS DIAG-129:** the table's Mermaid, PlantUML and Vega rows come from the registry; the marker is
  `data-diagram-kind`; Vega's script is injected once for either chart kind.
- **Proposed StRS DIAG-009** (PlantUML files): the "PUML files" bullet adds the image link and the
  shown options. **Proposed StRS DIAG-015** (charts): the description adds the `{vega-lite}` /
  `{vega}` directives and the image links. Main paths cite only SwRS that derive from them or that
  they `depends_on`.
- **Check only, change only where this CR changes the behaviour:** SwRS DIAG-001, DIAG-053,
  DIAG-089, DIAG-127, DIAG-128.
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
| AC1 | `{mermaid} a.mmd`, `{vega-lite} c.vl.json`, `{vega} c.vg.json`, `{uml} a.puml` and `{plantuml} a.puml` draw the file; `{mermaid}`, `{vega-lite}`, `{vega}` with a body draw the body; the four fences give the common markup; charts keep the stem `vega` and the summary "Chart source" | render tests in `test/core/render/` (generic and kind classes, `data-diagram-kind`, the summary, the file text, the dependency, `data.diagramFilePath`, `data-plantuml-*` and `data-myst-chart-*` on the diagram `div`); a visual scenario in the `diagrams` group, cream and dark, drawn pictures |
| AC2 | `{mermaid}` with a path, no body, and the shared options gives no mystmd diagnostic (no "required body", "unexpected argument", "unexpected option") at every parse site; `MYSTMD_DIAGRAM_DIRECTIVES` holds `mermaid`; `:class:` warns as unknown | render tests on the diagnostics list in the main parse, an included file and a nested parse (inside an admonition); the sister's drift test passes with `mermaid` |
| AC3 | Image links, for each of the four extensions: alone in a paragraph, drawn with the link text as alt; in `{figure}` with `:align: right`, `:caption:`, `:label:`, one `figure` (no `figure` inside it) with `myst-diagram-figure`, the kind class, `align-right`, number, `figcaption`, `id`; in `{image}`, the directive's markup; inside a sentence, a link with the kind's warning diagnostic; `![x](d.json)` renders exactly as on the base | render tests (a table: 4 extensions x 4 cases), the `.json` control compared with the base output; the visual scenario |
| AC4 | The shared options on the four directives, with a file and with a body: alt (on the drawn picture: `img` `alt`, Vega `svg` `aria-label`, with the JAR too), width, align, caption numbered, `{ref}` / `{numref}` to `:label:` and to `:name:`, `:label:` wins over `:name:` with a warning; `:align: right` with `:width: 40%` floats each kind's figure at that width after its module draws, the drawn `img` (Mermaid, PlantUML) or `svg` (Vega) filling it | render tests per kind and option; the `:caption:` test of `plantUmlFile.test.ts` now expects a caption (reason next to it); page tests per module that `sizeDrawnDiagram` is called with its drawn element after a draw and a redraw, and that the figure gets `width: 40%` and the drawn element the figure's content width; page tests per kind (Mermaid, PlantUML built-in, `vega-lite`, `vega`) that after a draw and a redraw `data-diagram-alt` is the `img`'s `alt` (Mermaid, PlantUML) or the `svg`'s `aria-label` with `role="img"` (Vega), and that without it the text is "Mermaid diagram", "PlantUML diagram", "Chart diagram"; a render test with `useJar` on (`injectPlantUmlDiagrams` on the rendered HTML of `{uml} a.puml` with `:alt:` and `:width: 40%`) that the injected `img` carries the `div`'s `data-okf-width` and `alt`, and "PlantUML diagram" without `:alt:`; a screenshot of the visual scenario |
| AC5 | Refusals (absolute, URL, outside the roots, missing, over 5 MiB, include budget, empty directive) give the step-3 texts with labels `Mermaid`, `PlantUML`, `Chart` on each kind and form, in `div.myst-diagram-file-error.myst-<cssName>-file-error > p.myst-diagram-file-message`, PlantUML's `p` also `myst-plantuml-error`; a missing file draws once created; Restricted Mode reads only the document's folder | render tests (table test per kind); the DIAG-068 S4/S5 tests and the DIAG-032 style test pass unchanged |
| AC6 | Size limits: a `.mmd` file over 50,000 characters (under 5 MiB) draws Mermaid's "Maximum text size in diagram exceeded" picture, as a fence of the same text on the base; a chart file with more than 16 data files and a `.puml` file past DIAG-061's limits give today's messages | page test for the `.mmd` (the same result as the fence); render tests for the chart and PlantUML cases |
| AC7 | A changed file redraws, for each kind; a chart file's data resolves next to the file; a `.puml` image link and directive write `data-plantuml-base` equal to the file's path; `plantUmlBases` equals the `data-plantuml-base` values with a `.puml` image link, collected where the "diagram figures" pass writes the attribute (or wherever include-fix collects, if this CR keeps that place), and no `plantUmlBases` argument is left on `walk` / `normalizeNode`; the host serves an include from the link's base | render tests (dependencies of each form, the data path, the base attribute, `plantUmlBases`); include-fix's test 1 passes unchanged; `git grep -n plantUmlBases -- src/core/render/mystNormalize.ts` prints nothing; a session test as include-fix's test 3; DIAG-053 tests pass unchanged |
| AC8 | Errors: Mermaid's and the charts' error boxes have `myst-diagram-error`, their text unchanged, their reason in a closed `details`; PlantUML: a broken `.puml` file (a syntax error) shows the built-in engine's error picture as its `img`, state `error`, no `myst-diagram-error` element, and the source panel; the check "the error box has `myst-diagram-error`" applies to PlantUML's message case only (`showMessage` and the JAR's `p`: `p.myst-plantuml-error.myst-diagram-error`); for the four kinds the source panel `details` has a computed `display` other than `none` when the diagram is in `error` or `unavailable`, both in the direct shape (fence) and in the `figure > a.myst-diagram-file > .myst-diagram` shape (file directive, image link), and `none` when drawn; the theme is followed; the runtime gives none of the four kinds `data-render-state="unavailable"` (a window `load` with no runtime drawer, a failed script `error` event) | page tests for a broken `.mmd`, `.puml` and `.vl.json` file (classes, state, `details` closed; page tests do not load the stylesheet, so they do not check the display); a page test for a PlantUML message (source too large: `unavailable`, `p` with both classes) and a render test of `injectPlantUmlDiagrams` with an `error` result (`p` with both classes); a stylesheet test (`test/core/preview/`) that `PREVIEW_THEME_CSS` holds the selector named in "Error display" (or the sister's rule covering both shapes); the visual scenario, cream and dark, shows one broken file per kind in the file shape and one broken fence, and asserts the computed display of each source panel (`shownSource` of `test/visual/scenarioAssertions.ts` with selectors such as `figure > a.myst-diagram-file ~ details.myst-mermaid-source`); a page test that dispatches the two events and finds no runtime state or error display on the four kinds; the existing DIAG-015/023/032/089/121/123 tests pass (only the chart `details` assertion and exact markup of the PlantUML message `p` change, with their reason) |
| AC9 | A click on a diagram read from a file opens the file (reading mode click; edit mode Ctrl/Cmd+click); a plain click in edit mode and a click on a fence do what they do on the base | page tests through `pageInput.ts` per kind; DIAG-127 tests unchanged |
| AC10 | The HTML export holds the drawing of each form; a Vega chart from a file has tooltips in the preview and none in the export | export tests (as `test/page/chartCsp.test.ts`) for a file-based chart and a file-based Mermaid figure |
| AC11 | Scripts: each engine script loads only with a figure of its kind, from a fence, a directive only or a link only; Mermaid as `type="module"`; PlantUML only with the built-in renderer; Vega as one script tag for a page with both chart kinds, and for a page with only one; `vega-lite` and `vega` agree on `attribute`, `type` and `loadWhen`; the hand-written checks of `webview.ts` are gone | DIAG-129 tests extended (a page with a `vega-lite` and a `vega` figure holds one `vegaPreview.js` tag); the sister's same-bundle registry test passes with the four descriptors; `git grep -n -e injectMermaidRenderer -e "myst-mermaid-figure" -e "myst-plantuml-figure" -e "myst-vega-figure" -- src/session/webview.ts` prints nothing |
| AC12 | No regression on fences and `{uml}`, including in bodies parsed after the "diagram figures" pass | every existing test that names Mermaid, PlantUML or Vega passes; new render tests: a fence of each of the four kinds and a `{mermaid}` / `{uml}` / `{vega-lite}` body inside `{versionadded}`, `{deprecated}` and a raw `<details>` block get the common markup (with the kind classes and attributes), and `{mermaid} a.mmd` and `{uml} a.puml` there give the fallback text, each checked against the base's output for the forms that exist there; `git diff <base>..HEAD -- test/` shows no assertion removed or weakened, except the DIAG-068 S2 caption, the chart `details` open state, and exact-markup assertions that only gain the generic classes and attributes of A4 or `myst-diagram-error` on the PlantUML message `p`, each listed in the PR body with its reason |
| AC13 | Requirements | `just requirements-lint`, `just requirements-update` (no diff after it), `okfreq validate --check-links --project-root .`; `git diff <base> -- requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-001.md requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-006.md` is empty |
| AC14 | Writing skill | `writingSkill.test.ts` passes; `SKILL.md` at most 160 lines; the table names the four file directives and the image links |
| AC15 | Contract A1 to A10 | the round report says, for each, holds or differs and what was done; the Verifier checks each "holds" against the sister's code at the base |
| AC16 | Gates | `just check` (with `check-limits`) and `just preflight` (static stage on Windows); the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`) green at the head: visual, integration, acceptance |

## Process notes

- **Early heavy CI applies**: the CR adds visual scenarios.
- **Blast radius 3**: render pipeline, page modules and webview injection all change; the Inspector
  uses Opus. Rounds: the default limit of 3.
- **Stack**: the base is the sister CR's branch, itself on the main that holds include-fix. Rebase
  whenever it moves.
- **Issue #557**: the comment for the sister and this CR was approved by the owner and posted on
  2026-12-01 (`../excalidraw-drawio-rendering/02-answers.md`). The Driver posts nothing on the issue;
  the PR says "Part of #557" (decision 7).

## Out of scope

- The `!include` fix itself (CR-526, include-fix).
- Other extensions: `.mermaid`, `.plantuml`, `.pu`, `.iuml`, a plain `.json`.
- Options on fences; editing a diagram in the preview (2-backlog/P4/drawio-block); new PlantUML or
  Vega engine features; the JAR pipeline beyond receiving the file text; moving the four kinds onto
  the page runtime (`ownPageModule: false`).
- Removing the kind classes (decision 5). Re-recording feature clips.

## Questions for the Chief of Staff

None. The two points this spec raised with the sister are settled by its revised interface: the
marker is a list whose default is `data-diagram-kind="<id>"`, and `{mermaid}` goes through
`MYSTMD_DIAGRAM_DIRECTIVES`.
