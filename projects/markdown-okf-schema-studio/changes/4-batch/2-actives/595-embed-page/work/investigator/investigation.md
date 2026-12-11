# CR-595 investigation (before round 1)

Read only. No build, test or browser ran: everything below comes from reading the sources, and
what depends on a runtime behaviour is marked "to verify".

Base: `chantier/batch-14/cr-594-...`, head 77370537 (merge-base with `origin/main` 98d3a4e9).
Part 1 added `src/host-memory/browserRenderWorker.ts`, `src/core/render/lazyModules(.browser).ts`,
`scripts/check-browser-build.mjs` (exports `browserBundleOptions()`, `buildBrowserBundles(outdir)`),
`test/page/renderWorkerInChromium.test.ts`.

## 1. Files, entry points and smallest change

### Section 1, transport
- `src/page/main.ts` (15 lines): calls `acquireVsCodeApi()` unconditionally, then
  `readBootContext`, `createVsCodeTransport`, `startPreviewRuntime`.
- `src/page/hostTransport.ts`: `HostTransport`, `TransportWindow`, `isTrustedMessageSender`
  (TRUST-059). That check is lenient (self, same origin, null source), so the frame transport needs
  its own: `source === window.parent` and parent is not the window itself.
- `src/page/bootContext.ts` and `src/core/protocol/bootContext.ts`: pattern for the state element;
  the writer must escape `<` as `serializeRuntimeContext` does.
- Change: new `src/page/frameTransport.ts`; a small testable chooser used by `main.ts`; channel and
  attribute constants in `src/core/protocol/`. Page code only posts through `host.postMessage`
  (no self-posted `message` event found in `src/page`), so the strict filter drops nothing of ours.

### Section 2, assembled from text
- `src/host-api/assetResolver.ts`: add `inlineBundles?: true`. Test fake:
  `test/shared/fakeAssets.ts`.
- `src/session/webview.ts`: `buildPreviewWebviewHtml` (preview.css `@import`, KaTeX link, runtime
  tag, CSP injection), `buildStatusWebviewHtml`. The preview.css placeholder must stay before the
  content-width rule.
- `src/session/webviewScripts.ts` `injectDiagramRenderers`;
  `src/core/render/mathRenderer.ts` `renderMathHtml` (MYST-024; the placeholder goes where the
  link goes). Bundle names and markers: `src/core/render/diagramKinds.ts` (unchanged).
- Status call sites: `pageDocument.ts:181`, `rendering.ts:511` and `sessionFactory.ts:104`.
- Change: inline branch first at each URL site; new pure assembler in `src/core/preview/`.
  `contentPatch.ts` needs no change (placeholders are shell; the state element is added after the
  builder).

### Section 3, asset modules
- New `scripts/embed-page-assets.mjs` exporting a build function, called at the end of
  `esbuild.mjs`. Inputs: `out/bundle/{preview.js,preview.css,plantumlPreview.js,vegaPreview.js,
  excalidrawPreview.js,drawioPreview.js}`, KaTeX from `node_modules`, `mermaidPreview.ts`, the
  render worker with `browserBundleOptions()`. `src/core/export/exportStyles.ts`
  (`katexExportCss`) already inlines the KaTeX fonts: reuse if it fits.
- `.packages.json` needs `metafile: true` on the existing builds of `esbuild.mjs` (and on the own
  part of `scripts/drawio-bundle.mjs`); the vendored viewer is not an npm package.
- `.vscodeignore` (`out/embed/**`), `test/security/package-contract.test.ts`
  `assertIgnoreContract`, `scripts/visual-scope-paths.txt`, `test/build/visualScope.test.ts`
  (`BUILD_CALLS_OF_ESBUILD_MJS` 10, `ENTRY_POINTS_OF` 5 and 5, covered builds).

