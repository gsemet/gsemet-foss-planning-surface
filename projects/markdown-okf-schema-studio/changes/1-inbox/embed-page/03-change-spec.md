# Embeddable Studio 2/4: a standalone, self-contained editor page

Part 2 of 4 of "Make the Studio embeddable in a web application" (stack order: `embed-core`,
`embed-page`, `embed-host`, `make-the-studio-embeddable-in-a-web-appl`). This part starts from the
head of `embed-core` and opens one pull request of its own.

## Goal

A web application must be able to show the Studio's editor page the way it shows any other widget:
in an `iframe sandbox="allow-scripts"` (no `allow-same-origin`), filled through `srcdoc`, with no
second page to serve and no file loaded by URL. From that opaque origin the browser refuses the
host's ES modules, `import()`, `fetch`, fonts and workers by URL, so everything the page runs or
shows (its code, its stylesheet, its fonts, each diagram engine) must arrive as text that the host
writes into the page. This part makes the page able to live there, and builds, as text modules,
every asset the page and the web host need (the MyST render worker's code included, ruling R1); the
web host that does it for a real application, and the public `createStudio` API, are part 3.

The VS Code extension does not change behaviour: the VSIX keeps the same files, the same page, the
same CSP and the same loading of each engine (ruling R8, R9).

## What changes

### 1. The page entry chooses its transport (`src/page/main.ts`, `src/page/hostTransport.ts`)

- `src/page/main.ts` no longer calls `acquireVsCodeApi()` unconditionally. When the global
  `acquireVsCodeApi` exists (a VS Code webview), it builds `createVsCodeTransport` exactly as today;
  otherwise it builds the new frame transport. One `out/bundle/preview.js` serves both, so the VS
  Code page is byte-for-byte the same runtime apart from that test.
- New `createFrameTransport(window, initialState)` in `src/page/hostTransport.ts` (or a sibling
  `src/page/frameTransport.ts` if the 800-line ratchet or clarity asks for it), implementing the
  existing `HostTransport`:
  - `postMessage(message)` posts to `window.parent` with target origin `"*"` (the page's origin is
    opaque, so it cannot name the parent's), inside an envelope
    `{ channel: "studio-page", kind: "message", payload: message }`. The payload is the unchanged
    page-to-host protocol of `src/core/protocol/pageToHost.ts`.
  - `onMessage(listener)` accepts a `message` event only when `event.source === window.parent`
    (any other window, frame, opener or self-posted event is dropped) and hands the listener
    `event.data` unchanged: the host-to-page protocol of `src/core/protocol/hostToPage.ts` is not
    wrapped.
  - `getState()` returns the state the host wrote into the page at load (see the inert element
    below), then the last value given to `setState`; `setState(state)` keeps it and posts
    `{ channel: "studio-page", kind: "state", payload: state }` to the parent, so the host can give
    it back at the next full load (VS Code keeps this state itself today). The page's saved state
    goes through the parent (ruling R9); the page itself writes no storage.
  - The initial state is read from an inert `<script type="application/json" data-studio-page-state>`
    element, read like the boot context (`src/page/bootContext.ts`): absent or malformed means
    `undefined`.
- The envelope's `channel` value and element attribute are exported constants in
  `src/core/protocol/` (next to `RUNTIME_CONTEXT_ATTRIBUTE`), so part 3's host and the page share
  them.

### 2. The page is assembled from text, not URLs

Today `buildPreviewWebviewHtml` (`src/session/webview.ts`) and `injectDiagramRenderers`
(`src/session/webviewScripts.ts`) write `<script src>`, `<script type="module" src>`, an
`@import url(preview.css)` and a KaTeX `<link href>` (`renderMathHtml`, `src/core/render/mathRenderer.ts`),
each URL coming from `AssetResolver.bundleUri` (`src/host-api/assetResolver.ts`).

- `AssetResolver` gains an optional inline mode (for example `readonly inlineBundles?: true`). The
  VS Code resolver (`src/host-vscode/vscodeHost.ts`) and every existing test resolver leave it
  unset, and the HTML they get is unchanged.
- Order of the branches: at each place the builder asks for a bundle, inline mode is tested
  **first**; only when it is unset does the builder call `bundleUri`. The existing
  `bundleUri(...) === undefined` branches (a host that serves no bundle: `webview.ts` inlines
  `PREVIEW_ACCESSIBILITY_CSS` and `PREVIEW_THEME_CSS`, skips the KaTeX stylesheet and the runtime
  script; `webviewScripts.ts` skips the engine) stay as they are, with their tests.
- In inline mode, the page builder writes, wherever it writes a bundle URL today, an inert
  placeholder that names the asset and carries the same marker attribute as today
  (`data-sphinx-preview-mermaid`, `data-sphinx-preview-plantuml`, `data-sphinx-preview-vega`,
  `data-sphinx-preview-excalidraw`, `data-sphinx-preview-drawio`, `data-sphinx-preview-scroll-sync`
  for the runtime), for example `<script type="application/x-studio-asset" data-studio-asset="mermaid" …>`.
  Placeholders are part of the page shell, so the content-patch planner
  (`src/core/preview/contentPatch.ts`) treats a page that needs a new engine exactly as today (a
  full load), and a patch never carries one.
- The status pages get the inline mode too: `buildStatusWebviewHtml` (`src/session/webview.ts`)
  takes an optional flag (from the preview's resolver, `preview.panel.assets`, at its session call
  sites `src/session/features/pageDocument.ts` and `src/session/features/rendering.ts`); with it
  set, the status page carries the standalone CSP of section 5 instead of
  `createContentSecurityPolicy(cspSource, nonce)`. The VS Code call sites in
  `src/host-vscode/activation.ts` do not pass it and get the same HTML.
- New pure assembler (in `src/core/preview/`, no DOM, no host API), for example
  `assembleStandalonePage(html, nonce, assets)`: it replaces each placeholder with the asset's text
  as an inline `<script nonce>` (classic) or `<style nonce>` element, keeping the marker attribute,
  and adds the `data-studio-page-state` element. `assets` is a lookup the host provides (part 3
  fills it from the asset modules below); an asset the lookup does not have leaves no element, and
  the page then shows what it shows today for a missing renderer ("The … renderer is not
  available. Its source remains available below.", `src/page/modules/diagramRuntime.ts`, and the
  equivalent states of the kinds with their own page module).
- Only the engines the document needs get a placeholder: the selection stays
  `diagramScripts(content, settings)` of `src/core/render/diagramKinds.ts`, unchanged.

### 3. The assets as JavaScript modules (one per asset)

A new build script, `scripts/embed-page-assets.mjs` (esbuild, called from `esbuild.mjs` after the
existing bundles), writes under `out/embed/page/` ES modules whose default export is the text to
inline, one module per asset, so that a consuming build makes each one a separate chunk (answer
embed-Q1):

| Asset | Content | Differs from the VS Code bundle by |
| --- | --- | --- |
| `runtime` | `out/bundle/preview.js` | nothing |
| `styles` | `preview.css` | nothing (inlined instead of `@import url`) |
| `katex` | `katex.min.css` with every font as a `data:` URL (woff2 only) | no font URL |
| `mermaid` | `src/page/modules/mermaidPreview.ts` as one classic script | no split modules, no `type="module"` |
| `plantuml` | `out/bundle/plantumlPreview.js` (built-in engine) | nothing |
| `vega` | `out/bundle/vegaPreview.js` | nothing |
| `excalidraw` | `out/bundle/excalidrawPreview.js` (fonts already base64) | nothing |
| `drawio` | `out/bundle/drawioPreview.js` (prologue, vendored viewer, drawer) | see section 5 |
| `render-worker` | `src/host-memory/browserRenderWorker.ts` (part 1's browser worker entry), one self-contained classic worker script | not in the VSIX (the extension keeps its Node worker `out/bundle/renderWorker.js`) |

- The `render-worker` row is ruling R1: part 1 makes that code build for the browser
  (`scripts/check-browser-build.mjs`, whose options this build reuses), this part emits its text
  module, part 3 starts it as a `blob:` worker in the application's window, part 4 only packages
  it. KaTeX and the code highlighter may sit inside this worker and load at the first
  `createStudio` (embed-Q18); the `katex` asset (styles and `data:` fonts) stays a separate, lazy
  module.
- Plus one index module, `out/embed/page/index.js`, that maps each asset name of the table, the
  `render-worker` included, to `() => import("./<asset>.js")`, so nothing is loaded before it is
  asked for and each engine is loaded only when a document needs it.
- Mermaid's split modules and the KaTeX font URLs go **from the standalone assets only**; the VSIX
  keeps `mermaidPreview.js` with `mermaid-chunks/` and `katex/fonts/` as today (ruling R9).
- Licences and bundled packages, part 4's input for its notices: next to each asset module the
  build writes `<asset>.packages.json`, the list of npm packages (name, version, licence field)
  that the module bundles, read from that module's esbuild metafile (for an asset built by
  `esbuild.mjs` today, its metafile there). The licences that `esbuild.mjs` copies next to each
  engine today (`katex/LICENSE`, `plantuml/LICENSE`, `excalidraw/LICENSE`, `drawio/LICENSE`) are
  copied next to the modules too.
- `.vscodeignore` gets the line `out/embed/**` in this part (ruling R8), so the VSIX keeps the same
  files. `assertIgnoreContract` in `test/security/package-contract.test.ts`, which reads the
  repository's `.vscodeignore` at the head under test, gains the assertion that it excludes
  `out/embed/**`; the built-package test (`test/security/builtPackage.test.ts`) keeps proving that no
  `out/` file outside `out/bundle` ships.
- Packaging (ESM package, `.d.ts`, release asset, `THIRD-PARTY-NOTICES.md`) is part 4; this part
  only builds the modules and their package lists.

### 4. A theme contract for a host that is not VS Code

The page already reads only `--studio-*` tokens (`src/core/preview/themeTokens.ts`), mapped from
`--vscode-*` by `VSCODE_THEME_TOKEN_CSS`, plus the body classes `vscode-light`, `vscode-dark`,
`vscode-high-contrast`, `vscode-high-contrast-light` (`src/core/preview/styles/chartTooltipStyles.ts`,
`codeBlockStyles.ts`, `htmlBlockStyles.ts`) and the theme kind of `themeChanged`
(`data-sphinx-preview-theme`, `src/page/features/themeMode.ts`).

- New standalone light and dark token sets in `src/core/preview/themeTokens.ts`: a value for every
  name of `THEME_TOKEN_NAMES`, so a page with no `--vscode-*` variable looks like the VS Code page
  in VS Code's default light and dark themes (the palettes the visual tests already use,
  `test/visual/themes.ts`, are the reference).
- In inline mode the page builder puts the set of the requested theme (`light` | `dark`), the
  matching body class (`vscode-light` | `vscode-dark`) and theme kind on the page; a
  `themeChanged` message (existing protocol) switches all three at run time with no reload. The
  host theme is the "current" mode of the theme button; the forced dark, white and cream modes keep
  working on top of it.
- The contract (token names, the two classes, the theme kinds) is written down in
  `CONTRIBUTING.md`, "Architecture", next to the description of `themeTokens.ts`, for part 3's
  `setTheme`.

### 5. The page and its engines in an opaque origin, under the request's CSP

- The page's own CSP in inline mode, from `src/core/security/csp.ts`: no `'self'` and no host
  source; `script-src 'nonce-…'` and `style-src 'nonce-…'` only; `font-src data:`;
  `img-src data:` and `media-src data:` plus the origins the host passes (part 3 passes the origins
  of the URLs returned by `url()`); `connect-src`, `frame-src`, `object-src`, `worker-src`,
  `base-uri`, `form-action` stay `'none'`. No `'unsafe-eval'` and no `'wasm-unsafe-eval'`, so the
  browser refuses `eval`, `new Function` and WebAssembly compilation in the page.
  `createContentSecurityPolicy` for VS Code is unchanged.
- The proof of "no eval" is that CSP at run time (Evidence 1 and 2: no violation reported while
  every engine draws), not a scan of the text: an asset module may hold the tokens `eval` or
  `Function(` in code that never runs (vendored or bundled engine code).
- An `srcdoc` frame also inherits the embedding page's policy, so the page must work under both at
  once: its own, and the request's host CSP (`script-src 'self' 'unsafe-inline'
  'wasm-unsafe-eval'`, `font-src 'self' data:`, `worker-src 'self' blob:`,
  `style-src 'self' 'unsafe-inline'`).
- An engine that expects an origin works in the opaque one. draw.io is proved first: the vendored
  viewer (`vendor/drawio/viewer-static.min.js`, never edited) reads `localStorage` (27 places) and
  `indexedDB` (1), which throw `SecurityError` in an opaque origin. The prologue
  (`src/page/modules/drawioPrologue.ts`) installs an in-memory stand-in **only when reading the real
  one throws**, so the VS Code page keeps the real storage; the drawer gives the real lookup back as
  it does for `getElementsByTagName`. Mermaid, the built-in PlantUML, Vega and Excalidraw are then
  run the same way, and get the same treatment if one of them reaches an origin-bound API.
- No code inside the page frame starts a worker, so its `worker-src 'none'` holds. The MyST render
  worker runs in the application's window, not in the frame: this part only emits its text module
  (`render-worker`, section 3, ruling R1); part 3 starts it from a `blob:` URL under the host CSP's
  `worker-src 'self' blob:`. Excalidraw's own workers are already stubbed
  (`scripts/excalidraw-bundle.mjs`).

### 6. Requirements (okfreq)

Per `requirements/guidelines/project.guidelines.md`, "During a change", and ruling R6:

- New draft SwRS created with `okfreq new` (never a hand-picked ID), each with scenarios, a source
  marker at the code and a test marker at each test, each under an **existing** StRS (ruling R6:
  part 2's SwRS take existing parents; the new StRS "Embed the Studio in a web application" is
  part 3's, embed-Q14):
  - trust-security, parent StRS-MDOKFSTUDIO-TRUST-006 (no foreign code) for the standalone page
    that loads no file by URL and runs in a sandboxed `srcdoc` frame under its own CSP and the
    host's, and StRS-MDOKFSTUDIO-TRUST-009 (what the page and the host exchange is checked) for the
    frame transport that accepts messages from its parent frame only. Scenarios include the refusal
    of a message from another sender.
  - theme-zoom, parent StRS-MDOKFSTUDIO-THEME-002: the standalone light and dark themes, and a
    theme change with no reload.
  - diagrams (and myst for KaTeX): each engine draws in the standalone page, from its own asset,
    and only when the document needs it; a missing asset shows the "renderer is not available"
    state. Parents: Mermaid StRS-MDOKFSTUDIO-DIAG-001, built-in PlantUML DIAG-006, Vega DIAG-015,
    Excalidraw DIAG-016, draw.io DIAG-018, KaTeX StRS-MDOKFSTUDIO-MYST-006.
- The acceptance of these SwRS is this part's Chromium page tests (Evidence 1 to 3); a link to the
  new StRS of part 3, if wanted, is part 3's to add.
- `@implements_req` markers move with any code this part moves (`main.ts`, `webview.ts`,
  `webviewScripts.ts`, `mathRenderer.ts`, `themeTokens.ts`, `drawioPrologue.ts`).
- The existing SwRS whose text names a URL or a bundle file the page loads are updated only if
  their VS Code behaviour text needs the inline mode added (for example
  SwRS-MDOKFSTUDIO-TRUST-007, TRUST-012, TRUST-059, DIAG-001, DIAG-129, MYST-024, THEME-016); their
  VS Code statements stay as they are.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 7. What does not change, and project rules

- No rendered syntax changes, so the writing skill `skills/writing-for-markdown-okf-schema-studio/`
  is not touched.
- No change to `src/host-vscode/` beyond leaving the new resolver field unset, no new dependency,
  no new dependency-cruiser exception (the new code sits in `core`, `page` and `session`; `core`
  takes no DOM).
- The file-size ratchet holds (800 lines in `src/`, 1 500 in `test/`).
- CHANGELOG, commit types and CI follow the project guidelines (ruling R9): a pull request with a
  `feat` or `fix` commit adds its `## Unreleased` line as `pull-request.guidelines.md`, "CHANGELOG
  line", and `release-process.guidelines.md`, step 2, say; one with no such commit adds none and
  ticks "No user-facing change". No new CI job; `ci.guidelines.md` applies to any `package.json`
  test-list change.
- Backlog item 544 (Copilot canvas) touches the same lines (`HOSTS`, the `test:unit` glob, CI):
  where this part changes one of them (the `test:breakout` list and possibly the `test:unit` glob
  of `package.json`), the PR body notes the overlap, and whichever lands second rebases (ruling
  R10).

## Decisions of the grill (`02-answers.md`) and how this part applies them

1. embed-Q1, engines in v1: draw.io, Excalidraw and the built-in PlantUML are all in, each its own
   asset module, hence its own chunk in a consuming build (section 3).
2. embed-Q2, issue 413: the whole request absorbs `browser-capable-host`; the `issue:` line and the
   sample application belong to part 4. This part carries no `issue:` line; its PR body names the
   issue as context only.
3. embed-Q3, split: this is part 2, "standalone page (transport, theme, fonts, engines loaded
   without URL)", sections 1 to 5.
