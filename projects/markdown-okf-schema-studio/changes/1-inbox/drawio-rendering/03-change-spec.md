# draw.io diagrams drawn natively in the preview, on the common diagram renderer

Short name: `drawio`. Issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557 (shared
with CR-527 `diagrams-native` and CR-528 `diagram-align`). Decisions: the owner's answers in CR-527's
`02-answers.md` (Q3, Q4, Q5, Q6, Q7, Q8, Q11) and this CR's `02-answers.md` (first page by default,
`:page:` by name or 1-based number). Destination: batch-11.

**Ordered after CR-527.** This CR is written on top of CR-527's spec
(`4-batch/2-actives/527-excalidraw-drawio-rendering/03-change-spec.md`, called "the base spec" below)
and of its branch `chantier/batch-11/cr-527-a-common-diagram-renderer-and-excalidraw`: commit
`1d051819` holds the common renderer (`src/core/render/diagramKinds.ts`, `diagramFigures.ts`,
`diagramFiles.ts`, `diagramRefusal.ts`, `diagramDirective.ts`, `src/page/modules/diagramRuntime.ts`,
`src/session/webviewScripts.ts`); Excalidraw (round 3) is in progress in its worktree and adds the
Excalidraw descriptor and the proposed requirements StRS DIAG-016, DIAG-017 and SwRS DIAG-130 to
DIAG-137. The Driver bases this CR's branch on CR-527's head (stack) or on `origin/main` once CR-527
is merged, and never changes the common renderer's contract: a draw.io need the renderer does not
meet is reported, not patched in silently (see "Stop conditions").

## Goal

A writer shows a draw.io diagram in the preview in three ways, with nothing fetched and nothing sent
out of the page:

- a `drawio` fence holding the draw.io XML (Q5);
- a `{drawio} a.drawio` directive naming a file, or a `{drawio}` directive with the XML in its body
  (Q6, Q8);
- an image link `![alt](a.drawio)` alone in its paragraph, or as the picture of `{figure}` / `{image}`
  (Q6).

A file with several pages shows its first page; the `{drawio}` directive's `:page:` option picks
another one, by name or by 1-based number (02-answers). The drawing follows the preview theme (Q4).
`.drawio.svg` and `.drawio.png` stay plain images (Q7). Every shared behaviour of the base spec holds
unchanged: the shared options, the refusal texts, the redraw on a file change, the click on a file
drawing, the error display, the export, the size limits.

This CR completes issue #557 (the base spec's D7): its PR says "Closes #557".

## Step 0: obtaining the viewer, checked before anything else (stop condition)

The Coder does this step first, in a scratch test, before writing any other code. Each item is a
stop condition: if one fails and the fix is not inside the bundle's own code (the prologue and the
drawer below, never an edit of the vendored files), the Coder stops, the Driver stops and reports to
the Chief of Staff with the measured facts, and the owner decides (see "If step 0 fails").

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
  `XMLHttpRequest` from `https://viewer.diagrams.net/stencils`. Under the webview's
  `connect-src 'none'` that request is refused. Shapes as common as the Flowchart library's
  (`shape=mxgraph.flowchart.*`) are stencils.
