# A common diagram renderer, and Excalidraw drawn natively in the preview

Short name: `diagrams-native`. Issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557
(shared with the two sister CRs). Facts read at `origin/main` `860e9424`. Decisions: the owner's
answers Q1 to Q11 in `02-answers.md` (series 1 to 3). Revised after spec critic round 1
(`work/critic-1.md`, 11 findings, all applied) and round 2 (`work/critic-2.md`, findings 1 to 7,
all applied, with the Chief of Staff's decisions in 3, 5 and 7), plus two contract points from the
revised `diagram-align` spec (a drawn element is an `img` or an inline `svg`; its kinds use the
default script marker). Destination: batch-11.

## Goal

A writer draws an Excalidraw scene in the preview in three ways, with nothing fetched and nothing
sent out of the page:

- an `excalidraw` fence holding the scene JSON (Q5);
- a `{excalidraw} a.excalidraw` directive naming a file, or a `{excalidraw}` directive with the
  JSON in its body (Q6);
- an image link `![alt](a.excalidraw)` (Q6, issue #557).

Every directive form honours `:alt:`, `:width:`, `:align:`, `:caption:` (a caption like `{figure}`)
and `:label:` / `:name:` (a `{ref}` / `{numref}` target). The drawing follows the preview theme (Q4).
An exported `.excalidraw.svg` or `.excalidraw.png` stays a plain image (Q7).

The CR also builds the **common diagram renderer**: one registry of diagram kinds, one host
pipeline (fence, directive, image link, options, file read, refusal, redraw, click, script loading)
and one page runtime (queue, cache, theme, error display, sizing, export state). Excalidraw is its
first kind. The two sister CRs plug into it without changing it:

- `1-inbox/drawio-rendering` adds draw.io (Q3, Q8);
- `1-inbox/align-diagram-integration` (`diagram-align`) moves Mermaid, PlantUML, Vega-Lite and Vega
  onto it (Q9, Q10). Its spec lists assumptions A1 to A10 about this renderer; this spec meets each
  one (see "The interface the sister CRs plug into").

## The common renderer

### Kind registry (core)

A new module, for example `src/core/render/diagramKinds.ts`, holds one descriptor per kind. It is the
only place that lists kinds; every other list in the code (directive plug-in names, page selectors,
script injection, export, copy, find, comments, width) reads the registry or the generic classes
below.

```ts
interface DiagramKindOption {
  name: string;                        // "page": written `:page:` in a directive of this kind
  values?: readonly string[];          // the allowed values; absent: any non-empty text
}

interface DiagramScriptSettings {
  plantUmlRenderer: string;            // the settings webview.ts reads today ("builtin", …)
}

interface DiagramKindScript {
  bundle: string;                      // "excalidrawPreview.js" under out/bundle/
  attribute: string;                   // "data-sphinx-preview-excalidraw"
  type: "classic" | "module";          // classic: `defer`; module: `type="module"` (Mermaid today)
  markers?: readonly string[];         // HTML texts that ask for the script, any one is enough;
                                       // default [`data-diagram-kind="<id>"`]
  loadWhen?: (settings: DiagramScriptSettings) => boolean; // default: always
}

interface DiagramKindDescriptor {
  id: string;                          // "excalidraw"; data-diagram-kind, the cache key
  cssName?: string;                    // the class stem (myst-<cssName>-figure …); default id
  label: string;                       // "Excalidraw"; used in messages and aria-label
  fences: readonly string[];           // ["excalidraw"]
  directives: readonly string[];       // ["excalidraw"]
  extensions: readonly string[];       // [".excalidraw"]  (lower case, matched case-insensitively)
  plainImageSuffixes: readonly string[]; // [".excalidraw.svg", ".excalidraw.png"]
  sourceLanguage: string;              // "json"; the highlight language of the source panel
  sourceSummary?: string;              // the source panel's summary; default "Diagram source"
  options: readonly DiagramKindOption[]; // the kind's own directive options (Q11); Excalidraw: []
  attributes?: Readonly<Record<string, DirectiveAttributeRule>>; // sanitizer rules of the kind's
                                       // own attributes on the diagram div (`directive.ts` type)
  fileMessageClass?: string;           // an extra class on the refusal paragraph (step 3)
  script?: DiagramKindScript;          // absent: the registry injects nothing (the kind's script
                                       // is loaded by its own code)
  ownPageModule: boolean;              // true: the kind's own page module draws it and the runtime
                                       // skips it; Excalidraw: false
}
```

The descriptor holds data and pure predicates only (no host API, no DOM). Every field is part of this
CR's contract, tested by the fake kinds of AC14, so `diagram-align` moves its kinds without changing
the descriptor:

- **`script`** carries what today's three checks in `src/session/webview.ts` do by hand: Mermaid loads
  as `type="module"` (`injectMermaidRenderer`), PlantUML only when `plantUmlRenderer === "builtin"`,
  and each check matches an exact string (`class="myst-mermaid-figure"`, `class="myst-plantuml-figure"`,
  `class="myst-vega-figure"`, `webview.ts` lines 315 to 328). A figure of the common markup has
  several classes (`class="myst-diagram-figure myst-mermaid-figure align-center"`), so such a string
  no longer matches it. Hence `markers`, a list where any one entry is enough, whose default
  `data-diagram-kind="<id>"` is written on the diagram `div` of every form of the common markup: a
  kind whose every form is on the common markup needs no other marker. A kind with a form still on
  today's markup lists that form's string as well (for example `class="myst-mermaid-figure"`).
- **Existing fences are not changed by this CR.** The Mermaid, PlantUML and Vega fences (and
  `{uml}` / `{plantuml}`) keep today's markup, code and script checks until `diagram-align` moves
  their kinds onto descriptors.
- **`cssName`, `sourceSummary`, `attributes`, `fileMessageClass`** let a kind keep the markup its
  page module and tests read today (step 3 and step 4): for example one stem `vega` for two chart
  kinds, the summary "Chart source", the attributes `data-myst-chart-*`, and PlantUML's
  `p.myst-plantuml-error`. Excalidraw uses none of them.
- **`ownPageModule`** (A1): a kind that keeps its page module (Mermaid's lazy chunks, PlantUML's
  engine or JAR, Vega's live view) sets it to `true`. The runtime then never queues, draws, marks
  `unavailable` or shows an error for that kind; its module does, as today. The host pipeline (forms,
  options, file read, refusal, markup, click, script loading) and the sizing call below still apply.
- **`options`** (Q11): each kind declares its extra directive options (for example `:page:` for
  draw.io; the draw.io CR decides which and how it uses them). They parse like the shared options,
  reach the drawer's `draw` and are part of the cache key (see "Page runtime").

### Host pipeline (core, in new modules)

1. **Recognise** the three forms, for every registered kind:
   - a code node whose language is in `fences`;
   - a directive whose name is in `directives`. Its argument is an optional relative path. Its body
     is optional: the option lines at its top are options; any other text is the inline source.
     With both a path and an inline source, the inline source is drawn (the rule `{plantuml}`
     follows today in `plantUmlFileRequest`, `src/core/render/mystNormalize.ts`). With neither, the
     figure shows the error "The {excalidraw} directive needs a diagram file path or a diagram
     body." (the `{uml}` sentence of today with the directive's name, see the refusal table);
   - an image node whose URL ends with one of `extensions` (case-insensitive), is relative, and has
     no query or fragment, when it stands alone in its paragraph or is the picture of a `{figure}` /
     `{image}` directive. A URL ending with a suffix in `plainImageSuffixes` is never a diagram and
     stays a plain image (Q7). An image node inside a sentence stays a link to the file and gets a
     warning diagnostic: "An Excalidraw image link is drawn only when it is alone in its paragraph."
     (decision D3).

   **How the directive options parse.** The MyST parser knows no diagram directive:
   `MYST_PARSE_OPTIONS` (`src/core/render/mystEngine.ts`) registers none, and `mystParse` is called
   at several sites (`mystEngine.ts`, `mystRenderer.ts`, `mystBlockTransforms.ts`,
   `mystContextTags.ts`), all with `MYST_PARSE_OPTIONS` and all with the parser of `loadEngine`
   (`mystEngine.ts`, the only import of `myst-parser` in `src/`). An unknown directive comes out as
   a `mystDirective` node whose `value` still holds its option lines (`myst-parser`
   `dist/directives.js` lines 46 to 60 fold `node.options` back into `value`), which is why `{uml}`
   tests them with `OPTION_ONLY_BODY` (`mystNormalize.ts`). This CR keeps that: it registers nothing
   with the parser (D8). Instead:
   - one pure function, for example `splitDiagramDirective(node)` in a new core module, returns the
     path (`node.args`), the options (the `:name: value` lines at the top of `value`, the
     `OPTION_ONLY_BODY` line pattern) and the inline source (the rest). The file read (step 2) and
     the "diagram figures" pass (step 4) both call it, so they agree;
   - a new directive plug-in, for example `src/core/directives/diagram.ts`, added to
     `MYST_DIRECTIVES` (`src/core/directives/registry.ts`) with `names` read from the registry's
     `directives`. It only carries the sanitizer `attributes` rules of step 4 (the generic ones and
     each kind's `attributes`). Its `render` is not used for diagrams: it runs in the "normalize
     nodes" pass, too late for figures (step 4). A `{figure}` / `{image}` directive is known to
     mystmd, so its own options parse as today.

   **A name mystmd already defines.** Such a name is not unknown: `{mermaid}` is one of mystmd's
   default directives (`myst-parser` `dist/myst.js` line 30; `myst-directives` `dist/mermaid.js`:
   body required, no argument, options `label`, `name`, `class`), so `{mermaid} a.mmd` becomes a
   `mystDirectiveError` ("required body not provided"), never the `mystDirective` that
   `splitDiagramDirective` reads. The Chief of Staff's decision (critic-2, finding 3): the names of
   registered diagram kinds that mystmd already defines are removed from mystmd's directive list for
   every parse, through one shared constant this CR exports:
   - `MYSTMD_DIAGRAM_DIRECTIVES` (for example in `diagramKinds.ts`): the directive names of
     registered kinds that mystmd also defines. Empty in this CR (mystmd has no `excalidraw`);
     `diagram-align` adds `mermaid` when it registers `{mermaid}`. A unit test keeps it exact: each
     name is in some descriptor's `directives`, and each descriptor directive that mystmd's default
     list defines (as a name or an alias) is in it.
   - Where it applies. A parse option cannot remove a directive in `myst-parser` 1.7.5:
     `parseOptions` (`dist/myst.js` lines 32 to 41) always puts mystmd's default directives first and
     appends `opts.directives`, and the first spec of a name wins (`dist/directives.js` lines 13 to
     30; a duplicate only warns). So `loadEngine`, once, after importing `myst-parser`, replaces its
     exported `defaultOptions.directives` with the same list without the specs whose `name` or
     `alias` is in the constant, through a pure core function, for example
     `withoutMystDirectives(specs, names)`. Every parse site then sees the same list, nested parses
     of directive bodies included (they reuse the same options); `MYST_PARSE_OPTIONS` stays the one
     options object of every site; nothing is registered with the parser (D8). The Driver checks at
     the base that no other `src/` module imports `myst-parser`; if the replacement does not reach
     a site, it stops and reports.

   The options: `alt`, `width`, `align` (`left`, `center`, `right`), `caption`, `label` with the
   alias `name`, and the kind's `options`. The label rule is mystmd's (`labelDirectiveOption` in
   `myst-directives`: the option is `label`, `name` its alias; the alias check of `myst-parser`, `dist/inlineAttributes.js`): with
   both, `:label:` wins and a warning diagnostic says that `:name:` was ignored. An unknown option, a
   value outside a `values` list or an unknown `align` value gives a warning diagnostic and is
   ignored. Fences take no options (as Mermaid and PlantUML today).

2. **Read the file** of a directive or image link through `context.readDiagramFile` (the
   `{include}` rules, `readBoundedText` and the resource policy), under the render's include budget,
   exactly as `resolvePlantUmlFile` does in `src/core/render/mystRenderer.ts`. The generalised
   function, for example `resolveDiagramFiles`:
   - records `read.path` (and `read.candidate` on a refusal of a missing file inside the roots) in
     `dependencies`, so a file changed outside the editor, or created after a "not found", redraws
     the document (`hostEvents.ts`, `session.queue.dependsOn`);
   - stores on the node the request and the resolved path, for example `data.diagramFile` (as
     written) and `data.diagramFilePath` (`read.path`), and the text as the node's source;
   - runs inside the "includes" pass, as `resolvePlantUmlFile` does today (`expandIncludes`), so a
     diagram of an included document reads its file relative to that document;
   - runs **before** every per-kind resolve step of the render, so a later step finds the resolved
     path: PlantUML's includes resolve against the file (`plantUmlBase: read.path` today), chart data
     files sit next to the chart file. A per-kind step reads `data.diagramFilePath`; this CR does not
     move PlantUML's or the charts' steps (`diagram-align` does).
   - **PlantUML's `plantUmlBases` stays filled** (critic-2, finding 7). `1-inbox/plantuml-include-from-file`
     lands on main before this CR. It adds `plantUmlBases` (the list of `data-plantuml-base`
     values a render wrote) on `SourceRenderOutput` and `RenderStage`, collected where
     `resolvePlantUmlFile` sets `plantUmlBase` and where a diagram of an included document gets its
     base (`mystRenderer.ts` lines 209 and 292 at `860e9424`), and the host adds them to
     `issuedIds`. This CR does not move that read, so the list keeps filling as it does. When the
     `{uml}` / `{plantuml}` read moves into `resolveDiagramFiles` (`diagram-align`), the list fills
     from the new place: `data.diagramFilePath` of a PlantUML file, and the included document's
     path for a diagram of an included document. include-fix's test 1 guards it and passes
     unchanged.

   Relative paths inside a diagram file are not read by this CR (Excalidraw has none; draw.io and
   PlantUML define their own).

3. **One refusal text** per reason, with the kind's label in it. `describePlantUmlFileRefusal`
   (`src/core/render/plantUmlIncludes.ts`) becomes a shared `describeDiagramFileRefusal(label, request,
   refusal)`, and PlantUML calls it with `"PlantUML"`, so its texts do not change (sister A3, form
   `<Kind> file X …`). The three other PlantUML texts of today move into the same shared module with
   the label (or the directive name) as a parameter, so every text keeps its words (D6):

   | Reason | Text | Where it comes from today |
   | --- | --- | --- |
   | absolute path, URL, other scheme | `<Label> file X must be a relative path to a local file.` | `describePlantUmlFileRefusal` |
   | `missing-resource` | `<Label> file not found: X.` | `describePlantUmlFileRefusal` |
   | `resource-outside-root`, `symlink-escape` | `<Label> file X is outside the folders the preview reads (the workspace, or only the document's folder in Restricted Mode).` | `describePlantUmlFileRefusal` |
   | `too-large` | `<Label> file X is larger than the 5 MiB preview limit.` | `describePlantUmlFileRefusal` |
   | other refusal | `<Label> file X could not be read.` | `describePlantUmlFileRefusal` |
   | include budget of the render exhausted (before or after the read) | `<Label> file X was not read: the include budget of this render is exhausted.` (no diagnostic of its own: the budget diagnostic is reported once) | `resolvePlantUmlFile`, `mystRenderer.ts` |
   | the file step did not run for a node that names a file (fallback) | `<Label> file X could not be read.` | the "plantuml diagram" rule, `mystNormalize.ts` |
   | a directive with neither a path nor a body | `The {<name>} directive needs a diagram file path or a diagram body.` (`<name>` as written: `{uml}`, `{excalidraw}`) | the same rule, `mystNormalize.ts` |

   The Driver checks each sentence against the base before moving it and keeps it word for word. The
   refusal shows in place of the figure and as a warning diagnostic, as `{uml}` does today. Its
   markup has the generic classes next to the kind's, as the figure does:
   `div.myst-diagram-file-error.myst-<cssName>-file-error > p.myst-diagram-file-message`, plus the
   kind's `fileMessageClass` on the `p` when it has one; the source lines through
   `sourcePositionProperties`. For PlantUML (when `diagram-align` moves it) that is
   `div.myst-diagram-file-error.myst-plantuml-file-error > p.myst-diagram-file-message.myst-plantuml-error`,
   so today's selectors (`plantUmlFile.test.ts`, the DIAG-032 style test) still match.
   `p.myst-diagram-file-message` names only this refusal; the failed draw of the page runtime is
   `div.myst-diagram-error`, a different element.

4. **Emit one figure markup** for every kind and form (sister A4), in a new AST pass of
   `mystRenderer.ts`, for example **"diagram figures"**, placed after "includes" and "toctrees" and
   before "figure captions". The plug-in `render` runs in "normalize nodes", after "figure
   captions", "caption-less references" and "bare block images": too late for numbering, `{ref}`
   and a lone image link. The pass calls `splitDiagramDirective` and turns the directive, fence,
   image-link and `{figure}` / `{image}` forms of registered kinds into a MyST figure container
   holding the diagram, so the later passes treat it as a `{figure}`. Two later passes parse new
   Markdown after this one: "version admonitions" (`expandVersionAdmonitions`,
   `mystBlockTransforms.ts:294`) and the one-block raw `<details>` case of "raw details and kbd"
   (`mystBlockTransforms.ts:191`). Each applies the pass's conversion function to the body it parses,
   so a diagram in a `{versionadded}`, `{deprecated}` or raw `<details>` body is drawn. A file form
   there gets the fallback "`<Label> file X could not be read.`", because "includes" has already run,
   as `{uml} a.puml` inside `{versionadded}` gives today (critic round 3, finding 1). For a file `a.excalidraw`
   with all shared options (`:align: center`, `:width: 50%`, `:label: my-name`):

   ```html
   <figure class="myst-diagram-figure myst-excalidraw-figure align-center" id="my-name" data-line="…" data-end-line="…">
     <a class="myst-diagram-file" href="a.excalidraw">
       <div class="myst-diagram myst-excalidraw-diagram" data-diagram-kind="excalidraw"
            aria-label="Excalidraw diagram" data-diagram-alt="The alt text"
            data-okf-width="50%" data-diagram-file="a.excalidraw">SCENE JSON TEXT</div>
     </a>
     <details class="myst-diagram-source myst-excalidraw-source">
       <summary>Diagram source</summary><pre><code class="language-json">SCENE JSON TEXT</code></pre>
     </details>
     <figcaption>Figure 1: The caption</figcaption>
   </figure>
   ```

   - Class names: the generic class and the kind's, with the descriptor's `cssName` (default `id`):
     `myst-diagram-figure myst-<cssName>-figure`, `myst-diagram myst-<cssName>-diagram`,
     `myst-diagram-source myst-<cssName>-source`. `data-diagram-kind` always holds the `id`. The
     `summary` is the descriptor's `sourceSummary` (default "Diagram source").
   - Per-kind attributes: a per-kind resolve step may set `node.data.diagramAttributes` (a record
     of strings); the pass merges it onto the diagram `div` after the generic attributes and never
     overwrites a generic one. The sanitizer keeps an attribute under a prefix it allows today
     (`data-myst-`, `data-plantuml-`, `data-okf-`, `data-sphinx-`, `html-sanitizer.ts`) or with a
     rule in the kind's `attributes` (merged into the diagram plug-in's rules); it removes any other
     with the rule's diagnostic. Today's `data-myst-chart-kind` / `-files` / `-errors` and
     `data-plantuml-file` / `-base` pass this way unchanged.
   - The source lines are the `data-line` / `data-end-line` (and `data-sphinx-preview-included`)
     attributes of `sourcePositionProperties` (`src/core/render/mystNode.ts`), as every block.
   - The host writes **no `data-render-state`**: the sanitizer does not allow it
     (`src/core/security/html-sanitizer.ts`) and only the page sets it. A diagram without a state is
     pending for the export (`isPending` in `exportSnapshot.ts` takes anything other than
     `rendered`, `error` or `unavailable` as pending).
   - A kind with `options` writes the ones the writer gave as `data-diagram-options` (a JSON object of
     strings, sorted by name); absent when none. Excalidraw has none.
   - `:alt:` sets `data-diagram-alt`; the page copies it to the drawn image's `alt`. Without it the
     `alt` is "Excalidraw diagram" (the `aria-label`). An image link's text is its `:alt:`.
   - `:width:` goes through `normalizeImageSize` to `data-okf-width` on the diagram `div`; the page
     copies it to the drawn element and sizes it (see "Page runtime"), as for `{figure}`. Without a
     width the drawing takes its natural width and never more than the column (`max-width: 100%`,
     height auto).
   - `:align:` adds the `align-left`, `align-center` or `align-right` class of `{figure}`
     (`src/core/directives/figure.ts`).
   - `:caption:` and `:label:` / `:name:`: the "diagram figures" pass builds a MyST figure
     container (`kind: figure`, with `identifier` / `label` from the label and a caption node from
     `:caption:`) before the "figure captions" pass (`normalizeFigureCaptions`, `mystRenderer.ts`),
     so numbering, `{ref}` and `{numref}` resolve the same way as for `{figure}`. Without caption or
     label the figure has no number and no `figcaption`.
   - **Inside `{figure}` / `{image}`, one figure, never nested.** `{figure} a.excalidraw` (or a
     `{figure}` around the image link) gives one `figure`: the `{figure}`'s own element (its `id`,
     `align-*` class, number and `figcaption` as today) gains `myst-diagram-figure
     myst-<cssName>-figure`, and its image is replaced by the `a.myst-diagram-file > div.myst-diagram`
     and the source `details`. The `{figure}`'s `:width:` and `:alt:` (mystmd puts them on the
     image) go to the diagram `div`'s `data-okf-width` and `data-diagram-alt`. So
     `closest("figure.myst-diagram-figure")` finds the figure that carries the `align-*` class, and
     a `{figure}` with `:align: right` floats. `{image} a.excalidraw` gives the markup of
     `{excalidraw} a.excalidraw` with the image's `:alt:`, `:width:` and `:align:`, and no caption.
     A lone image link becomes the figure in place of its paragraph, before "bare block images"
     could wrap it.
   - The `<a class="myst-diagram-file">` is written only for a diagram read from a file (directive with
     a path, image link). It reuses the link path that exists today (`pageInput.ts`,
     `resolveNavigation` returns `{kind: "local", path}`), so a click opens the file in VS Code in
     reading mode, and Ctrl/Cmd+click opens it in edit mode, while a plain click in edit mode opens the
     source editor of the block as for every mapped block (DIAG-127, CR 217). This is decision D4.
     A fence or a directive with a body has no link.
   - The source panel `details` is closed and hidden while the drawing is pending or drawn, and shown
     (closed) when it is in error, as CR-521 left it for Mermaid and PlantUML.
   - The sanitizer keeps the new attributes through the diagram plug-in's `attributes` rules
     (`directive.ts`; `data-*` only, each with a validator: `data-diagram-kind` a registered id,
     `data-diagram-file` a relative path, `data-diagram-options` a JSON object of strings,
     `data-diagram-alt` any text) and the new classes; nothing more.

5. **Script injection.** `src/session/webview.ts` injects, for each kind with a `script`, its
   `bundle` with the nonce and its `attribute`, as `type="module"` or as a classic `defer` script per
   `type`, only when the HTML holds at least one of the kind's `markers` (default
   `[data-diagram-kind="<id>"]`) and `loadWhen` (default: always) accepts the settings. The loop
   reads the registry (DIAG-129 gains a row). The existing Mermaid, Vega and PlantUML checks stay as
   they are until `diagram-align` moves them onto descriptors (Mermaid: `type: "module"`; PlantUML:
   `loadWhen: (s) => s.plantUmlRenderer === "builtin"`; Vega: classic; each with the default
   marker, plus today's class string of any of its forms still on today's markup). The shell key
   changes when the set of scripts changes, as today (`contentPatch.ts`), so the first Excalidraw figure in a page
   reloads the shell once.
   Kinds naming the same `bundle` (the sister's `vega-lite` and `vega` share `vegaPreview.js`) get
   **one** script tag, injected when any marker of any of them matches. They must agree on
   `attribute`, `type` and `loadWhen`; a unit test over the registry fails if two descriptors with
   the same `bundle` disagree (critic round 3, finding 2).

### Page runtime (in `preview.js`, new modules)

A new runtime, for example `src/page/modules/diagramRuntime.ts`, generalised from
`mermaidPreview.ts` and `mermaidCache.ts`. It runs in the main page script; a kind's bundle only
registers a drawer:

```ts
interface DiagramDrawOptions {
  dark: boolean;
  options: Readonly<Record<string, string>>; // the kind's own options the writer gave ({} if none)
}

interface DiagramDrawer {
  kind: string;                                                  // the descriptor id
  draw(source: string, options: DiagramDrawOptions): Promise<string>; // a complete SVG document
}
```

The bundle registers it with a queue that works whatever the load order:
`(globalThis.studioDiagramDrawers ??= []).push(drawer)`; the runtime drains that queue on start and
replaces `push` with its own registration. The Driver may pick another name; the contract is "the
bundle hands over one `draw` function and nothing else".

The runtime does the rest for every kind whose descriptor has `ownPageModule: false` (it skips the
others entirely):

- finds `.myst-diagram[data-diagram-kind]` of those kinds, on load and on `studio:content-replaced`;
- draws in a queue, keyed by `(kind, dark, options, source)`, `options` being the
  `data-diagram-options` text (sorted by name, so equal options give equal keys), reusing a drawn
  result when the key did not change (the `plan` keep / reuse / render of `mermaidCache.ts`);
- detects dark from the preview with `isDarkBackground(getComputedStyle(document.body).backgroundColor)`
  (as `plantumlPreview.ts`), and redraws on a theme change (the MutationObserver on the theme
  attributes that `mermaidPreview.ts` uses);
- shows the result as `<img class="myst-diagram-image" src="data:image/svg+xml;…" alt="…">` in the
  diagram `div`, as Mermaid does, so the drawing never runs as part of the page DOM;
- sets `data-render-state` to `pending`, `rendered`, `error` or `unavailable` (the states
  `exportSnapshot.ts` reads);
- on a rejected `draw`, shows one error display (sister A7):
  `div.myst-diagram-error` with "Unable to render Excalidraw diagram. Its source remains available
  below." (the Mermaid sentence of `mermaidError.ts` with the label), a closed `details` holding the
  error message, and the source panel shown. If the bundle never registers, the state is
  `unavailable` with "The Excalidraw renderer is not available. Its source remains available
  below.". The trigger is an event, never a timeout, so nothing waits on the export's 10 s: the
  `error` event of the kind's script element (`script[<attribute>]`, a failed load), or the
  window's `load` event (at once when `document.readyState` is `complete`; every classic and module
  script has run by then) with no drawer registered for the kind, the script element being absent or
  loaded. A drawer that registers later draws the kind's diagrams then;
