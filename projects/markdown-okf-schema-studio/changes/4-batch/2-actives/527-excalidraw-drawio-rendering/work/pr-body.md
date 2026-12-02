## Summary

A writer can now draw an Excalidraw scene straight in the preview, with nothing fetched and nothing
sent out of the page, in three ways: an `excalidraw` fence holding the scene JSON, a
`{excalidraw} a.excalidraw` directive (or a `{excalidraw}` directive with the JSON in its body), and an
image link `![alt](a.excalidraw)`. The drawing follows the preview theme and shares the options of
`{figure}`: `:alt:`, `:width:`, `:align:`, `:caption:`, `:label:` (alias `:name:`).

To get there this pull request adds one common diagram renderer (a registry of diagram kinds, one
host pipeline, one page runtime), so that the next kinds (draw.io, then Mermaid, PlantUML and Vega)
plug in with a descriptor, a drawer and a bundle and behave the same way. Excalidraw is its first
kind. The first commit is the common renderer alone, the second is Excalidraw, the third proves the broken-scene
source display and fixes the examples.

Part of #557

## Deliverables

A kind is declared once; the shared parts read the declaration:

```ts
const kind: DiagramKindDescriptor = {
  id: "excalidraw", label: "Excalidraw",
  fences: ["excalidraw"], directives: ["excalidraw"], extensions: [".excalidraw"],
  plainImageSuffixes: [".excalidraw.svg", ".excalidraw.png"],
  sourceLanguage: "json", options: [], ownPageModule: false,
  script: { bundle: "excalidrawPreview.js", attribute: "data-sphinx-preview-excalidraw", type: "classic" },
};
```

```mermaid
flowchart LR
  F[fence / directive / image link] --> P[diagram figures pass]
  K[kind descriptor] --> P
  P --> M[one figure markup]
  K --> S[script injection]
  D[drawer in the kind's bundle] --> R[page runtime: queue, cache, theme, errors, sizing]
  M --> R
```

An Excalidraw drawing is exported by the HTML export as its image, with its fonts inside, in the
theme the preview showed.

The contract the next kinds build on:

| Part | What the common renderer provides |
| --- | --- |
| Fence, directive, image link | registry `fences`, `directives`, `extensions`; the "diagram figures" pass builds one figure for every form, one figure inside `{figure}` / `{image}`, never nested |
| Plain images | `plainImageSuffixes` (`.excalidraw.svg`, `.excalidraw.png` stay plain images) |
| Options | shared `:alt: :width: :align: :caption: :label:` (alias `:name:`, `:label:` wins with a warning); a kind's own `options` reach `draw` and the cache key |
| Names mystmd defines | `MYSTMD_DIAGRAM_DIRECTIVES`, removed from mystmd's directive list once by the engine loader |
| File read, redraw | `resolveDiagramFiles` (include rules, 5 MiB, include budget), dependencies for redraw, `data.diagramFile` / `data.diagramFilePath` |
| Refusal | one text per reason with the kind's label, `div.myst-diagram-file-error > p.myst-diagram-file-message` |
| Click | `a.myst-diagram-file` opens the file |
| Error | runtime error display; `unavailable` from the script's `error` event or at window `load` with no drawer |
| Theme, sizing | runtime `dark`; `data-okf-width` copied to the drawn `img` or `svg` by `sizeDrawnDiagram` |
| Script loading | descriptor `script` (`bundle`, `attribute`, `type`, `markers`, `loadWhen`), one tag per shared bundle |
| Kinds with their own page module | `ownPageModule: true`: the runtime skips them; the host pipeline still applies |