- **Network defaults in the file.** Its first lines set, unless already set:
  `PROXY_URL`, `STYLE_PATH`, `SHAPES_PATH`, `STENCIL_PATH`, `DRAW_MATH_URL`, `GRAPH_IMAGE_PATH`,
  `mxImageBasePath`, `mxBasePath` (all `https://viewer.diagrams.net/…`) and `mxLoadStylesheets`
  (false). It references Google Fonts (`Editor.GOOGLE_FONTS`, the sketch font "Architects
  Daughter"), MathJax (`DRAW_MATH_URL`), a service worker registration guarded by
  `Editor.enableServiceWorker`, and ends with `Editor.initMath()` then
  `window.onDrawioViewerLoad()` if set, else `GraphViewer.processElements()`.
- **Under the page's CSP** (`src/core/security/csp.ts`: `default-src 'none'`, `script-src` and
  `style-src` with the nonce and no `unsafe-inline` / `unsafe-eval`, `img-src` with `data:`,
  `font-src` local only, `connect-src 'none'`, `worker-src 'none'`): the file has one `eval(` site
  (`mxUtils.eval`, inside a `try`), no `new Function`, no `Worker`, no `WebAssembly`; it has 22
  `setAttribute("style", …)` and 19 `createElement("style")` sites. A `style` attribute set on an
  element of the page document is refused by `style-src` without `unsafe-inline` and raises a
  `securitypolicyviolation`; a `style` element without the nonce is refused the same way. **This is
  the main risk** of the CR: whether the drawing path (a `Graph` laid out off screen, then
  `Graph.prototype.getSvg`, which builds its SVG in a separate XML document from
  `mxUtils.createXmlDocument()`) touches those sites on the page document.
- **Dark theme.** The file supports draw.io's adaptive colours: its SVG output carries
  `color-scheme: light dark` and `light-dark(…)` colours (86 occurrences of `light-dark`).

### The decision (Chief of Staff, under the owner's Q3)

- **Vendored files**, not an npm package (none exists) and not a download at build time (the build
  must work offline and reproducibly). The Coder adds `vendor/drawio/` holding, byte for byte from
  the tag `v32.7.10`: `viewer-static.min.js`, `stencils.min.js`, the repository's `LICENSE`
  (Apache-2.0), and `SOURCE.json` (`{ "repository": "jgraph/drawio", "tag": "v32.7.10", "commit":
  "<sha of the tag>", "files": { "<name>": { "path": "src/main/webapp/js/<name>", "bytes": …,
  "sha256": "…" } } }`). The Driver may take a newer tag if one is out when the Coder starts; the
  facts above are re-measured and written in the PR body.
- **Both files go into the bundle**, as draw.io's own build does by default: without
  `stencils.min.js` every stencil shape (the Flowchart library among them) would need the network.
- **The vendored files are never edited.** Everything this CR needs is done before them (a prologue)
  or after them (the drawer), in the project's own TypeScript.
- **Update path.** `scripts/update-drawio-viewer.mjs <tag>` downloads the two files and the licence
  from `https://raw.githubusercontent.com/jgraph/drawio/<tag>/…` and rewrites `SOURCE.json`; a
  `just update-drawio TAG` target calls it. Not run in CI. `esbuild.mjs` checks the sha256 of both
  files against `SOURCE.json` and fails the build on a mismatch.
- **Repository hygiene.** `.gitattributes` marks `vendor/**` `-diff linguist-vendored`; the
  formatter, the linter, `knip`, `check-limits`, the import-boundary check and the secret and
  security scans (including the job CR-529 adds, if it is merged first) skip `vendor/`, each with a
  one-line comment that names this CR's reason. The Driver lists each exclusion in the PR body.
  `vendor/` is not packaged (`.vscodeignore`); only the bundle in `out/bundle/` is.

### The checks of step 0 (all must pass)

A Chromium page test in the shape of `test/page/chartCsp.test.ts` (the real page builder, the real
CSP from `createContentSecurityPolicy`, a `securitypolicyviolation` listener, the request log,
`Worker` / `WebAssembly` / `eval` spies) loads a first cut of `drawioPreview.js` (prologue + the two
vendored files + a minimal drawer) and draws the step 0 fixture set:

| Fixture | What it holds |
| --- | --- |
| `pages.drawio` | 3 pages named `Overview`, `Flow`, `Network`; `Flow` uses Flowchart stencils (`mxgraph.flowchart.*`), `Network` uses a `mxgraph.cisco.*` and a `mxgraph.aws4.*` shape |
| `compressed.drawio` | one page stored compressed (deflate + base64, draw.io's default before v14) |
| `labels.drawio` | an HTML label (`html=1`) with bold and a line break, a sketch-style shape (`sketch=1`), a label with a Google font (`fontFamily=Lato;fontSource=https%3A%2F%2Ffonts.googleapis.com…`) |
| `math.drawio` | `math="1"` with a `$$x^2$$` label |
| `remote-image.drawio` | an `image=https://example.org/a.png` shape and an `image=data:image/png;base64,…` shape |
| `hostile.drawio` | labels `<img src=x onerror="window.__xss=1">`, `<script>window.__xss=2</script>`, `<a href="javascript:window.__xss=3">x</a>`, `<iframe src="https://example.org">` |

Pass when, for every fixture:

1. **No network, no violation:** zero `securitypolicyviolation` events, zero requests other than the
   bundle itself, no `Worker`, no `WebAssembly` instantiation, no `eval` / `Function` call that
   runs, no `script`, `link` or `style` element added to the page document, no service worker
   registered. The control of `chartCsp.test.ts` (a refused string timer is seen) runs too.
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

How the prologue and the drawer reach 1 is the Coder's choice; the expected levers, in this order:
set the globals before the vendored code (`mxLoadResources = false`, `mxLoadStylesheets = false`,
`Editor`-level switches once defined, `onDrawioViewerLoad` = a no-op so `processElements` never
scans the page, the `*_PATH` / `*_URL` globals to values that are never requested); after the
vendored code, wrap the stencil fallback loader so a name not in the bundle returns no stencil
without a request; turn off math, external fonts and link icons on the `Graph` the drawer creates;
lay the graph out in a container that is not in the page document if the viewer allows it. Each
lever used is listed in the PR body.

### If step 0 fails

The Driver stops and reports to the Chief of Staff: which check failed, the measured facts
(violations with their directive and source line, requests, size), and which levers were tried. The
options for the owner (none is taken without the owner): (a) allow `style-src-attr 'unsafe-inline'`
or a hash list in the page CSP (a TRUST requirement change, approved StRS involved); (b) drop
`stencils.min.js` and draw stencil shapes as the viewer's fallback; (c) another engine (for example
mxGraph or maxGraph with draw.io's shapes, not the official viewer); (d) postpone the CR.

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
dependencies and the click come from the base spec.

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
- Without `:page:`, the first page. A file with one page ignores nothing: `:page: 1` and its name
  both pick it.

### Bundle and build

- `out/bundle/drawioPreview.js` is built by `esbuild.mjs` (a new function next to the base spec's
  `excalidrawBundleOptions()` in `scripts/page-bundle.mjs`) as the concatenation of, in this order:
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
  `SOURCE.json`); and that `preview.js` holds none of the viewer (for example no `mxGraphModel`
  identifier), so a page without draw.io never loads it.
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
5. Decode it into a `Graph` laid out off screen (not visible, not focusable, removed in a `finally`),
   with editing, folding, link icons, tooltips and math off.