- sizes each drawing it shows, through an exported function, for example
  `sizeDrawnDiagram(diagram, drawn)`, where `drawn` is the element shown in the diagram `div`: an
  `img` (the runtime, Mermaid) or an inline `svg` (Vega's live view is an `svg`, never an `img`).
  It copies the diagram `div`'s `data-okf-width` onto `drawn`, then calls `applyFigureSizes`. It
  runs after each draw, because `contentPatch.ts` calls `applyFigureSizes` once per content patch,
  before any drawing exists. A kind with its own page module calls the same function with its own
  drawn element after it draws (`diagram-align` wires it).

`applyFigureSizes` (`src/page/modules/figureSizes.ts`) selects `img[data-okf-width]` and takes
`image.parentElement` as the figure that floats; a drawn element sits in `figure > a > div > img`
(or `> svg`), so it would never float. It also selects `.myst-diagram svg[data-okf-width]`, and the
figure becomes `parentElement` when it is a `FIGURE` (today's case, unchanged), else
`closest("figure.myst-diagram-figure")`. With `:align: left` or `right` the diagram figure takes
the width, as a floating `{figure}` does, and the drawn element fills it: today's rule
`figure:is(.align-left, .align-right) > img[data-okf-width] { width: 100% }` (`figure.ts`) does not
reach `figure > a > div > img`, so `diagramStyles.ts` adds
`figure.myst-diagram-figure:is(.align-left, .align-right) .myst-diagram :is(img, svg)[data-okf-width]`
with `width: 100%` and `height: auto`.

The CSS of the generic classes goes into a new style module, for example
`src/core/preview/styles/diagramStyles.ts`, imported by `src/core/preview/previewStyles.ts` like the
other style modules; `contentBlockStyles.ts` has 762 lines of 800.

`diagramStyles.ts` also shows the source panel on error for both the inline and the file forms (in
the file form the `details` is a sibling of `a.myst-diagram-file`, not of the diagram `div`, so a
sibling selector alone misses it):

```css
#sphinx-myst-preview-content .myst-diagram:is([data-render-state="error"], [data-render-state="unavailable"]) ~ details.myst-diagram-source,
#sphinx-myst-preview-content a.myst-diagram-file:has(> .myst-diagram:is([data-render-state="error"], [data-render-state="unavailable"])) ~ details.myst-diagram-source { display: block; }
```

The visual scenario checks the panel's computed display for an Excalidraw and a draw.io file that
fail (added by the Chief of Staff after round 3, to match diagram-align's finding 5).

Generic classes replace kind lists where a new kind would otherwise be added by hand. Each of these
gains `.myst-diagram-figure` / `.myst-diagram` (the existing Mermaid, Vega and PlantUML entries stay):
`exportSnapshot.ts` `DIAGRAM_SELECTOR`, `rawCopyKinds.ts`, `codeCopy.ts`, `commentCompose.ts`,
`commentPlan.ts`, `widthMode.ts`, `findIndex.ts` `SKIPPED_SELECTOR`. The Driver searches for any
other place that lists `myst-mermaid-figure` and treats it the same way.

### Export

The HTML export copies the live page as it is shown (`takeExportSnapshot`,
`src/page/modules/exportSnapshot.ts`): it does not draw again and has no theme of its own. An
Excalidraw figure in state `rendered` is exported as its `img` with the data: SVG in the theme the
preview showed: a dark preview exports the dark drawing (the `invert` filter is in the SVG), a light
one the light drawing. The fonts are inside the SVG, so the file shows the same drawing with no
network. A figure in `error` is exported as its error box; a pending one (no state, or `pending`) is
waited for up to `EXPORT_DIAGRAM_WAIT_MS` (10 s), as DIAG-128 says, then taken as it is.

### Size limits

The same as every diagram file and include: a file is at most 5 MiB (`MAX_INCLUDED_FILE_BYTES`), under
the render's include budget (2000 expansions, 10 MiB), and the page text limit (20 MiB) bounds a
fence. No limit specific to Excalidraw. An embedded picture in a scene (`files`) counts in the file's
size.

### The interface the sister CRs plug into

| Part | What this CR provides | What draw.io adds | What `diagram-align` adds |
| --- | --- | --- | --- |
| Fence | registry `fences`; the "diagram figures" pass builds their markup | `drawio` | none new; its existing fences keep today's markup and code until it moves their kinds onto descriptors |
| Directive | registry `directives`; the diagram directive plug-in in `MYST_DIRECTIVES` (sanitizer rules only, its `render` unused); `splitDiagramDirective` (path, options, body) | `{drawio}` (Q8) | `{mermaid}`, `{uml}` / `{plantuml}` options, `{vega-lite}`, `{vega}` |
| Names mystmd defines | `MYSTMD_DIAGRAM_DIRECTIVES` (empty here), removed from mystmd's default directive list by `loadEngine` for every parse, through `withoutMystDirectives` (D8); drift test | nothing | adds `mermaid` |
| Figure pass | "diagram figures" pass after "includes" and "toctrees", before "figure captions"; one figure inside `{figure}` / `{image}`, never nested | nothing | its kinds' forms go through it once moved |
| File extensions | registry `extensions`, image-link rule | `.drawio` | `.mmd`, `.puml`, `.vl.json`, `.vg.json` |
| Plain images | `plainImageSuffixes` | `.drawio.svg`, `.drawio.png` (Q7) | none |
| Shared options | `:alt: :width: :align: :caption:`, `:label:` with alias `:name:` (mystmd rule: `:label:` wins, warning), markup of step 4 | nothing | nothing |
| Kind options (Q11) | descriptor `options`; parsed with the shared ones; `data-diagram-options`; passed to `draw` as `options`; in the cache key | its own (for example `:page:`), and how `draw` uses them | its kinds' own, if any |
| Markup per kind | descriptor `cssName` (default `id`), `sourceSummary` (default "Diagram source"), `attributes` (sanitizer rules); `node.data.diagramAttributes` merged onto the diagram `div`; generic classes always next to the kind's | nothing | the stems, summaries and attributes its kinds read today (for example `vega` for both chart kinds, "Chart source", `data-myst-chart-*`, `data-plantuml-file` / `-base`) |
| File read, redraw | `resolveDiagramFiles` (in the "includes" pass, before per-kind steps), dependencies, `data.diagramFile` and `data.diagramFilePath` on the node; PlantUML's read and `plantUmlBases` (include-fix) untouched | nothing (its own reads inside a file, if any, from `data.diagramFilePath`) | its kinds' per-kind steps read `data.diagramFilePath`: PlantUML includes (today `plantUmlBase`), chart data next to the file; when it moves the `{uml}` read, `plantUmlBases` keeps filling from `data.diagramFilePath` and the included document's path (include-fix's test 1 unchanged) |
| Refusal | `describeDiagramFileRefusal(label, …)`, the budget, fallback and empty-directive texts (table of step 3); markup `div.myst-diagram-file-error.myst-<cssName>-file-error > p.myst-diagram-file-message` plus descriptor `fileMessageClass` | label "draw.io" | Mermaid, Chart labels; PlantUML already on the texts, `fileMessageClass: "myst-plantuml-error"` |
| Click | `a.myst-diagram-file` | nothing | nothing |
| Error | runtime error display (`ownPageModule: false` kinds); `unavailable` on the `error` event of `script[<attribute>]` or at window `load` with no drawer | nothing | `ownPageModule: true` kinds keep their texts (A7) |
| Theme | runtime `dark` | its `draw` honours `dark` | engines keep their theme code |
| Sizing | `data-okf-width` copied to the drawn element, an `img` or an `svg`; `sizeDrawnDiagram(diagram, drawn)` after each draw; `applyFigureSizes` also selects `.myst-diagram svg[data-okf-width]` and floats `figure.myst-diagram-figure`; the fill rule `:is(img, svg)` in `diagramStyles.ts` | nothing | its page modules call `sizeDrawnDiagram` with their drawn element after they draw (Vega: its inline `svg`) |
| Script loading | descriptor `script`: `bundle`, `attribute`, `type` (`classic` / `module`), `markers` (any one matches, default `[data-diagram-kind="<id>"]`), `loadWhen`; absent `script` = nothing injected | a classic `drawioPreview.js` | Mermaid `module`; PlantUML `loadWhen` builtin; Vega classic; the default marker, plus today's class string for a form still on today's markup |
| Page engine | `DiagramDrawer` registration; descriptor `ownPageModule` (runtime skips `true`) | a `draw` in `drawioPreview.js`, `ownPageModule: false` | `ownPageModule: true`, keeps its page modules (A1) |
| Export | `DIAGRAM_SELECTOR` generic class; snapshot of the page as shown | nothing | nothing |

Assumptions of `diagram-align`'s spec: A1 (registry, with `ownPageModule` and `script` for engines
that keep their module), A2 (shared read, with the resolved path on the node), A3 (`<Kind> file X …`),
A4 (markup above), A5 (image link, the sentence rule of D3), A6 (click: decision D4), A7 (error
display; kinds with their own module keep theirs), A8 (shared requirements: DIAG-017 and its table
SwRS below), A9 (5 MiB and the budget), A10 (export by snapshot) hold as `diagram-align`'s revised
spec states them against this table. One rule differs from its earlier text: its decision 4 had
`:name:` win; this spec follows mystmd (`:label:` wins, with a warning, `myst-parser`
`dist/inlineAttributes.js` lines 43 to 59), and by the Chief of Staff's decision (critic-2,
finding 5) `diagram-align` follows this spec. The Driver writes the table into the PR body as the
contract.