4. embed-Q4, `.comments.json` threads not shown: a web host matter (part 3); nothing here.
5. embed-Q5, embed-Q9 and embed-Q17, three modes (`readonly`, `limited` = reading mode without the
   edit button, `readwrite`; the edit button absent in `limited` and `readonly`): the API and the
   page behaviour of the modes are part 3 (intent of `embed-host`, ruling R4, R5). This part keeps
   the page's current read-only and editing behaviour untouched.
6. embed-Q6, browsers: the proof runs in Chromium; nothing in this part blocks Firefox or Safari,
   and nothing claims them.
7. embed-Q7, preferences in the host page's `localStorage`: part 3. The page itself writes no
   storage; the frame transport hands its saved state to the parent (section 1, ruling R9).
8. embed-Q8, experimental, same version, published with every release: part 4. Nothing here is
   announced as supported.
9. embed-Q10, specify for the running batch: this specification targets batch-14.
10. embed-Q11 (mode change during an edit saves first), embed-Q12 (`setText` clears the history),
    embed-Q13 (one undo step per autosave), embed-Q15 (`dispose()` rejects when the page does not
    answer) and embed-Q16 (Ctrl/Cmd+S writes the open block, then hands the key back): web host
    behaviour, part 3; this part adds no page behaviour for them.
