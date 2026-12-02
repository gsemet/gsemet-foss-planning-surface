# draw.io diagrams drawn natively in the preview, on the common diagram renderer

Short name: `drawio`. Issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557 (shared
with CR-527 `diagrams-native` and CR-528 `diagram-align`). Decisions: the owner's answers in CR-527's
`02-answers.md` (Q3, Q4, Q5, Q6, Q7, Q8, Q11) and this CR's `02-answers.md`, all 2026-12-01 entries:
first page by default and `:page:` by name or 1-based number; the owner's `drawio-Q1` (stencils
bundled) and `drawio-Q2` (vendored in git); the Chief of Staff's rulings (step 0 a stop, `.dio` out,
the theme route chosen in step 0, the CR-529 exclusions, the closing comment) and the theme ruling on
critic-1 finding 1 (`adaptiveColors="none"`) and on critic-2 B1 (the panel is `#ffffff`, its padding
the `getSvg` border). Revised after spec critic round 1 (`work/critic-1.md`, 8 findings, all
applied) and round 2 (`work/critic-2.md`, B1 and the minor points applied). Destination: batch-11.

**Ordered after CR-527.** This CR is written on top of CR-527's spec
(`4-batch/2-actives/527-excalidraw-drawio-rendering/03-change-spec.md`, called "the base spec" below)
and of its branch `chantier/batch-11/cr-527-a-common-diagram-renderer-and-excalidraw`: commit
`1d051819` holds the common renderer (`src/core/render/diagramKinds.ts`, `diagramFigures.ts`,
`diagramFiles.ts`, `diagramRefusal.ts`, `diagramDirective.ts`, `src/page/modules/diagramRuntime.ts`,
`src/session/webviewScripts.ts`); Excalidraw (round 3) adds the Excalidraw descriptor, the page test
`test/page/excalidrawCsp.test.ts` and the proposed requirements StRS DIAG-016, DIAG-017 and SwRS
DIAG-130 to DIAG-137. The Coder starts only after CR-527's Excalidraw round is committed; the Driver
bases this CR's branch on CR-527's head (stack) or on `origin/main` once CR-527 is merged, and never
changes the common renderer's contract: a draw.io need the renderer does not meet is reported, not
patched in silently.

**CR-529** (security scan job, ahead in batch-11, branch head `3aa38348`) adds the scans this CR's
vendored files must be excluded from (see "Security scans"). The Driver reads CR-529 on main if it is
merged, else on its branch.

## Goal

A writer shows a draw.io diagram in the preview in three ways, with nothing fetched and nothing sent
out of the page:

- a `drawio` fence holding the draw.io XML (Q5);
- a `{drawio} a.drawio` directive naming a file, or a `{drawio}` directive with the XML in its body
  (Q6, Q8);
- an image link `![alt](a.drawio)` alone in its paragraph, or as the picture of `{figure}` / `{image}`
  (Q6).

A file with several pages shows its first page; the `{drawio}` directive's `:page:` option picks
another one, by name or by 1-based number. The drawing follows the preview theme (Q4, see "Theme").
`.drawio.svg` and `.drawio.png` stay plain images (Q7). Every shared behaviour of the base spec holds
unchanged: the shared options, the refusal texts, the redraw on a file change, the click on a file
drawing, the error display, the export, the size limits.

This CR completes issue #557 (the base spec's D7): its PR says "Closes #557".

## Step 0: the viewer, checked before anything else (stop condition)