6. No visible cell rejects with `The draw.io page "<name>" is empty.`
7. Export with `Graph.prototype.getSvg` (transparent background, scale 1, a small border, no
   external fonts, no link targets), then set on the SVG root `color-scheme: light` or
   `color-scheme: dark` per `dark` (replacing draw.io's `light dark`), so the adaptive colours
   resolve to the preview's theme inside the `img`. Serialise with `XMLSerializer`.

An exception of the viewer rejects with its message. The base runtime then does the rest: the queue,
the cache, the `img` with the data: SVG, `data-render-state`, the error display ("Unable to render
draw.io diagram. Its source remains available below."), `unavailable` ("The draw.io renderer is not
available. Its source remains available below."), the sizing, the theme redraw.

### Theme (Q4)

The drawing follows the preview theme the way draw.io's own dark mode does: the default colours
(black strokes and text, white fills marked "default") switch through `light-dark()`; colours the
author set explicitly stay as set (draw.io's behaviour). The background is transparent. A theme
change redraws through the runtime (the cache key holds `dark`). **Fallback**, only if step 7's
`color-scheme` does not resolve `light-dark()` inside a data: SVG `img` in Chromium (the pixel test of
AC6 fails): the drawer asks `getSvg` for a resolved dark export if the viewer offers one, else wraps
the drawing with the base spec's Excalidraw filter `invert(93%) hue-rotate(180deg)`; the PR body says
which, as an autonomous decision.

### Limits (stated in the docs and the skill)

- Not drawn: images from a URL (only `data:` images in the file), Google or other web fonts (a
  fallback font is used), math labels (shown as their LaTeX text), stencils not in draw.io's bundled
  set, plug-ins, and relative image paths inside the file (as the base spec: paths inside a diagram
  file are not read).
- Links and tooltips set on shapes are not clickable (the base spec's D2: the drawing is an image).
- Layers show as saved in the file; there is no layer or page switcher in the preview.
- The same size limits as every diagram file (5 MiB, the include budget, the page text limit).

## Decisions taken without the owner (to list under "Autonomous decisions" in the PR body)

1. **E1. Vendored files** from the pinned `jgraph/drawio` tag, checked by sha256 at build time, with
   an update script; no npm package exists.
2. **E2. Stencils bundled** (`stencils.min.js`, +3.9 MB), as draw.io's build does by default, so the
   Flowchart, BPMN, Cisco, AWS and other stencil shapes draw offline.
3. **E3. `:page:` rule**: an exact name first, then a 1-based number; an unknown page is an error
   listing the pages.
4. **E4. Only `.drawio`** is drawn from an image link; the older `.dio` extension and `.xml` are
   not (a `.dio` link stays a plain link). Easy to add later as one descriptor entry.
5. **E5. Dark theme by `color-scheme`** on the SVG root, draw.io's own adaptive colours; the filter
   only as a fallback.
6. **E6. The PR closes #557** (the base spec's D7).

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
| A draw.io drawing follows the preview theme and redraws on a change | new StRS |
| A file with several pages shows its first page; `:page:` picks one by name or 1-based number; an unknown page is an error listing the pages | new StRS |
| A broken draw.io source shows the message and its source (invalid XML, not a draw.io file, no page, unknown page, unreadable page, empty page, engine error, engine unavailable) | new StRS |

Changed (all `proposed`, owned by the base spec; this CR adds a draw.io row or line):

- **SwRS DIAG-134** (directive with a path, image link, plain-image suffixes): the draw.io row
  (`{drawio}`, `.drawio`, `.drawio.svg` / `.drawio.png` plain).
- **SwRS DIAG-135** (shared and kind options): the draw.io row, with `:page:`.
- **SwRS DIAG-136** (file read, refusal, redraw): the label `draw.io`.
- **SwRS DIAG-137** (click): the draw.io row.
- **SwRS DIAG-128** (export): S1 gains a draw.io drawing exported as its data: SVG image in the theme
  the preview showed.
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
    clickable.
  - `references/examples.md`: a small uncompressed `drawio` fence (an `mxGraphModel` with two boxes
    and an edge) and `{drawio} file.drawio` with `:page:` and `:caption:`.
  - `test/core/render/writingSkill.test.ts`: add `drawio` to `FAMILIES` (CORE-073); every example
    renders without a diagnostic (an example that names a file gets the file from the test, or only
    the table names the file form).
- `docs/user/drawio.md` (the three forms, the options with `:page:`, the theme, the limits, nothing
  fetched), linked from `docs/user/README.md`, next to the base spec's `excalidraw.md`.
- `CHANGELOG.md` "Unreleased": a `feat` line naming the pull request.
- `CONTRIBUTING.md`: a short "Vendored code" paragraph: `vendor/drawio/`, `SOURCE.json`, `just
  update-drawio TAG`, the sha256 check, never edit the files.
- `.agents/glossary/common.md`: "vendored file", "draw.io page".

## Visual proof

A visual scenario in the `diagrams` group (as the base spec's Excalidraw scenario), cream and dark,
on a fixture document next to these files:

- `pages.drawio` (the 3-page file of step 0): `![Overview](pages.drawio)` (the first page),
  `{drawio} pages.drawio` with `:page: Flow` and `:caption:`, `{drawio} pages.drawio` with `:page: 3`
  and `:align: right` and `:width: 40%`;
- a `drawio` fence (two boxes and an edge, default colours, so the dark screenshot shows the
  adaptive colours);
- `broken.drawio` (malformed XML) through `{drawio} broken.drawio`, and `{drawio} pages.drawio` with
  `:page: Missing`: each shows the error display; the scenario asserts the computed `display` of the
  source panel is `block` for both (the base spec, line 416: "an Excalidraw and a draw.io file that
  fail").

The screenshots go into the PR body per `.agents/guidelines/pull-request.guidelines.md`.

## Acceptance criteria and how the Verifier proves them

The Verifier works at the pushed head, with commands and their output. The base is CR-527's head
(stack) or `origin/main` once CR-527 is merged.

| # | Criterion | Proof |
| --- | --- | --- |
| AC0 | Step 0 passed before any other change | the step 0 page test is in the PR (as the engine's CSP test, AC5), and the Coder's round 1 report records its first green run and the measured facts; `SOURCE.json` matches the files (`sha256sum`) |
| AC1 | A `drawio` fence, a `{drawio}` body and `{drawio} a.drawio` give the base spec's figure markup with `myst-drawio-*` classes and `data-diagram-kind="drawio"`; the file is in `dependencies` | unit tests in `test/core/render/` |
| AC2 | `![alt](a.drawio)` alone and in `{figure}` is drawn; in a sentence it stays a link with the warning; `![x](a.drawio.svg)` and `.drawio.png` render exactly as on the base; `.dio` stays a link | unit tests; plain-image cases compared with the base output |
| AC3 | `:page:` by name, by number, name before number, unknown page (message lists the pages), empty value warns; `data-diagram-options` holds it; a different page is a different cache key; fences and image links show the first page | unit tests (host) and page tests (draw) |
| AC4 | Refusals and redraw with the label `draw.io` (the base spec's step 3 table) | the base spec's table test gains a draw.io row |
| AC5 | Under the real CSP with nothing fetched: the step 0 checks 1 to 4 on the step 0 fixtures, with the final bundle | Chromium page test like `test/page/chartCsp.test.ts`, with the built bundle |
| AC6 | Theme: a default-colour diagram drawn dark and light differs in pixels inside the `img` (white text on dark, black on light); a theme switch redraws; the background is transparent | page test with a pixel comparison; the visual scenario |
| AC7 | Errors: invalid XML, wrong root, no page, unknown page, unreadable compressed page, empty page, engine throw: each shows `div.myst-diagram-error` and the source panel; `unavailable` on the script's `error` event and on `load` with no drawer | page tests per case, with no timer |
| AC8 | The script loads only with a draw.io figure, from a fence, a directive or a link | DIAG-129 tests extended |
| AC9 | The HTML export holds the drawn data: SVG with no reference outside the file, in the theme the preview showed (`color-scheme: dark` / `light` on its root) | export test as in the base spec's AC10 |
| AC10 | A click on a file drawing opens the file (reading mode click; edit mode Ctrl/Cmd+click) | the base spec's click tests gain a draw.io case; the real-window scenario of the `diagrams` group |
| AC11 | Bundle: within budget and size written in the PR body; vendored files verbatim; `preview.js` holds none of the viewer; `out/bundle/drawio/LICENSE` present; the build fails on a sha256 mismatch | `test/build/bundleSplit.test.ts`; a build test with a changed byte; `ls out/bundle/drawio/LICENSE` |
| AC12 | No regression: Excalidraw, Mermaid, PlantUML, Vega unchanged | every existing diagram test passes; `git diff <base>..HEAD -- test/` removes or weakens no assertion |
| AC13 | Requirements | `just requirements-lint`, `just requirements-update` (no diff after it), `okfreq validate --check-links --project-root .`; no diff on approved StRS |
| AC14 | Writing skill | `writingSkill.test.ts` passes; `SKILL.md` at most 160 lines |
| AC15 | Visual proof | the visual scenario above, cream and dark, in the heavy CI artefacts and in the PR body |
| AC16 | Gates | `just check` (with `check-limits`), `just preflight` (static stage on Windows), and the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`) green at the head |

## Process notes

- **Order:** after CR-527 (it needs the common renderer and the base spec's DIAG-134 to DIAG-137).
  In the stack, its branch sits on CR-527's; it rebases when CR-527 merges. It touches the same lines
  as CR-528 (`SHIPPED_DIAGRAM_KINDS`, the skill's Diagrams row, DIAG-129 and DIAG-134 to DIAG-137,
  the `diagrams` scope string): whichever lands second rebases and keeps both.
- **Step 0 first**, in round 1, before the descriptor or any requirement; a failed step 0 ends the
  round with a report, not a fix.
- **Early heavy CI applies**: new visual and real-window scenarios.
- **Blast radius 3**: about 9 MB of third-party code running in the webview, a new build input, the
  render pipeline; the Inspector uses Opus, and reads step 0's evidence and the exclusions list.
  Rounds: the default limit of 3.
- **Issue #557**: the PR closes it. The Driver posts nothing on the issue; a closing comment is
  proposed below for the owner's approval.

## Out of scope

- Editing: the inline editor, `{drawio-include}`, the SVG sidecar export on blur
  (`2-backlog/P4/drawio-block`).
- Reading the diagram inside `.drawio.svg` / `.drawio.png` (Q7: plain images).
- A page or layer switcher in the preview; links, tooltips and plug-ins of draw.io; math rendering;
  web fonts; stencils outside draw.io's bundled set; relative images inside a `.drawio` file.
- `.dio` and `.xml` image links (E4).
- Options on fences; `:page:` on `{figure}` / `{image}`.
- Any change to the common renderer's contract (the base spec), to Excalidraw, or to the CSP.

## Open points

1. **Step 0 outcome** (the stop condition): whether the drawing path raises a CSP violation through
   `setAttribute("style")` or `style` elements on the page document. Not knowable without running
   it; if it does and no lever inside the bundle avoids it, the owner chooses among options (a) to
   (d) of "If step 0 fails".
2. **Bundle size**: about 9.3 MB (VSIX about +4.2 MB), the largest on-demand bundle of the
   extension, because the official file needs `stencils.min.js` to stay offline. Taken as E2;
   the owner may prefer the smaller bundle without stencils (shapes from stencil libraries then do
   not draw).
3. **Vendored files in git** (about 9.2 MB per update of the tag) versus a pinned download at
   `just dev` time (network needed on a clean checkout). Taken: vendored (E1).
4. **`.dio`**: left out (E4); one descriptor entry adds it if wanted.
5. **Theme fallback**: if `color-scheme` does not resolve `light-dark()` in the `img`, the filter is
   used and the PR body says so (E5).
6. **CR-529's security scan** may flag the minified vendored code; the exclusion of `vendor/` from
   it is in this CR, and the Driver reports it if CR-529's job needs another form of exclusion.
7. **Closing comment on #557**, proposed for the owner's approval (the Driver posts nothing):

   > draw.io diagrams now render natively in the preview (PR #<n>): a `drawio` fence, a
   > `{drawio} file.drawio` directive (`:page:` picks a page by name or number), and an image link
   > `![alt](file.drawio)`. The official draw.io viewer (Apache 2.0) is bundled and loaded only on
   > pages with a draw.io diagram; nothing is fetched, and the drawing follows the preview theme.
   > `.drawio.svg` / `.drawio.png` stay plain images. Editing is tracked separately. With the
   > Excalidraw support of #561, this closes the issue.