11. embed-Q14, StRS: the new StRS "Embed the Studio in a web application" is drafted by part 3 and
    proved by part 4's sample application; this part's SwRS take existing parents (section 6,
    ruling R6).
12. embed-Q18, KaTeX and the code highlighter in the render worker: allowed in v1 (section 3); the
    worker's size is reported on its own line (Evidence 7); KaTeX styles and fonts stay the lazy
    `katex` module.
13. embed-Q19, desktop application over http(s) or an equivalent scheme: the parent page of the
    Chromium tests is served over http (Evidence 1).
14. embed-Q20, package name `markdown-okf-schema-studio-embed`: part 4; nothing here is named
    after it.
15. Rulings R2, R3 (paths, schema files, browser path module) and R7 (thin entry, sizes measured,
    no maximum): parts 1, 3 and 4; this part's index module loads nothing up front, which R7's
    thin entry relies on.

## Out of scope

- Part 1 (`embed-core`): browser build of core and session, asynchronous `SchemaFiles` and paths,
  MyST able to run in a worker (the worker code and its browser build check).
- Part 3 (`embed-host`): the web host and its ports, `createStudio`, `setText`, `setTheme`,
  `refresh`, `dispose`, the three modes, undo and redo, file pickers, clipboard, keys handed back,
  preferences, the origins passed to the page CSP, the iframe itself and its `srcdoc`, the `blob:`
  worker started from the `render-worker` text, the new StRS.