## Excalidraw

### Engine and bundle

- Package: `@excalidraw/excalidraw` 0.18.1 (2026-04-20), MIT, the latest. Peer dependencies `react`
  and `react-dom` (17, 18 or 19). Add the three, pinned exactly, as `devDependencies` (they are
  bundled), with React 19; the lock file is updated; the security audit of `just check` passes.
- **React is needed** even though nothing is rendered: the package's `index.js` and its core chunk
  import `react`, `react/jsx-runtime` and `react-dom` at top level. React only loads; no component is
  mounted.
- **Why not `@excalidraw/utils`.** Version 0.1.9 does export `exportScene` (SVG, theme,
  `skipInliningFonts`) and needs no React. The obstacle is its build: one file,
  `dist/prod/index.js`, of 19.7 MB that inlines 231 woff2 fonts (the CJK font among them). esbuild
  cannot strip parts of a single prebuilt file, so the bundle would be about ten times the budget of
  this CR. `@excalidraw/excalidraw` ships separate chunks and font files, which the plugin below can
  stub or pick.
- **Issue #557 asks to "avoid loading full editors when only rendering is required".** How far this
  CR meets it: the editor's code (the Excalidraw package and React) is loaded, but no editor is
  mounted and no React tree is created; only `restore` and `exportToSvg` run; and the bundle loads
  only on a page with an Excalidraw figure. The locales, the Mermaid converter and the font
  subsetting are not in the bundle. The PR body says so in these terms.