How far the request to "avoid loading full editors when only rendering is required" is met: the
Excalidraw package and React are loaded (the package imports them at top level), but no editor is
mounted and no React tree is created; only `restore` and `exportToSvg` run, and the bundle loads only on
a page that holds an Excalidraw figure. The Mermaid converter, the 55 locales and the font subsetting
(Worker and WebAssembly, refused by the page's content security policy) are not in the bundle.

## Changes

- `src/core/render/`: `diagramKinds.ts` (registry), `diagramDirective.ts`, `diagramFigures.ts`,
  `diagramFiles.ts`, `includeBudget.ts`, `diagramRefusal.ts`, `diagramSites.ts` (shared pipeline);
  `core/directives/diagram.ts` (sanitizer rules); `diagramStyles.ts`.
- `src/page/modules/diagramRuntime.ts` (page runtime), `src/session/webviewScripts.ts` (script
  injection from the registry); generic classes replace kind lists in export, copy, comments, width, find.
- Excalidraw: `src/page/modules/excalidrawPreview.ts` and companions, `scripts/excalidraw-bundle.mjs`
  (esbuild bundle), bundled fonts, `out/bundle/excalidraw/LICENSE`.
- Dependencies, pinned exactly (devDependencies, bundled): `@excalidraw/excalidraw` 0.18.1, `react` 19.3.1,
  `react-dom` 19.3.1.
- Bundle: `excalidrawPreview.js` is 1,653,346 bytes (the Mermaid chunks are 5.2 MB, PlantUML 3.44 MB, Vega
  0.89 MB); the VSIX grows by about 0.75 MB compressed. Stubbed as empty modules (the export never needs
  them or the CSP refuses them): `@excalidraw/mermaid-to-excalidraw`, the 55 locale files, the font
  subsetting chunks (Worker and WebAssembly), `canvas-roundrect-polyfill`, `image-blob-reduce`, `pica`.
- Fonts bundled as base64 (Excalifont, Virgil, Cascadia Code, Liberation Sans, Nunito, Lilita One: OFL-1.1;
  Comic Shanns: MIT); sources in `scripts/excalidraw-licenses.txt`. CJK text uses the viewer's system font.
- Two CSP problems of the package are neutralised while a drawing is built (a font loader that names a
  remote URL, an inline style attribute): zero violations, no request, no Worker, no WebAssembly.
- Writing skill, user guide `docs/user/excalidraw.md`, changelog, glossary; requirements StRS
  DIAG-016 / 017, SwRS DIAG-130 to 137 (proposed), DIAG-068 / 128 / 129 updated.

## Impacts

An Excalidraw drawing now shows in the preview in the three forms, light and dark, and in the HTML
export. Mermaid, PlantUML and Vega keep their own rendering; the PlantUML file read now goes through the
shared bounded read and its refusal texts through the shared module (the words are unchanged). The first
Excalidraw figure of a page loads one extra script (reloads the shell once). The feature is new, so there is no before: the
screenshots below show a scene drawn and a broken scene, in the cream and dark preview themes.

| Scene | Cream | Dark |
| --- | --- | --- |
| A drawn scene | ![Excalidraw scene, cream theme](./v23-excalidraw-cream-900.png) | ![Excalidraw scene, dark theme](./v24-excalidraw-dark-900.png) |
| A broken scene | ![Broken Excalidraw scene, cream theme](./v25-excalidraw-broken-cream-900.png) | ![Broken Excalidraw scene, dark theme](./v26-excalidraw-broken-dark-900.png) |

## Blast radius

Grade: 3. Render pipeline, page runtime, script injection, bundling and a new dependency (React and
Excalidraw, bundled and loaded only on a page with an Excalidraw figure). Rollback: revert the three
commits and the dependency change in the lock file.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
  Requirements (all `proposed`, source files / test files):
  - StRS DIAG-016 (an Excalidraw drawing in the page), DIAG-017 (a diagram kept in its own file)
  - SwRS DIAG-130 (fence and body figure): `diagramFigures.ts` / `excalidrawForms.test.ts`, visual scenarios
  - SwRS DIAG-131 (engine, bundled fonts, no request, worker or WebAssembly): `excalidrawPreview.ts`,
    `excalidrawPlatform.ts`, `excalidrawScene.ts`, `page-bundle.mjs` / `bundleSplit.test.ts`, `excalidrawCsp.test.ts`,
    `excalidrawPage.test.ts`, `excalidrawExport.test.ts`, `builtPackage.test.ts`
  - SwRS DIAG-132 (theme): `diagramRuntime.ts`, `excalidrawPreview.ts` / `excalidrawPage.test.ts`
  - SwRS DIAG-133 (broken scene): `diagramRuntime.ts`, `excalidrawScene.ts` / `excalidrawScene.test.ts`, `excalidrawPage.test.ts`
  - SwRS DIAG-134 (file forms and image links): `diagramFigures.ts` / `diagramFigures.test.ts`, `excalidrawForms.test.ts`
  - SwRS DIAG-135 (options): `diagramFigures.ts`, `diagramRuntime.ts` / `excalidrawForms.test.ts`, `diagramRuntime.test.ts`
  - SwRS DIAG-136 (read, refusals, redraw): `diagramFiles.ts`, `diagramRefusal.ts` / `excalidrawForms.test.ts`, `diagramFigures.test.ts`, `diagramFiles.test.ts`
  - SwRS DIAG-137 (click on a file drawing): `diagramFigures.ts` / `excalidrawClick.test.ts`, `diagramFileClick.test.ts`
  - changed: SwRS DIAG-128 (export), DIAG-129 (script loading), DIAG-068 (shared refusal texts)
- [x] Local gates at 7140d14: `just check` and `just preflight` pass on Windows (preflight's static stage, `ci-static`, exit 0; its visual, viewer-graph, integration, acceptance, report and gallery stages are skipped on Windows and run in CI), 5713 unit tests, log `work/preflight-7140d14.log`
- [x] Verified at 7140d14 against the change's acceptance criteria (a real-window click scenario aside, see Known gaps).
- [x] Review: approved at d5c211c; the restack move (conflict in CHANGELOG and requirements log) approved at 4de5d75, then a clean rebase to 7140d14; minors left in Known gaps
- [x] CI green at 7140d14: `gh pr checks 561` (checks, static, static-windows, visual, visual-2, viewer-graph, report); the heavy run 46762232666 (integration, acceptance, stress, gallery) passed at d5c211c and is not re-run at 7140d14

## Autonomous decisions

- The directive takes a path or a body; both given: the body is drawn.
- The drawing is an image (a data: SVG in an `img`): nothing in a scene runs in the page; text in it cannot
  be selected and links set on elements are not clickable.
- An image link inside a sentence stays a link, with a warning; only one alone in its paragraph, or in
  `{figure}` / `{image}`, is drawn.
- A drawing from a file is a link to the file: a click opens it (reading mode); in edit mode Ctrl/Cmd+click
  opens it and a plain click opens the block's source editor.
- CJK text uses a system font (the CJK font is 13 MB).
- The refusal texts keep the PlantUML form with the kind's label.
- The directives are not registered with the MyST parser; a name mystmd defines is removed from its
  default list once.

## Known gaps

- The click on a drawing is proven in headless Chromium with the real runtime; no real VS Code window scenario of the `diagrams` group ran in the heavy CI (its acceptance shard was `trust-security` only).
- Minors left by the last review: the SwRS DIAG-133 verification note names the cream broken-scene scenario but
  not its new dark twin; the platform patches of `excalidrawPlatform.ts` stay installed across the awaited build
  (not only the synchronous export); the SwRS DIAG-131 method line names `bundleSplit` and not the `builtPackage`
  test; `scripts/excalidraw-licenses.txt` lacks transitive packages (roughjs, jotai, pako, radix,
  browser-fs-access); `hrefOf` does not escape the href of an image-path link; a formatting slip at
  `test/core/render/writingSkill.test.ts:50`; a marker comment at column 0 in `src/page/modules/diagramRuntime.ts`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