- Part 4: the package, its release, `THIRD-PARTY-NOTICES.md`, `docs/embed/**` and `examples/**` in
  `.vscodeignore`, the sample Vite application and the measured package size.
- For the first version (request): pasting an image, Git, PlantUML with Java, side-by-side source
  and preview, HTML export.
- Any change to the VS Code page, its CSP, its bundles or how they load (Mermaid's split modules
  and KaTeX's font files stay in the VSIX, ruling R9).

## Evidence

No build, test or browser runs while specifying (the machine is being measured); every check below
runs during the rounds.

1. **Standalone page in a sandboxed frame** (new Chromium page test under `test/page/`, built like
   `test/page/chromiumPage.ts` and the spies of `test/page/drawioCsp.test.ts`): a parent page
   served over http (embed-Q19) with the request's host CSP, no CORS, holding
   `iframe sandbox="allow-scripts"` whose `srcdoc` is `assembleStandalonePage` applied to
   `buildPreviewWebviewHtml` in inline mode, with the assets read from the **built**
   `out/embed/page/` modules at the head under test (not copies). It proves: the runtime boots and
   sends its ready message through the envelope; a host message from the parent reaches the page
   and one dispatched by another frame does not; no request at all leaves the frame (Playwright
   request log empty: no `fetch`, XHR, worker or font by URL); no CSP violation is reported (a
   `securitypolicyviolation` listener in the frame and the console), which is the proof that no
   `eval`, `new Function` or WebAssembly compilation runs (section 5); `setState` reaches the
   parent and the state comes back at the next load. A status page built in inline mode loads in
   the same frame with no violation either.
2. **Each engine draws in that frame**, one document per engine, in light and dark, checked in
   pixels as the existing CSP tests do: Mermaid, a KaTeX formula (glyphs from the `data:` fonts:
   the frame's `document.fonts` reports the KaTeX faces loaded), a Vega chart, a built-in PlantUML
   diagram, an Excalidraw drawing, a draw.io diagram (proved first). A document with none of them
   gets no engine element, and a document whose asset the lookup lacks shows the "renderer is not
   available" state. No CSP violation in any of them.
3. **Theme contract**: the same frame with `light`, then a `themeChanged` to dark with no reload;
   the background and text colours read in pixels match the standalone token sets, and the forced
   cream mode still applies.
4. **Unit tests** (simulated, every pull request): `createFrameTransport` (sender filter, envelope,
   initial state, malformed state element); `main.ts` choosing the VS Code transport when
   `acquireVsCodeApi` exists; the assembler (each placeholder replaced with its nonce, unknown or
   missing asset leaves nothing, the state element added, no placeholder left); the builder in
   inline mode writes no URL to a bundle asset (no `src=`, `href=` or `url(` naming a file of the
   bundle; the document's own images and links stay as today), and the inline CSP has no `'self'`;
   inline mode is taken before `bundleUri`, and a resolver whose `bundleUri` returns `undefined`
   still gets today's inline-styles page; `buildStatusWebviewHtml` with the inline flag carries the
   standalone CSP and without it the same HTML as today; the `.vscodeignore` contract excludes
   `out/embed/**`; the drawio prologue installs the storage stand-in only when the real one throws.
   Each new test fails on the code before the change (constitution, section 3).
5. **VS Code unchanged**: the VS Code page HTML holds no placeholder and no page-state element, and
   the existing page HTML tests pass unchanged; so do the existing page, CSP, bundle and VSIX tests
   (`test/page/runtimeBundle.test.ts`, `drawioCsp.test.ts`, `excalidrawCsp.test.ts`,
   `chartCsp.test.ts`, `test/build/bundleSplit.test.ts`, `test/security/builtPackage.test.ts`,
   `test/security/package-contract.test.ts` apart from its added assertion).
6. **Chromium cannot silently skip, and the visual stage sees the new build**: the new Chromium
   tests join the `test:breakout` list of `package.json`, so the `visual` job runs them with
   `STUDIO_REQUIRE_CHROMIUM=1`; they live under `test/page/` and the new code under `src/core/`,
   `src/page/`, `src/session/`, which `scripts/visual-scope-paths.txt` already covers. The new
   build script `scripts/embed-page-assets.mjs` (and any build tool it imports that the list does
   not hold yet, such as part 1's `scripts/check-browser-build.mjs`) is added to
   `scripts/visual-scope-paths.txt`, and `test/build/visualScope.test.ts` is updated to know the
   new builds: the script's sources are scanned with those of `esbuild.mjs` and
   `scripts/page-bundle.mjs`, its builds are added to `COVERED_BUILDS` (a breakout scenario loads
   them), and `BUILD_CALLS_OF_ESBUILD_MJS` and `ENTRY_POINTS_OF` follow the new counts.
7. **Size**: the test of item 1 prints the size of each asset module (bytes and gzip) into its
   report, the `render-worker` on its own line (embed-Q18), for part 4's measured package size; no
   maximum is enforced (ruling R7).
8. Gates: `just check`, `just requirements-lint`, `just preflight` (on Windows the static and
   security stages, CI runs the others), CI green including the `visual` jobs.

Host matrix: the page runs in two hosts, one line each.

- VS Code webview (resolver without inline mode): same HTML, CSP, bundles and loading as `main`
  170f3d3d; proved by item 5.
- Standalone sandboxed `srcdoc` frame in Chromium, parent served over http (inline mode): items 1
  to 3.

## Open questions for the Chief of Staff

1. **"No eval" between parts 2 and 4.** This part proves "no eval" by the CSP at run time and lets
   an asset module hold the tokens `eval` or `Function(` in code that never runs (spec-critic fix
   5). Part 4's specification has a build check that "fails when the output holds ... an
   `eval`/`new Function` call". If a bundled engine (Mermaid, Vega, the vendored draw.io viewer)
   holds such a token, part 4's check fails on this part's assets. Should part 4's check become the
   same run-time CSP proof (or an allow-list of known tokens per asset)?
2. **`.vscodeignore` claimed twice.** Ruling R8 gives `out/embed/**` to this part; part 4's
   specification still writes that `.vscodeignore` "excludes `out/embed/**` and the sample
   application folder". Part 4's line should keep only its own folders (`docs/embed/**`,
   `examples/**`).
3. **`render-worker` named in part 4.** Part 4's specification says the worker's source is "a
   module of its own"; this part names it `render-worker` in `out/embed/page/index.js`. Part 3 and
   part 4 should take that name (or tell this part another) so the three specifications agree.