- The bundle `out/bundle/excalidrawPreview.js` is built by esbuild (a new
  `excalidrawBundleOptions()` in `scripts/page-bundle.mjs`, called from `esbuild.mjs`): IIFE, minified,
  es2020, `conditions: ["production"]`, `process.env.NODE_ENV` defined as `"production"`. A small
  esbuild plugin replaces with empty modules what the export never needs and what the CSP refuses:
  - `@excalidraw/mermaid-to-excalidraw` (it would pull in Mermaid);
  - the 55 locale files (about 1.7 MB);
  - the font subsetting chunks (`subset-worker.chunk`, `subset-shared.chunk`, the emscripten
    harfbuzz/woff2 WASM chunk of about 1.8 MB): they need `new Worker` and WebAssembly, which the CSP
    forbids (`worker-src 'none'`, no `wasm-unsafe-eval`);
  - `canvas-roundrect-polyfill`.

  The Driver lists in the PR body each module stubbed and why.
- The Excalidraw descriptor: `script: { bundle: "excalidrawPreview.js", attribute:
  "data-sphinx-preview-excalidraw", type: "classic" }`, `options: []`, `ownPageModule: false`.
- Drawing (`src/page/modules/excalidrawPreview.ts`, a new marker companion
  `excalidrawBundle.markers.ts` as `plantumlBundle.markers.ts`):
  1. `JSON.parse` the source (never `eval`). The scene must be an object with an `elements` array
     and `type` either `"excalidraw"` or absent. Otherwise reject with "Not an Excalidraw scene: …".
  2. Pass it through the package's `restore` (or `restoreElements` / `restoreAppState`) so older
     scene versions draw.
  3. Keep only `files` entries whose `dataURL` is a `data:image/(png|jpeg|gif|webp|svg+xml)` URL;
     drop the others.
  4. No visible element: reject with "The Excalidraw drawing is empty."
  5. `exportToSvg({ elements, appState: { ...appState, exportBackground: false,
     exportWithDarkMode: dark, exportEmbedScene: false }, files, renderEmbeddables: false,
     skipInliningFonts: true })`. `skipInliningFonts` stops the fetch of fonts (from esm.sh or
     `EXCALIDRAW_ASSET_PATH`) and the WASM subsetting; the call then leaves an empty
     `<style class="style-fonts">`. With `exportWithDarkMode` the package sets the filter
     `invert(93%) hue-rotate(180deg)`, the dark look of excalidraw.com: this is how the drawing
     follows the theme. The background is transparent, so the page background shows.
  6. Fill the `style-fonts` element with `@font-face` rules whose `src` is
     `data:font/woff2;base64,…` for each family the scene's text elements use (by `fontFamily`), and
     serialise the SVG with `XMLSerializer`.