The Coder does this step first, in round 1, before the descriptor or any requirement. If one check
fails and the fix is not inside the bundle's own code (the prologue and the drawer below, never an
edit of the vendored files), the Coder stops, the Driver stops and reports to the Chief of Staff with
the measured facts, and the owner decides (Chief of Staff's ruling; see "If step 0 fails").

### Facts found while writing this spec (2026-12-01)

- **No npm package.** The draw.io viewer is not published on npm: `drawio` on npm is an unrelated
  MIT tool (1.0.7, "Plot serial chart data…"), `@drawio/viewer`, `drawio-viewer` and `@jgraph/drawio`
  do not exist, `mxgraph` 4.2.2 is the discontinued library without draw.io's `Graph`, shapes and
  page handling, `@maxgraph/core` is a different project. The official viewer exists only as built
  files in the `jgraph/drawio` repository.
- **Source.** `jgraph/drawio`, latest release `v32.7.10` (2026-11-30), licence Apache-2.0 (GitHub
  licence API: `Apache-2.0`). Files under `src/main/webapp/js/` at that tag:
  - `viewer-static.min.js`: 5,320,668 bytes (1,206,566 gzip -9). It is `viewer.min.js` (3,799,216)
    plus `shapes-14-6-5.min.js` (1,521,144) plus a short epilogue.
  - `stencils.min.js`: 3,914,246 bytes (2,958,299 gzip -9, its stencils are already compressed):
    202 stencil sets (`basic.xml`, `flowchart.xml`, `bpmn.xml`, `aws*`, `cisco*`, `electrical/*`,
    `networks*`, `rack/*`, `gcp/*` …). It replaces `mxStencilRegistry.loadStencil` with an in-memory
    lookup and falls back to the original loader for a name it does not hold.
- **The published `viewer-static.min.js` does not embed the stencil sets.** The build recipe
  (`etc/build/build.xml`, target "viewer") concatenates `stencils.min.js` into it unless
  `stencil.sources` is set; the published file has no in-memory stencil lookup, and its
  `mxStencilRegistry.loadStencil` loads `STENCIL_PATH + "/<set>.xml"` with a synchronous
  `XMLHttpRequest` from `https://viewer.diagrams.net/stencils`, which the webview's
  `connect-src 'none'` refuses. Shapes as common as the Flowchart library's
  (`shape=mxgraph.flowchart.*`) are stencils.
- **Network defaults in the file.** Its first lines set, unless already set: `PROXY_URL`,
  `STYLE_PATH`, `SHAPES_PATH`, `STENCIL_PATH`, `DRAW_MATH_URL`, `GRAPH_IMAGE_PATH`, `mxImageBasePath`,
  `mxBasePath` (all `https://viewer.diagrams.net/…`) and `mxLoadStylesheets` (false). It references
  Google Fonts (`Editor.GOOGLE_FONTS`, the sketch font "Architects Daughter"), MathJax
  (`DRAW_MATH_URL`), a service worker registration guarded by `Editor.enableServiceWorker`, and ends
  with `Editor.initMath()` then `window.onDrawioViewerLoad()` if set, else
  `GraphViewer.processElements()`.
- **Under the page's CSP** (`src/core/security/csp.ts`: `default-src 'none'`, `script-src` and
  `style-src` with the nonce and no `unsafe-inline` / `unsafe-eval`, `img-src` with `data:`,
  `font-src` local only, `connect-src 'none'`, `worker-src 'none'`): the file has one `eval(` site
  (`mxUtils.eval`, inside a `try`), no `new Function`, no `Worker`, no `WebAssembly`; it has 22
  `setAttribute("style", …)` and 19 `createElement("style")` sites. A `style` attribute set on an
  element of the page document is refused by `style-src` without `unsafe-inline` and raises a
  `securitypolicyviolation`; a `style` element without the nonce is refused the same way. **This is
  the main risk** of the CR: whether the drawing path (a graph laid out off screen, then
  `Graph.prototype.getSvg`, which builds its SVG in a separate XML document from
  `mxUtils.createXmlDocument()`) touches those sites on the page document. The file has
  `Graph.createOffscreenGraph`, the first lever to try.
- **Dark theme (adaptive colours).** The SVG output carries `color-scheme: light dark` and
  `light-dark(…)` colours (86 occurrences of `light-dark`). The mode comes from the file's
  `adaptiveColors` attribute, else `Graph.defaultAdaptiveColors`, which is `"auto"` (`"simple"` only
  with the URL parameter `contrast=0` or the configuration `enableCssDarkMode: false`):
  - `auto` (a file without `adaptiveColors`): every colour gets a dark variant, the explicit colours
    the author set included (a computed variant);
  - `simple`: only the default colours switch (`mxSvgCanvas2D.getLightDarkColor` passes
    `"simple" == this.adaptiveColors`); explicit colours stay as set;
  - `none`: `setAdaptiveColors` sets `color-scheme: light` and nothing switches, so black strokes and
    text on a transparent background are unreadable in a dark preview.

### The decisions

- **The owner's `drawio-Q2`: vendored in git.** No npm package exists, and a download at build time
  would make the build depend on the network. The Coder adds `vendor/drawio/` holding, byte for byte
  from the tag `v32.7.10`: `viewer-static.min.js`, `stencils.min.js`, the repository's `LICENSE`
  (Apache-2.0), and `SOURCE.json` (`{ "repository": "jgraph/drawio", "tag": "v32.7.10", "commit":
  "<sha of the tag>", "files": { "<name>": { "path": "src/main/webapp/js/<name>", "bytes": …,
  "sha256": "…" } } }`). The Driver may take a newer tag if one is out when the Coder starts; the
  facts above are re-measured and written in the PR body.
- **The owner's `drawio-Q1`: stencils bundled.** Both files go into the bundle, as draw.io's own
  build does by default, so the Flowchart, BPMN, Cisco, AWS and other stencil shapes draw offline
  (about 9.3 MB, loaded only on pages with a draw.io diagram).
- **The vendored files are never edited.** Everything this CR needs is done before them (a prologue)
  or after them (the drawer), in the project's own TypeScript.
- **Bytes kept verbatim.** `.gitattributes` begins with `* text=auto eol=lf`; the CR adds
  `vendor/** -text -diff linguist-vendored`, so git never normalises the line endings of a vendored
  file and the committed bytes equal upstream's on every checkout.
- **Update path.** `scripts/update-drawio-viewer.mjs <tag>` downloads the two files and the licence
  from `https://raw.githubusercontent.com/jgraph/drawio/<tag>/…` and rewrites `SOURCE.json`; a
  `just update-drawio TAG` target calls it. Not run in CI.
- **Build check.** `esbuild.mjs` resolves `vendor/drawio/` (the files, `SOURCE.json` and the licence)
  from its own location (`new URL("vendor/drawio/", import.meta.url)`), not from the working
  directory, as CR-527 does for `scripts/excalidraw-licenses.txt`, so `test/security/builtPackage.test.ts`
  (which runs `esbuild.mjs` from a temporary folder) still builds. It checks the sha256 of both files
  against `SOURCE.json` and fails the build on a mismatch.