### Section 4, theme
- `src/core/preview/themeTokens.ts` (58 names, `VSCODE_THEME_TOKEN_CSS` on `:root, body`),
  `src/page/features/themeMode.ts` `applyTheme` (only sets the html attribute today),
  `src/core/preview/styles/pageChromeStyles.ts` (forced modes), `previewStyles.ts`.
- `test/visual/themes.ts` gives only part of the 58 values; the rest (dropdown, list, scrollbar,
  toolbar, hover widget, checkbox, font size...) must come from VS Code's Light/Dark Modern.
- Change: two token sets; body class and theme kind switched on `themeChanged` in standalone mode
  only; contract in `CONTRIBUTING.md`.

### Section 5, opaque origin
- `src/core/security/csp.ts`: a standalone variant next to `createContentSecurityPolicy`
  (nonce only; font and image `data:`; the host's origins can travel in the resolver's
  `cspSource`).
- `src/page/modules/drawioPrologue.ts` (DIAG-139): storage stand-in; restored in
  `drawioPreview.ts` near line 302.
- Own page code uses no storage, fetch, worker, form or `confirm`. Excalidraw has 8
  `localStorage` uses, all in try/catch. draw.io viewer: 27 `localStorage`, 1 `indexedDB`.

### Section 6, requirements
- New SwRS with `okfreq new` under TRUST-006, TRUST-009, THEME-002, DIAG-001/006/015/016/018,
  MYST-006. Existing SwRS only where their text needs the inline mode. Dated entry in
  `requirements/tiers/log.md`, then `just requirements-update`.

## 2. Where the spec and the base differ

1. `src/session/sessionFactory.ts:104` also builds a status page
   (`buildStatusWebviewHtml(initialStatus, panel.cspSource, initialMessage)`). The spec names only
   `pageDocument.ts` and `rendering.ts`; without the flag there, the first page of a standalone
   host has the VS Code CSP.
2. "Renderer is not available" exists today only for Excalidraw and draw.io
   (`ownPageModule: false`). For Mermaid, PlantUML and Vega a missing renderer leaves the source,
   with no message. Recommendation: keep today's behaviour (the spec says "what it shows today"),
   and word the SwRS and tests that way (section 6 and Evidence 2 read as if all kinds said it).
   A missing `katex` asset leaves HTML and MathML unstyled, with no message either (to verify).
3. `assembleStandalonePage(html, nonce, assets)` has no parameter for the saved state it must
   write: add `state?`.
4. `CONTRIBUTING.md` has no `themeTokens.ts` description to sit next to; add a paragraph under
   "Architecture" (line 175).
5. `scripts/check-browser-build.mjs` and its tsconfig are already in
   `visual-scope-paths.txt`: only `embed-page-assets.mjs` to add.
6. The host matrix cites `main` 170f3d3d; compare with the branch base instead.

## 3. Risks

- Script order. VS Code engine tags are `defer` or module, so they run after `preview.js` although
  written before it. Inline scripts cannot defer: replacing in place runs the engines before the
  runtime, and a PlantUML `!include` would be refused (no listener yet). The assembler or builder
  must put engines after the runtime; test with an `!include`.
- Inline escaping (not in the spec). `viewer-static.min.js` holds `<!--` (2) and `<script` (5),
  Mermaid `<!--` (3): an unescaped asset can derail its script element. Escape `</script`, `<!--`
  and `</style`, use function replacers (`$&` occurs in minified code), test with hostile text.
- Only replace placeholders that carry the page nonce, so document content cannot forge one.
- Theme specificity: standalone sets must beat the `:root, body` mapping and lose to the forced
  modes; `color-scheme` must follow. Keep them out of `preview.css` (VS Code and export unchanged).
  The body class is part of the content-patch shell key: the first render after a theme switch
  would be a full load unless handled.
- draw.io storage (to verify in Chromium): `indexedDB` may only throw on `.open()`; and "give the
  real lookup back" brings back a throwing `localStorage` while diagrams draw, if drawing reads it.