- **Fonts, bundled offline.** The woff2 files of `dist/prod/fonts` are bundled as base64 through an
  esbuild loader, for: Excalifont (7 files, 84 KB), Virgil (56 KB), Cascadia (68 KB), Liberation Sans
  (72 KB), Nunito (5 files, 72 KB), Lilita One (16 KB), Comic Shanns (4 files, 44 KB): about 410 KB of
  files, about 550 KB in base64. Not bundled: Xiaolai (the CJK font, 209 files, 13 MB) and Assistant
  (the editor's UI font). CJK text then falls back to the system font of the viewer (a stated limit,
  in the docs and the skill). Only the families a scene uses go into its SVG, so a drawing with one
  family carries about 60 to 120 KB of font.
- **Size.** Estimate: about 1.2 to 1.4 MB of code (Excalidraw core and React) plus about 0.55 MB of
  fonts: about 2 MB for `excalidrawPreview.js`, loaded only on a page with an Excalidraw figure. For
  comparison: `plantumlPreview.js` 3.44 MB, `vegaPreview.js` 0.89 MB, the Mermaid chunks 5.2 MB. The
  VSIX grows by about the same 2 MB (`out/bundle/**` is packaged). The Driver measures it and writes
  the figure in the PR body. `test/build/bundleSplit.test.ts` gains a budget for the new bundle at the
  measured size plus 10 %, and an assertion that the metafile holds no input from `mermaid`, the
  locales or the subset chunks.