- **Packaging.** `vendor/` is not packaged: `.vscodeignore` gains `vendor/**` (not listed today); only the bundle in `out/bundle/` is.
- **Other tools.** None of the formatter (`just --fmt`), `check-file-sizes.mjs` (`src`, `test`),
  `tsconfig` (`src`, `test` `*.ts`), `check-unused-exports` (`.ts`, `.mjs`) or the import-boundary
  check reads `vendor/` today: no exclusion is added to them. The Coder checks every other tool the
  gates run (for example a linter or a spell check over all files) and adds an exclusion only where
  a tool reads `vendor/`, with a comment that gives the reason; the PR body lists which tools read
  it and which exclusion each got.

### Security scans (CR-529)

CR-529 has no single "exclude a folder" switch; each tool gets its own mechanism, and every entry
carries the Chief of Staff's reason **"unedited third-party files checked by sha256"**:

- **semgrep**: `.semgrepignore` gains `vendor/drawio/`, preceded by the comment line it requires
  (the file replaces semgrep's defaults on purpose, and each added pattern needs a comment saying
  why).
- **detect-secrets**: the scan runs `scan --all-files --baseline .secrets.baseline`, and
  `stencils.min.js` is mostly compressed base64 (`Base64HighEntropyString` would report hundreds of
  hits). The exclusion is an `--exclude-files '^vendor/'` filter, recorded in the baseline's
  `filters_used` (and in the `just security-scan` command line if the baseline alone does not carry
  it), never one `is_secret: false` entry per hit.
- **plugin-scanner**: `.plugin-scanner-allowed.json` takes exact `{file, rule, reason}` entries (no
  folder); a finding with no entry blocks and an entry that matches nothing fails as stale. The
  entries are the exact (file, rule) pairs the scan reports on `vendor/drawio/viewer-static.min.js`
  and `vendor/drawio/stencils.min.js`, at least `DANGEROUS_DYNAMIC_EXECUTION` on
  `viewer-static.min.js` (`mxUtils.eval`). The Driver may use a path exclusion instead if
  plugin-scanner offers one.
- **Codex plugin install**: `.codexignore` gains `vendor/`, so an install does not carry the 9 MB.

`just security-scan` (or `just ci-security`) passing at the head joins the gates (AC16). If CR-529 is
not on main when this CR starts, the Coder adds these entries in a rebase once CR-529 lands; if this
CR lands first, CR-529 adds them.

### The checks of step 0 (all must pass)

A Chromium page test modelled on CR-527's `test/page/excalidrawCsp.test.ts` (the built bundle, the
real page builder, the real CSP from `createContentSecurityPolicy`, a `securitypolicyviolation`
listener, the request log, `Worker` / `WebAssembly` / `eval` spies), with the refused-timer control of
`test/page/chartCsp.test.ts` (a string timer is refused and the detector sees it), loads a first cut
of `drawioPreview.js` (prologue + the two vendored files + a minimal drawer) and draws the step 0
fixture set:

| Fixture | What it holds |
| --- | --- |
| `pages.drawio` | 3 pages named `Overview`, `Flow`, `Network`; `Flow` uses Flowchart stencils (`mxgraph.flowchart.*`), `Network` uses a `mxgraph.cisco.*` and a `mxgraph.aws4.*` shape |
| `compressed.drawio` | one page stored compressed (deflate + base64, draw.io's default before v14) |
| `labels.drawio` | an HTML label (`html=1`) with bold and a line break, a sketch-style shape (`sketch=1`), a label with a Google font (`fontFamily=Lato;fontSource=https%3A%2F%2Ffonts.googleapis.com…`) |
| `math.drawio` | `math="1"` with a `$$x^2$$` label |
| `remote-image.drawio` | an `image=https://example.org/a.png` shape and an `image=data:image/png;base64,…` shape |
| `hostile.drawio` | labels `<img src=x onerror="window.__xss=1">`, `<script>window.__xss=2</script>`, `<a href="javascript:window.__xss=3">x</a>`, `<iframe src="https://example.org">` |
| `theme-auto.drawio`, `theme-simple.drawio`, `theme-none.drawio` | the same page (default black strokes and text, one shape with an explicit fill `#dae8fc` and stroke `#6c8ebf`), with no `adaptiveColors`, with `adaptiveColors="simple"`, with `adaptiveColors="none"` |

Pass when:

1. **No network, no violation:** zero `securitypolicyviolation` events, zero requests other than the
   bundle itself, no `Worker`, no `WebAssembly` instantiation, no `eval` / `Function` call that
   runs, no `script`, `link` or `style` element added to the page document, no service worker
   registered.
2. **A drawing:** the drawer returns a complete SVG document for each page of `pages.drawio`; the
   Flowchart, Cisco and AWS shapes are drawn from the bundled stencils (their SVG paths are not the
   fallback rectangle; compared with the same shape style with an unknown stencil name);
   `compressed.drawio` draws.
3. **Inert content:** `window.__xss` stays undefined; the returned SVG holds no `script` element, no
   `on*` attribute and no `javascript:` URL.
4. **Degraded, not failed:** the math label draws as its LaTeX text, the remote image is absent
   (no request), the Google-font label draws in a fallback font. The data: image draws.
5. **Size:** the bundle is at most 10 MB (expected about 9.3 MB).
6. **No global collision:** the names the bundle adds to `window` (listed by diffing `window` keys
   before and after the load) do not overwrite any name `preview.js` or another bundle defined
   before; the page runtime and the existing page tests run unchanged with the bundle loaded.
7. **Licences:** `LICENSE` at the tag is Apache-2.0; the Coder lists the third-party code embedded in
   the two files (at least pako, spin.js, rough.js, DOMPurify if present; found from their header
   comments and known identifiers) with each licence, and each allows redistribution in a VS Code
   extension.
8. **Theme route (pixel check):** each `theme-*` fixture is drawn dark and light, shown as a data:
   SVG `img` on the dark and the light preview background, and its pixels are compared: in the dark
   preview, the default strokes and text must be light on `auto` and `simple`; on `none` the drawing
   must show its author's colours on the `#ffffff` panel of "Theme", whose margin around the drawing
   equals the border `getSvg` added (read from the SVG: the panel `rect` covers the whole `viewBox`,
   the drawing's bounds sit that border inside it). The check is run with route A
   ("Theme") first; if route A fails it, route B. The route that passes is the one shipped, written
   in the round 1 report and the PR body. If neither passes, step 0 fails.

How the prologue and the drawer reach 1 is the Coder's choice; the expected levers, in this order:
set the globals before the vendored code (`mxLoadResources = false`, `mxLoadStylesheets = false`,
`onDrawioViewerLoad` = a no-op so `processElements` never scans the page, the `*_PATH` / `*_URL`
globals to values that are never requested); after the vendored code, `Editor`-level switches, and a
wrap of the stencil fallback loader so a name not in the bundle returns no stencil without a request;
draw through `Graph.createOffscreenGraph` first, with math, external fonts and link icons off. Each
lever used is listed in the PR body.

### If step 0 fails

The Driver stops and reports to the Chief of Staff: which check failed, the measured facts
(violations with their directive and source line, requests, size, pixels), and which levers were
tried. The options for the owner (none is taken without the owner): (a) allow
`style-src-attr 'unsafe-inline'` or a hash list in the page CSP (a TRUST requirement change, approved
StRS involved); (b) drop `stencils.min.js` and draw stencil shapes as the viewer's fallback; (c)
another engine (for example mxGraph or maxGraph with draw.io's shapes, not the official viewer); (d)
postpone the CR.

## The draw.io kind

### Descriptor (in `SHIPPED_DIAGRAM_KINDS`, `src/core/render/diagramKinds.ts`)

```ts
{
  id: "drawio",
  label: "draw.io",
  fences: ["drawio"],
  directives: ["drawio"],
  extensions: [".drawio"],
  plainImageSuffixes: [".drawio.svg", ".drawio.png"],
  sourceLanguage: "xml",
  options: [{ name: "page" }],
  script: { bundle: "drawioPreview.js", attribute: "data-sphinx-preview-drawio", type: "classic" },
  ownPageModule: false,
}
```

No `cssName`, `sourceSummary`, `attributes` or `fileMessageClass`: the generic markup of the base
spec, step 4, with `myst-drawio-*` classes, `aria-label="draw.io diagram"`, the summary "Diagram
source". `mystmd` defines no `drawio` directive: `MYSTMD_DIAGRAM_DIRECTIVES` does not change, and
its drift test keeps passing. Nothing else in the host pipeline changes: the fence, the directive
(path or body, the body wins), the image-link rules (alone in its paragraph or in `{figure}` /
`{image}`; inside a sentence it stays a link with the warning "A draw.io image link is drawn only
when it is alone in its paragraph."), the shared options, the file read, the refusal texts with the
label "draw.io" (for example "draw.io file a.drawio is larger than the 5 MiB preview limit."), the
dependencies and the click come from the base spec. A `.dio` link stays a plain link (Chief of
Staff's ruling).

### The `:page:` option

- Accepted on the `{drawio}` directive only, as any kind option of the base spec (Q11): parsed by
  `splitDiagramDirective`, written as `data-diagram-options` (`{"page":"Flow"}`), passed to `draw` as
  `options.page`, part of the cache key. An empty `:page:` warns and is ignored (the base rule for an
  option without `values`). Fences and image links take no options: they show the first page. In
  `{figure} a.drawio` the `{figure}` options are mystmd's; `:page:` is not one of them (mystmd warns,
  as for any unknown `{figure}` option). The docs and the skill say: to pick a page with a caption,
  write `{drawio} a.drawio` with `:page:` and `:caption:`.
- **Which page.** The page whose `name` attribute equals the value (exact, case-sensitive) wins.
  Else, a value of decimal digits only names the page at that 1-based position. Else, or past the
  last page, the draw rejects with `The draw.io file has no page "<value>". Its pages: <name 1>,
  <name 2>, ….` (the names in order, a page without a name shown as `Page <n>`).
- Without `:page:`, the first page. In a file with one page, `:page: 1` and the page's name both
  pick it.

### Bundle and build

- `out/bundle/drawioPreview.js` is built by `esbuild.mjs` (a new function next to the base spec's
  `excalidrawBundleOptions()`, which lives in CR-527's new `scripts/excalidraw-bundle.mjs`, wherever
  it lands; for example `scripts/drawio-bundle.mjs`) as the concatenation of, in this order:
  1. the prologue, esbuild-built from `src/page/modules/drawioPrologue.ts` (IIFE, minified, es2020):
     it only sets globals;
  2. `vendor/drawio/viewer-static.min.js`, verbatim;
  3. `vendor/drawio/stencils.min.js`, verbatim;
  4. the drawer, esbuild-built from `src/page/modules/drawioPreview.ts` (IIFE, minified, es2020): it
     reads the viewer's globals (typed by a small `drawioViewer.d.ts`), registers the drawer with
     `(globalThis.studioDiagramDrawers ??= []).push(drawer)` (the base spec's contract) and nothing
     else.

  The vendored code is not passed through esbuild: it relies on top-level declarations becoming
  globals. Each part ends with a newline and a `;` guard.
- `src/page/modules/drawioBundle.markers.ts` carries the requirement marker of the build, as
  `plantumlBundle.markers.ts` does.
- `out/bundle/drawio/LICENSE`, copied by `esbuild.mjs` as for PlantUML: the Apache-2.0 text of
  `jgraph/drawio`, then the notices of the embedded third-party code found in step 0 item 7.
- `test/build/bundleSplit.test.ts` gains: a budget for `drawioPreview.js` at the measured size plus
  10 %; an assertion that the two vendored files appear in it verbatim (their sha256 match
  `SOURCE.json`); and that `preview.js` holds no `mxStencilRegistry` (an identifier only the viewer
  has; the drawer's own code names `mxGraphModel`), so a page without draw.io never loads the viewer.
- `test/security/builtPackage.test.ts`: `LOADED_BUNDLES` gains `drawioPreview.js` and
  `drawio/LICENSE`.
- **Size consequence**, written in the PR body with measured figures: about 9.3 MB for the bundle,
  loaded only on a page with a draw.io figure (for comparison: `plantumlPreview.js` 3.44 MB, the
  Mermaid chunks 5.2 MB, Excalidraw's bundle about 2 MB); the VSIX grows by about 4.2 MB (the
  compressed size). The Driver also measures the time from the script load to the first drawing of
  `pages.drawio` in the page test and writes it in the PR body.

### Drawing (`src/page/modules/drawioPreview.ts`)

`draw(source, { dark, options })`:

1. Parse the source with `DOMParser` as `application/xml` (never `eval`). A `parsererror` rejects
   with `Not a draw.io file: <the parser's first message line>`.
2. The root is `mxfile` (pages are its `diagram` children) or `mxGraphModel` (one page, no name).
   Any other root, or an `mxfile` with no `diagram`, rejects with `Not a draw.io file: the root
   element is <name>.` / `Not a draw.io file: it has no page.`
3. Pick the page (see `:page:`).
4. Read the page: its `mxGraphModel` child, or its text decompressed with the viewer's own
   decompression (`Graph.decompress` or its equivalent). A failure rejects with
   `The draw.io page "<name>" could not be read: <message>.`
5. Decode it into a graph laid out off screen, through `Graph.createOffscreenGraph` first (else a
   container that is not visible, not focusable, removed in a `finally`), with editing, folding,
   link icons, tooltips and math off.
6. No visible cell rejects with `The draw.io page "<name>" is empty.`
7. Export with `Graph.prototype.getSvg` (scale 1, a small border, no external fonts, no link
   targets), apply the theme route of "Theme", and serialise with `XMLSerializer`.

An exception of the viewer rejects with its message. The base runtime then does the rest: the queue,
the cache, the `img` with the data: SVG, `data-render-state`, the error display ("Unable to render
draw.io diagram. Its source remains available below."), `unavailable` ("The draw.io renderer is not
available. Its source remains available below."), the sizing, the theme redraw (the cache key holds
`dark`).

### Theme (Q4, the Chief of Staff's rulings)

The drawing follows the preview theme through draw.io's own adaptive colours, as the viewer measures
them (facts above):

- **`auto`** (a file without `adaptiveColors`): in a dark preview, every colour takes the viewer's
  dark variant, the author's explicit colours included (a computed variant).
- **`simple`**: in a dark preview, only the default colours switch; explicit colours stay as set.
- **`none`** (the ruling on critic-1 finding 1): the author's colours are kept exactly. In a dark
  preview the drawing is drawn on a **light panel**: a fixed `#ffffff` (draw.io's own page colour,
  not a colour read from the theme: the page holds no light variant of a dark theme; the ruling on
  critic-2 B1), so its black lines stay readable. Its padding is the border `getSvg` adds around the
  drawing (the drawer's "small border" of drawing step 7): the panel is a `rect` filling the SVG's
  whole `viewBox`, first child of the root, behind the drawing, so the HTML export shows it too. In
  a light preview, no panel.

The background is otherwise transparent. Two routes, chosen by step 0 check 8 (the Chief of Staff's
ruling: the Coder's choice from step 0, written in the PR):

- **Route A, adaptive colours:** the drawer sets `color-scheme: dark` or `color-scheme: light` on the
  SVG root per `dark` (replacing draw.io's `light dark`; `none` stays `light`), so `light-dark()`
  resolves inside the `img` and in the export.
- **Route B, the filter inside the SVG** (CR-527's filter `invert(93%) hue-rotate(180deg)`), used when
  route A does not resolve `light-dark()` in a data: SVG `img`: for `auto` and `simple` in a dark
  preview, the drawer puts the filter on the SVG root or on a `g` wrapping the drawing, as
  Excalidraw's `exportWithDarkMode` does, never as CSS on the `img`, so the HTML export keeps the dark
  look. With route B, `simple`'s explicit colours are inverted too; the PR body says so. `none` keeps
  the `#ffffff` panel and no filter.

### Limits (stated in the docs and the skill)

- Not drawn: images from a URL (only `data:` images in the file), Google or other web fonts (a
  fallback font is used), math labels (shown as their LaTeX text), stencils not in draw.io's bundled
  set, plug-ins, and relative image paths inside the file (as the base spec: paths inside a diagram
  file are not read).
- A `background` colour the author set on the page: the Coder either drops it (a transparent
  drawing, stated as a limit) or keeps it (drawn as the SVG's background, the theme route applied
  to it); the PR body says which.
- Links and tooltips set on shapes are not clickable (the base spec's D2: the drawing is an image).
- Layers show as saved in the file; there is no layer or page switcher in the preview.
- The same size limits as every diagram file (5 MiB, the include budget, the page text limit).
- The dark look depends on the file's `adaptiveColors` (`auto`, `simple`, `none`), as "Theme" says.

## Decisions taken without the owner (to list under "Autonomous decisions" in the PR body)

1. **E1. `:page:` rule**: an exact name first, then a 1-based number; an unknown page is an error
   listing the pages (Chief of Staff, shown to the owner with no objection).
2. **E2. `.dio` stays out**: only `.drawio` is drawn from an image link; `.dio` and `.xml` links stay
   plain links (Chief of Staff's ruling).
3. **E3. The theme route** chosen by step 0 check 8, and the `#ffffff` panel for `none` (Chief of Staff's
   rulings); the PR says which route ships.
4. **E4. The page background**: kept or dropped (Coder's choice, see "Limits").
5. **E5. The PR closes #557** (the base spec's D7).

The owner's decisions `drawio-Q1` (stencils) and `drawio-Q2` (vendored) go under "Owner decisions",
not here.

## Requirements

Rules: `requirements/guidelines/requirements.guidelines.md`, the okfreq baseline it links to, and
`requirements/guidelines/project.guidelines.md` ("During a change"). New requirements are `proposed`
(`uv run --no-sync --group requirements okfreq new … --lifecycle proposed`). Markers at the code
point and on each test, at most 3 IDs per block, a `*.markers.ts` companion where the code point
cannot carry them. Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

**No approved requirement changes.** StRS DIAG-001 and DIAG-006 stay untouched; if the Driver finds
an approved requirement that must change (for example a TRUST requirement on the CSP), it stops and
reports it.

New StRS (scope `diagrams`), the next free number (expected DIAG-018, after the base spec's 016 and
017):

- **StRS "A writer reads a draw.io diagram in the page"**. Main paths: S1 a fence, S2 a file (directive
  or image link), S3 a page of a multi-page file, S4 a broken file shows the message and the source.
  Constraints: nothing fetched or executed from the file, the theme followed. Depends on DIAG-129 and
  StRS DIAG-017.

New SwRS (scope `diagrams`), from the next free number at the time (expected DIAG-138 on, after the
base spec's DIAG-130 to DIAG-137; CR-528 may take numbers first):

| Title (short) | Derives from |
| --- | --- |
| A `drawio` fence or a `{drawio}` body is drawn as a figure | new StRS |
| The draw.io engine draws with its bundled shapes and stencils, no request, no CSP violation, nothing from the file run | new StRS |
| A draw.io drawing follows the preview theme by its `adaptiveColors` (`auto`, `simple`; `none` on a `#ffffff` panel in a dark preview) and redraws on a change | new StRS |
| A file with several pages shows its first page; `:page:` picks one by name or 1-based number; an unknown page is an error listing the pages | new StRS |
| A broken draw.io source shows the message and its source (invalid XML, not a draw.io file, no page, unknown page, unreadable page, empty page, engine error, engine unavailable) | new StRS |

Changed (all `proposed`, owned by the base spec; this CR adds a draw.io row or line):

- **SwRS DIAG-134** (directive with a path, image link, plain-image suffixes): the draw.io row
  (`{drawio}`, `.drawio`, `.drawio.svg` / `.drawio.png` plain).
- **SwRS DIAG-135** (shared and kind options): the draw.io row, with `:page:`.
- **SwRS DIAG-136** (file read, refusal, redraw): the label `draw.io`.
- **SwRS DIAG-137** (click): the draw.io row.
- **SwRS DIAG-128** (export): S1 gains a draw.io drawing exported as its data: SVG image in the theme
  the preview showed (the shipped route; the `#ffffff` panel for `none` in a dark preview).
- **SwRS DIAG-129** (script loading): the table gains `drawioPreview.js` and its attribute.
- **SwRS TRUST-012** (CSP): check only; the policy does not change. If step 0 needs a change, stop.
- `test/shared/e2eGroups.ts`: the `diagrams` group's scope string names draw.io diagrams (after the
  base spec's change; rebase on whichever of CR-527 / CR-528 lands first).

## Documentation and skill

- `skills/writing-for-markdown-okf-schema-studio/` in the same PR, per
  `.agents/guidelines/writing-skill-maintenance.guideline.md` (self-contained, no repository path):
  - `SKILL.md` Diagrams row (changed in place; at most 160 lines, extra text to
    `references/examples.md`): add "`drawio` fence (XML), `{drawio} file.drawio` (`:page:` name or
    number), `![alt](file.drawio)`".
  - The Images row: `.drawio.svg` / `.drawio.png` are plain images.
  - The Limits section: draw.io draws no URL images, web fonts or math; links in a drawing are not
    clickable; a file set to `adaptiveColors="none"` shows on a `#ffffff` panel in a dark preview.
  - `references/examples.md`: a small uncompressed `drawio` fence (an `mxGraphModel` with two boxes
    and an edge) and `{drawio} file.drawio` with `:page:` and `:caption:`.
  - `test/core/render/writingSkill.test.ts`: add `drawio` to `FAMILIES` (CORE-073); every example
    renders without a diagnostic (an example that names a file gets the file from the test, or only
    the table names the file form).
- `docs/user/drawio.md` (the three forms, the options with `:page:`, the theme with `auto`, `simple`
  and `none`, the limits, nothing fetched), linked from `docs/user/README.md`, next to the base
  spec's `excalidraw.md`.
- `CHANGELOG.md` "Unreleased": a `feat` line naming the pull request.
- `CONTRIBUTING.md`: a short "Vendored code" paragraph: `vendor/drawio/`, `SOURCE.json`, `just
  update-drawio TAG`, the sha256 check, the `-text` attribute, the scan exclusions, never edit the
  files.
- `.agents/glossary/common.md`: "vendored file", "draw.io page".

## Visual proof

A visual scenario in the `diagrams` group (as the base spec's Excalidraw scenario), cream and dark,
on a fixture document next to these files:

- `pages.drawio` (the 3-page file of step 0): `![Overview](pages.drawio)` (the first page),
  `{drawio} pages.drawio` with `:page: Flow` and `:caption:`, `{drawio} pages.drawio` with `:page: 3`
  and `:align: right` and `:width: 40%`;
- a `drawio` fence (two boxes and an edge, default colours, so the dark screenshot shows the
  adaptive colours), and `theme-none.drawio` through `{drawio}` (the `#ffffff` panel in dark);
- `broken.drawio` (malformed XML) through `{drawio} broken.drawio`, and `{drawio} pages.drawio` with
  `:page: Missing`: each shows the error display; the scenario asserts the computed `display` of the
  source panel is `block` for both (the base spec: "an Excalidraw and a draw.io file that fail").

The screenshots go into the PR body per `.agents/guidelines/pull-request.guidelines.md`.

## Acceptance criteria and how the Verifier proves them

The Verifier works at the pushed head, with commands and their output. The base is CR-527's head
(stack) or `origin/main` once CR-527 is merged.

| # | Criterion | Proof |
| --- | --- | --- |
| AC0 | Step 0 passed before any other change; the vendored bytes equal upstream's | the step 0 page test is in the PR (as AC5 and AC6), and the round 1 report records its first green run, the measured facts and the route of check 8; on a fresh clone of the pushed head (`git clone` into an empty folder), `sha256sum vendor/drawio/*.js` equals `SOURCE.json` and the sha256 of the upstream raw files at the tag (downloaded again); `git check-attr text -- vendor/drawio/viewer-static.min.js` says `unset` |
| AC1 | A `drawio` fence, a `{drawio}` body and `{drawio} a.drawio` give the base spec's figure markup with `myst-drawio-*` classes and `data-diagram-kind="drawio"`; the file is in `dependencies` | unit tests in `test/core/render/` |
| AC2 | `![alt](a.drawio)` alone and in `{figure}` is drawn; in a sentence it stays a link with the warning; `![x](a.drawio.svg)` and `.drawio.png` render exactly as on the base; `.dio` stays a link | unit tests; plain-image cases compared with the base output |
| AC3 | `:page:` by name, by number, name before number, unknown page (message lists the pages), empty value warns; `data-diagram-options` holds it; a different page is a different cache key; fences and image links show the first page | unit tests (host) and page tests (draw) |
| AC4 | Refusals and redraw with the label `draw.io` (the base spec's step 3 table) | the base spec's table test gains a draw.io row |
| AC5 | Under the real CSP with nothing fetched: step 0 checks 1 to 4 on the step 0 fixtures, with the final bundle | Chromium page test modelled on `test/page/excalidrawCsp.test.ts`, with `chartCsp.test.ts`'s refused-timer control |
| AC6 | Theme: on the `theme-*` fixtures, in a dark preview the default strokes and text are light on `auto` and `simple`, and `none` keeps its colours on a `#ffffff` panel that fills the `viewBox` with the `getSvg` border as its margin around the drawing (measured from the SVG); in a light preview all three keep their light look and `none` has no panel; a theme switch redraws; on these fixtures, the drawing is transparent outside the `none` panel | page test with a pixel comparison, for the route shipped (route A: `color-scheme` on the root; route B: the filter on the root or a wrapping `g`); the visual scenario |
| AC7 | Errors: invalid XML, wrong root, no page, unknown page, unreadable compressed page, empty page, engine throw: each shows `div.myst-diagram-error` and the source panel; `unavailable` on the script's `error` event and on `load` with no drawer | page tests per case, with no timer |
| AC8 | The script loads only with a draw.io figure, from a fence, a directive or a link | DIAG-129 tests extended |
| AC9 | The HTML export holds the drawn data: SVG with no reference outside the file, in the theme the preview showed | export test as in the base spec's AC10: from a dark preview, the SVG holds the shipped route's dark marker (route A: `color-scheme: dark` on the root; route B: the filter in the SVG), and `theme-none.drawio` holds its panel `rect` with `fill="#ffffff"` covering the `viewBox`; from a light preview, neither |
| AC10 | A click on a file drawing opens the file (reading mode click; edit mode Ctrl/Cmd+click) | the base spec's click tests gain a draw.io case; the real-window scenario of the `diagrams` group |
| AC11 | Bundle: within budget and size written in the PR body; vendored files verbatim; `preview.js` holds no `mxStencilRegistry`; `out/bundle/drawio/LICENSE` present; the build fails on a sha256 mismatch; the build works from another working directory | `test/build/bundleSplit.test.ts`; a build test with a changed byte; `test/security/builtPackage.test.ts` with `drawioPreview.js` and `drawio/LICENSE` in `LOADED_BUNDLES` |
| AC12 | No regression: Excalidraw, Mermaid, PlantUML, Vega unchanged | every existing diagram test passes; `git diff <base>..HEAD -- test/` removes or weakens no assertion |
| AC13 | Requirements | `just requirements-lint`, `just requirements-update` (no diff after it), `okfreq validate --check-links --project-root .`; no diff on approved StRS |
| AC14 | Writing skill | `writingSkill.test.ts` passes; `SKILL.md` at most 160 lines |
| AC15 | Visual proof | the visual scenario above, cream and dark, in the heavy CI artefacts and in the PR body |
| AC16 | Gates | `just check` (with `check-limits`), `just security-scan` (or `just ci-security`) with the exclusions of "Security scans" and no stale entry, `just preflight` (static stage on Windows), and the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`) green at the head |

## Process notes

- **Order:** after CR-527 (it needs the common renderer, `excalidrawCsp.test.ts` as a model and the
  base spec's DIAG-134 to DIAG-137); the Coder starts once CR-527's Excalidraw round is committed. In
  the stack, its branch sits on CR-527's; it rebases when CR-527 merges. It touches the same lines as
  CR-528 (`SHIPPED_DIAGRAM_KINDS`, the skill's Diagrams row, DIAG-129 and DIAG-134 to DIAG-137, the
  `diagrams` scope string): whichever lands second rebases and keeps both.
- **CR-529:** merged on main, or read on its branch. If it is not on main when this CR starts, the
  Coder adds the "Security scans" entries in a rebase once it lands.
- **Step 0 first**, in round 1, before the descriptor or any requirement; a failed step 0 ends the
  round with a report, not a fix.
- **Early heavy CI applies**: new visual and real-window scenarios.
- **Blast radius 3**: about 9 MB of third-party code running in the webview, a new build input, the
  render pipeline, scan exclusions; the Inspector uses Opus, and reads step 0's evidence and the
  exclusions list. Rounds: the default limit of 3.
- **Issue #557**: the PR closes it. The closing comment is proposed in the PR body; the Chief of
  Staff gets the owner's approval before anything is posted, and the Driver posts nothing. Proposed
  text:

  > draw.io diagrams now render natively in the preview (PR #<n>): a `drawio` fence, a
  > `{drawio} file.drawio` directive (`:page:` picks a page by name or number), and an image link
  > `![alt](file.drawio)`. The official draw.io viewer (Apache 2.0) is bundled and loaded only on
  > pages with a draw.io diagram; nothing is fetched, and the drawing follows the preview theme.
  > `.drawio.svg` / `.drawio.png` stay plain images. Editing is tracked separately. With the
  > Excalidraw support of #561, this closes the issue.

## Out of scope

- Editing: the inline editor, `{drawio-include}`, the SVG sidecar export on blur
  (`2-backlog/P4/drawio-block`).
- Reading the diagram inside `.drawio.svg` / `.drawio.png` (Q7: plain images).
- A page or layer switcher in the preview; links, tooltips and plug-ins of draw.io; math rendering;
  web fonts; stencils outside draw.io's bundled set; relative images inside a `.drawio` file.
- `.dio` and `.xml` image links.
- Options on fences; `:page:` on `{figure}` / `{image}`.
- Any change to the common renderer's contract (the base spec), to Excalidraw, or to the CSP.

## Settled

Each point raised while writing the spec, with its source. Only step 0's outcome stays open, as the
stop condition above.

| Point | Settled as | Source |
| --- | --- | --- |
| How the viewer is obtained | vendored in git, `vendor/drawio/`, unedited, sha256 in `SOURCE.json`, `just update-drawio TAG` | owner, `drawio-Q2` |
| Stencils and size | `stencils.min.js` bundled, about 9.3 MB on demand | owner, `drawio-Q1` |
| Step 0 fails | a stop: the Driver stops, the owner chooses | Chief of Staff's ruling |
| `.dio` | out | Chief of Staff's ruling |
| Theme route | the Coder's choice from step 0 check 8, written in the PR | Chief of Staff's ruling |
| `adaptiveColors="none"` in a dark preview | the author's colours on a fixed `#ffffff` panel, padded by the `getSvg` border, export too | Chief of Staff's rulings on critic-1 finding 1 and critic-2 B1 |
| CR-529 scans | one exclusion per tool, reason "unedited third-party files checked by sha256" | Chief of Staff's ruling; critic-1 finding 3 |
| Closing comment on #557 | proposed in the PR; the Chief of Staff gets the owner's approval; the Driver posts nothing | Chief of Staff's ruling |
| Page background colour | the Coder's choice, written in the PR | critic-1 finding 8 |