- Opaque `srcdoc` (to verify): `href="#..."` links may resolve against the parent URL and navigate
  the frame (test TOC and anchor clicks); check that `addInitScript` spies reach the frame.
- Tests and the built modules. `just check` runs unit tests after `compile` only, so
  `out/embed/page` is absent or stale there. Recommendation: the Chromium test runs the bundle step
  in a temporary folder, as `builtPackage.test.ts` does (`src` junction, cwd = temp).
- That same temp-folder run means the new script must read `out/bundle` from the cwd, resolve npm
  files with `createRequire` (no `node_modules` there) and `scripts/` files from
  `import.meta.url`; `browserBundleOptions()` pins `absWorkingDir` to the repo root: override it.
- Values measured from what changes: `builtPackage.test.ts` requires `drawioPreview.js` to start
  with `(() => {"use strict";` (prologue edit) and stay under 10 MiB; `bundleSplit.test.ts:117`
  caps `preview.js` at 4 MiB; `visualScope.test.ts` counts (above).
- `scripts/check-unused-exports.mjs` may flag an assembler used only by tests (not read).
- Commits: no user-facing VS Code change, so `refactor:`/`build:`/`test:` as in part 1, with "No
  user-facing change"; a `feat` or `fix` needs the CHANGELOG line. PR body notes backlog 544 on the
  `package.json` test lists. CoS note O-42 (VSIX allowlist): nothing to add, `out/embed/**` does
  not ship.

## 4. Questions only the user can answer

None blocking.

## 5. Rounds

One coder round is too much: an unproved environment (opaque origin, double CSP), six areas, and
an estimated 600 to 800 lines of tests. Proposed split of the three rounds:

- Round 1: sections 1, 2, 3, 5, with the Chromium frame proof (draw.io first, then every engine),
  their unit tests, SwRS (trust-security, diagrams, myst) and the visual-scope and VSIX contract
  updates.
- Round 2: section 4 with Evidence 3, theme SwRS, `CONTRIBUTING.md`, size report, remaining SwRS
  and log.
- Round 3: kept for fixes.

The round 1 verdict should be scoped to round 1: the missing theme is not a finding there.

## 6. Evidence plan

Kind of change: a new host capability, no change of the VS Code UI.

Before (base): in a sandboxed `srcdoc` frame the page cannot boot (`acquireVsCodeApi` is
undefined, scripts by URL are refused); the new tests fail on the base (their output, from a
detached worktree).

After (pushed head):
- screenshots from the Chromium frame test: light, dark, forced cream, and each engine (no user
  name or home path in the image);
- the Playwright request log (empty) and the CSP violation list (empty), as test output;
- per asset size, bytes and gzip, `render-worker` on its own line;
- builder HTML of an all-engines fixture, base against head, nonces normalized: identical;
- VSIX file list, base against head: identical.

Technique: the Chromium tests under `test/page/`; screenshots per
`.agents/guidelines/pull-request.guidelines.md`, "Screenshots in the PR" (Verifier, into
`work/verifier/evidence/`, side branch `...-assets`). No "before" screenshot: the base renders
nothing in that frame.

Gates: `just check`, `just requirements-lint`, `just preflight` (Windows: static and security),
CI with the `visual` jobs.

| Host | Mode | What proves it |
| --- | --- | --- |
| VS Code webview | no inline mode, `createVsCodeTransport` | same HTML, CSP, bundles, loading: HTML and VSIX comparisons; `runtimeBundle`, `drawioCsp`, `excalidrawCsp`, `chartCsp`, `bundleSplit`, `builtPackage`, `package-contract` tests |
| Standalone sandboxed `srcdoc` frame, parent over http with the host CSP | inline mode, `createFrameTransport` | Evidence 1 to 3 of the spec, plus the unit tests of Evidence 4 |

Cannot be shown: a real embedding application (parts 3 and 4), Firefox and Safari, a real VS Code
window locally (the real-window jobs run in CI only).