- **Licences.** `out/bundle/excalidraw/LICENSE` (copied by `esbuild.mjs`, as for PlantUML) holds:
  Excalidraw MIT (the package tarball has no LICENSE file; the text comes from the upstream repository),
  React and React DOM MIT, and the font licences: OFL-1.1 for Excalifont, Virgil, Cascadia Code,
  Liberation Sans, Nunito and Lilita One; MIT for Comic Shanns. The Driver confirms each one upstream
  and records the sources in the PR body. If a font's licence does not allow embedding in a
  distributed extension, that font is dropped (its family falls back) and the PR body says so.
- **`just check-limits`.** Line counts only: every new file stays under 800 lines (`src`) or 1500
  (`test`), with no `@ts-ignore` or `@ts-nocheck`, and the baseline
  (`scripts/file-size-baseline.json`) does not grow. `mystNormalize.ts` (609), `mystRenderer.ts`
  (624), `contentBlockStyles.ts` (762) and `webview.ts` (364) get at most the few lines that call the
  new modules. `check-limits` has no bundle or VSIX budget: the bundle budget is the
  `bundleSplit.test.ts` one above.

### Stop and report to the Chief of Staff (before going on)

- the bundle is over 3 MB;
- any CSP violation, any network request, a `Worker` or a WebAssembly instantiation occurs while a
  scene draws;
- the fonts in the data: SVG do not apply inside the `img` in Chromium (the pixel test below fails),
  and no way within the CSP makes them apply;
- the package cannot draw without mounting React, or needs a DOM the page does not have;
- a licence does not allow distributing the bundle.

## Decisions taken without the owner (to list under "Autonomous decisions" in the PR body)

1. **D1. The directive takes a path or a body.** `{excalidraw}` with the JSON in its body works, so
   the options apply to a drawing written in the page. Both given: the body wins, as `{plantuml}`.
   Same rule as `diagram-align` decision 1.
2. **D2. The draw is an image.** The drawing is a data: SVG in an `img`, as Mermaid, so nothing in the
   scene runs in the page; text in it cannot be selected. Links set on Excalidraw elements are not
   clickable.
3. **D3. An image link inside a sentence stays a link**, with a warning diagnostic; only an image link
   alone in its paragraph, or in `{figure}` / `{image}`, is drawn. A full drawing inside a line of text
   would break the line.
4. **D4. The click.** A drawing from a file is a link to the file: reading mode, a click opens it;
   edit mode, Ctrl/Cmd+click opens it and a plain click opens the block's source editor, as every
   link and mapped block today. VS Code opens `.excalidraw` with the editor the user has set for it.
5. **D5. CJK text uses a system font** (Xiaolai is 13 MB).
6. **D6. Refusal texts** keep the PlantUML form with the kind's label (or the directive's name), all
   eight of step 3, so PlantUML's texts and DIAG-068 S4 and S5 do not change.
7. **D7. The PR does not close #557**: "Part of #557". draw.io is in the issue's criteria; the
   draw.io CR closes it.
8. **D8. The directives are not registered with the MyST parser**: the option lines are split from
   the body by one shared function, as `{uml}` is read today; the label rule is mystmd's (`:label:`
   wins over its alias `:name:`). A registered diagram directive name that mystmd already defines
   (`mermaid`, added by `diagram-align`) is removed from mystmd's default directive list for every
   parse, through the shared constant `MYSTMD_DIAGRAM_DIRECTIVES` applied once by `loadEngine`
   (the Chief of Staff's decision, critic-2 finding 3). It is removed from mystmd's
   `defaultOptions.directives`, not through `MYST_PARSE_OPTIONS`, because a parse option can only
   add directives after mystmd's own, and the first one with a name wins.

## Requirements

Rules: `requirements/guidelines/requirements.guidelines.md`, the okfreq baseline it links to, and
`requirements/guidelines/project.guidelines.md` ("During a change"). New requirements are `proposed`
(`okfreq new … --lifecycle proposed`, run as `uv run --no-sync --group requirements okfreq`). Markers
at the code point and on each test, at most 3 IDs per block, a `*.markers.ts` companion where the code
point cannot carry them. Then `just requirements-update` and a dated entry in
`requirements/tiers/log.md`.

**No approved requirement changes.** StRS DIAG-001 and DIAG-006 are `approved`: no new SwRS derives
from them and their text is not touched. If the Driver finds an approved requirement that must change,
it stops and reports it.

New StRS (scope `diagrams`):

- **StRS-MDOKFSTUDIO-DIAG-016** "A writer reads an Excalidraw drawing in the page". Main paths: S1 a
  fence, S2 a file (directive or image link), S3 a broken scene shows the message and the source.
  Constraints: nothing fetched or executed, fonts bundled, the theme followed. Depends on DIAG-129.
- **StRS-MDOKFSTUDIO-DIAG-017** "A writer shows a diagram kept in its own file". The shared model: a
  directive or an image link, the options, a refused or missing file, a changed file, a click, the
  export. Its SwRS hold a table of kinds; this CR has the Excalidraw row, `diagram-align` and draw.io add
  rows (sister A8).

New SwRS, from **DIAG-130** on (the Driver takes the next free numbers at the time):

| ID | Title (short) | Derives from |
| --- | --- | --- |
| DIAG-130 | An `excalidraw` fence or a `{excalidraw}` body is drawn as a figure | 016 |
| DIAG-131 | The Excalidraw engine draws with bundled fonts, no request, no worker, no WebAssembly | 016 |
| DIAG-132 | An Excalidraw drawing follows the preview theme and redraws on a change | 016 |
| DIAG-133 | A broken Excalidraw scene shows the message and its source (invalid JSON, not a scene, empty, engine error, engine unavailable) | 016 |
| DIAG-134 | A diagram directive with a path and an image link to a diagram file draw the file; the image-link rules (alone in a paragraph, in a sentence, plain-image suffixes). Table of kinds | 017 |
| DIAG-135 | The shared options `:alt:`, `:width:` (a floating figure takes the width), `:align:`, `:caption:`, `:label:` with alias `:name:`, and the kind's own options. Table of kinds | 017 |
| DIAG-136 | A diagram file is read under the include rules and limits, a refusal shows one text per reason (step 3 table), a changed or created file redraws. Table of kinds | 017 |
| DIAG-137 | A click on a diagram read from a file opens the file | 017 |

Changed (all `proposed`):

- **SwRS DIAG-128** (export): the description names Excalidraw; S1 gains an Excalidraw drawing
  exported as its image with its fonts inside, in the theme the preview showed.
- **SwRS DIAG-129** (script loading): the table gains `excalidrawPreview.js` and its attribute; the
  rule reads the registry (markers, script type, load condition).
- **SwRS DIAG-068**: the refusal texts come from the shared module; texts unchanged (D6).
- **StRS DIAG-015** stays as it is (charts and inline SVG); check only.
- `test/shared/e2eGroups.ts`: the scope string of the `diagrams` group names Excalidraw drawings and
  diagram files.

## Documentation and skill

- `skills/writing-for-markdown-okf-schema-studio/` in the same PR, per
  `.agents/guidelines/writing-skill-maintenance.guideline.md` (self-contained, no repository path):
  - `SKILL.md` line 43 (Diagrams row): add "`excalidraw` fence, `{excalidraw} file.excalidraw`,
    `![alt](file.excalidraw)`; options `:alt: :width: :align: :caption: :label:`". `SKILL.md` has 158
    lines and the check refuses more than 160: change rows in place.
  - The Images row (line 45): `.excalidraw.svg` / `.excalidraw.png` are plain images.
  - The Limits section: CJK text in Excalidraw uses a system font; an image link inside a sentence is
    not drawn.
  - `references/examples.md`: one fence example (a small scene) and the directive with options.
  - `test/core/render/writingSkill.test.ts`: add `excalidraw` to `FAMILIES` (CORE-073); every example
    renders without a diagnostic. An example that names a file needs the test to provide the file, or
    only the table names the file form.
- `docs/user/`: a new `excalidraw.md` (the three forms, the options, the theme, the limits, the CSP:
  nothing fetched) linked from `docs/user/README.md`.
- `CHANGELOG.md` "Unreleased": a `feat` line.
- `.agents/glossary/common.md`: "diagram kind", "diagram file", "diagram drawer".

## Acceptance criteria and how the Verifier proves them

The Verifier works at the pushed head, with commands and their output. The base is `origin/main`.

| # | Criterion | Proof |
| --- | --- | --- |
| AC1 | An `excalidraw` fence, a `{excalidraw}` body and a `{excalidraw} a.excalidraw` directive give the figure markup above | unit tests in `test/core/render/` (classes, `data-diagram-kind`, source text, `data-line` / `data-end-line`, no `data-render-state` in the host HTML, the source panel, the file in `dependencies`, `data.diagramFilePath` on the node); an `excalidraw` fence and a `{excalidraw}` body inside `{versionadded}` and inside a raw `<details>` block are drawn; `{excalidraw} a.excalidraw` there gives the fallback text |
| AC2 | `![alt](a.excalidraw)` alone in a paragraph and in `{figure}` is drawn with the link text as alt; inside a sentence it stays a link with the diagnostic; `![x](a.excalidraw.svg)` and `.excalidraw.png` render exactly as on the base. `{figure} a.excalidraw` with `:align: right`, `:caption:` and `:label:` gives one `figure` (no `figure` inside it) with `myst-diagram-figure`, `align-right`, its number, `figcaption` and `id`; `{image} a.excalidraw` gives the directive's markup; a lone image link is a diagram figure, not wrapped by "bare block images" | unit tests; the plain-image cases compared with the base output |
| AC3 | The options: alt, width (`data-okf-width` copied to the drawn element and applied), align class, caption numbered, `{ref}` and `{numref}` to the label resolve, `:name:` as alias, `:label:` wins over `:name:` with a warning, unknown option warns; `:align: right` with `:width: 40%` makes the figure float at that width and the drawn element fill it; the same for a drawn `svg`; a `{figure} a.excalidraw` with `:align: right` floats | unit tests per option; page tests: after a draw the figure with `align-right` gets `width: 40%` and its drawn `img` a computed width equal to the figure's content width; `sizeDrawnDiagram` called with an inline `svg` gives the same two results; a non-floating diagram sizes the drawn element; the existing `{figure}` sizing tests pass unchanged |
| AC4 | Refusals: absolute, URL, outside the roots, symlink escape, missing, over 5 MiB, include budget exhausted, empty directive give the texts of the step 3 table; a missing file draws once created; a changed file redraws; Restricted Mode reads only the document's folder; the refused-file paragraph is `p.myst-diagram-file-message` | unit tests (table test); the existing DIAG-068 tests pass unchanged |
| AC5 | The engine draws under the real CSP with nothing fetched: no CSP violation, no request, no `Worker`, no WebAssembly | a Chromium page test like `test/page/chartCsp.test.ts`, with the built bundle and the real CSP, listening to `securitypolicyviolation`, the request log, and `Worker` / `WebAssembly` spies |
| AC6 | The bundled font applies inside the data: SVG image | the same Chromium test draws a text element in Excalifont and in Cascadia and compares pixels with the same scene drawn with fonts removed: they differ |
| AC7 | The theme: light and dark drawings differ by the filter; a theme switch redraws; the background is transparent | page test (the `dark` flag reaches `exportToSvg`, the cache key changes); visual scenario in the `diagrams` group, cream and dark |
| AC8 | Errors: invalid JSON, not a scene, empty scene, an engine throw each show the error display (`div.myst-diagram-error`) and the source panel; `unavailable` comes from an event, deterministically: the script's `error` event, and a page `load` with no drawer registered (script absent, or loaded without registering) | page tests per case, with no timer: each `unavailable` case asserts the state right after the event is dispatched; visual screenshot of one broken scene, cream and dark |
| AC9 | The script loads only with an Excalidraw figure, including from a directive or a link only | DIAG-129 tests extended |
| AC10 | The HTML export holds the drawn SVG with its fonts and no reference outside the file, in the theme the preview showed | export test (as `test/integration/exportHtml.test.ts`) on a page with a fence and a file drawing: the `img` src is a data: SVG holding `@font-face` with data: URLs; the same page exported from a dark preview holds the dark drawing (the `invert` filter in the SVG) and from a light one the drawing without it |
| AC11 | A click on a file drawing opens the file (reading mode click; edit mode Ctrl/Cmd+click); a plain click in edit mode opens the source editor | page tests through `pageInput.ts`; a real-window scenario in the `diagrams` e2e group (heavy CI on the branch) |
| AC12 | Bundle: size within budget and written in the PR body; no Mermaid, locales or subset chunks; the LICENSE file copied | `test/build/bundleSplit.test.ts`; `ls out/bundle/excalidraw/LICENSE` |
| AC13 | No regression on Mermaid, PlantUML, Vega | every existing diagram test passes; `git diff origin/main..HEAD -- test/` shows no assertion removed or weakened |
| AC14 | The registry is the only list of kinds; a new kind needs only a descriptor, a drawer and a bundle; every descriptor field works | review of the diff; unit and page tests with fake kinds and no other change: (a) a classic kind with a fence, a directive, an extension and one declared option (with `values`) gets the figure, the refusal texts, the script injection, and its option reaches `draw` and changes the cache key (a value outside `values` warns); (b) a `module` kind with `markers` [its default, a legacy `class="myst-x-figure"`] and a `loadWhen`: when `loadWhen` refuses, no script; when it accepts, `type="module"` both for a page holding only the common markup (`class="myst-diagram-figure myst-x-figure align-center"`, no legacy string) and for a page holding only the legacy string; (c) an `ownPageModule: true` kind with `cssName`, `sourceSummary`, `attributes` and `fileMessageClass` gets the host markup with those classes, summary and attributes (a `node.data.diagramAttributes` entry with a rule kept, one without a rule or allowed prefix removed), its refusal `p` with the extra class, and its script, and the runtime leaves it alone (no queue, no `data-render-state`, no `unavailable`, no error display); (d) `withoutMystDirectives` with `["mermaid"]` removes mystmd's `{mermaid}`, and through the loader's pure part a fake kind with directive `mermaid` reads `{mermaid} a.mmd` with `:label:` as a `mystDirective` with its path and options in the main parse, in an included file and in a nested parse (inside an admonition); the drift test of `MYSTMD_DIAGRAM_DIRECTIVES` passes; (e) two fake kinds sharing one `bundle` give one script tag on a page holding both, and the registry test fails when they disagree on `attribute`, `type` or `loadWhen` |
| AC15 | Requirements | `just requirements-lint`, `just requirements-update` (no diff after it), `okfreq validate --check-links --project-root .`; no diff on the approved StRS DIAG-001 and DIAG-006 |
| AC16 | Writing skill | `writingSkill.test.ts` passes; `SKILL.md` at most 160 lines |
| AC17 | Gates | `just check` (with `check-limits`), `just preflight` (static stage on Windows), and the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`) green at the head: visual, integration, acceptance |

## Process notes

- **Early heavy CI applies**: new visual and real-window scenarios.
- **Blast radius 3**: render pipeline, page runtime, webview injection, bundling and a new dependency;
  the Inspector uses Opus. Rounds: the default limit of 3.
- **Base and include-fix**: the facts are read at `860e9424`. `1-inbox/plantuml-include-from-file`
  lands on main first; the Driver bases the branch on the main that holds it and keeps
  `plantUmlBases` filled (step 2): include-fix's test 1 passes unchanged at the head.
- **Stack**: this CR is the base of `diagram-align` and of the draw.io CR. Commit the common renderer
  first, as its own commit (with the fake-kind tests of AC14), so the sister CRs can start on it before
  Excalidraw is done.
- **Issue #557**: the comment for this CR and `diagram-align` was approved by the owner and posted on
  2026-12-01 (`02-answers.md`). The Driver posts nothing on the issue; the PR says "Part of #557" (D7).

## Out of scope

- draw.io (`1-inbox/drawio-rendering`); Mermaid, PlantUML, Vega on the renderer
  (`1-inbox/align-diagram-integration`).
- Editing, collaboration, the cloud (issue #557); the editing follow-up is 2-backlog/P4/drawio-block.
- Reading the scene inside `.excalidraw.svg` / `.excalidraw.png` (Q7: plain images).
- Excalidraw libraries (`.excalidrawlib`), embeddables (iframes), element links, the CJK font.
- Options on fences.
- Registering diagram directives with the MyST parser (D8).

## Questions for the Chief of Staff

None blocking. Open points the Driver settles and reports, with the stop conditions above: the
measured bundle size, whether data: fonts apply inside the SVG image in Chromium (AC6), and each font
licence. Bundling React (about 0.2 MB, never mounted) is a consequence of the owner's Q2 choice; the
PR body says so, with how far the issue's "avoid loading full editors" is met.
