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
writes into the page. This part makes the page able to live there; the web host that does it for a
real application, and the public `createStudio` API, are part 3.

The VS Code extension does not change behaviour: the VSIX keeps the same files, the same page, the
same CSP and the same loading of each engine.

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
    it back at the next full load (VS Code keeps this state itself today).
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
- In inline mode, the page builder writes, wherever it writes a bundle URL today, an inert
  placeholder that names the asset and carries the same marker attribute as today
  (`data-sphinx-preview-mermaid`, `data-sphinx-preview-plantuml`, `data-sphinx-preview-vega`,
  `data-sphinx-preview-excalidraw`, `data-sphinx-preview-drawio`, `data-sphinx-preview-scroll-sync`
  for the runtime), for example `<script type="application/x-studio-asset" data-studio-asset="mermaid" …>`.
  Placeholders are part of the page shell, so the content-patch planner
  (`src/core/preview/contentPatch.ts`) treats a page that needs a new engine exactly as today (a
  full load), and a patch never carries one.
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

### 3. The page assets as JavaScript modules (one per engine)

A new build step (a script under `scripts/`, called from `esbuild.mjs` after the existing bundles,
writing under `out/embed/page/`, which `.vscodeignore` keeps out of the VSIX) produces ES modules
whose default export is the text to inline, one module per asset, so that a consuming build makes
each engine a separate chunk (answer embed-Q1):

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

- Plus one index module that maps each asset name to `() => import("./<asset>.js")`, so nothing is
  loaded before it is asked for and each engine is loaded only when a document needs it.
- Mermaid's split modules and the KaTeX font URLs go **from the standalone assets only**; the VSIX
  keeps `mermaidPreview.js` with `mermaid-chunks/` and `katex/fonts/` as today (the VS Code
  behaviour stays unchanged, intent "Shared by the four parts").
- The licences that `esbuild.mjs` copies next to each engine today (`katex/LICENSE`,
  `plantuml/LICENSE`, `excalidraw/LICENSE`, `drawio/LICENSE`) are copied next to the modules too,
  so part 4 can ship them.
- Packaging (ESM package, `.d.ts`, release asset) is part 4; this part only builds the modules.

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
  `CONTRIBUTING.md`, "Architecture", next to the description of `themeTokens.ts`, for part 3's API
  and an embedding application that wants to override a token.

### 5. The page and its engines in an opaque origin, under the request's CSP

- The page's own CSP in inline mode, from `src/core/security/csp.ts`: no `'self'` and no host
  source; `script-src 'nonce-…'` and `style-src 'nonce-…'` only; `font-src data:`;
  `img-src data:` and `media-src data:` plus the origins the host passes (part 3 passes the origins
  of the URLs returned by `url()`); `connect-src`, `frame-src`, `object-src`, `worker-src`,
  `base-uri`, `form-action` stay `'none'`. No `eval`, no `new Function`, no WebAssembly.
  `createContentSecurityPolicy` for VS Code is unchanged.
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
- No page code needs a worker: the MyST render worker belongs to the host side (part 1 and part 3),
  and Excalidraw's workers are already stubbed (`scripts/excalidraw-bundle.mjs`).

### 6. Requirements (okfreq)

Per `requirements/guidelines/project.guidelines.md`, "During a change":

- New draft SwRS created with `okfreq new` (never a hand-picked ID), each with scenarios, a source
  marker at the code and a test marker at each test:
  - trust-security: the standalone page loads no file by URL, runs in a sandboxed `srcdoc` frame
    under its own CSP and the host's, and accepts messages from its parent frame only (the frame
    transport). Scenarios include the refusal of a message from another sender.
  - theme-zoom: the standalone light and dark themes, and a theme change with no reload.
  - diagrams: each engine (Mermaid, KaTeX, Vega, built-in PlantUML, Excalidraw, draw.io) draws in
    the standalone page, from its own asset, and only when the document needs it; a missing asset
    shows the "renderer is not available" state.
- `@implements_req` markers move with any code this part moves (`main.ts`, `webview.ts`,
  `webviewScripts.ts`, `mathRenderer.ts`, `themeTokens.ts`, `drawioPrologue.ts`).
- The existing SwRS whose text names a URL or a bundle file the page loads are updated only if
  their VS Code behaviour text needs the inline mode added (for example
  SwRS-MDOKFSTUDIO-TRUST-007, TRUST-012, TRUST-059, DIAG-001, DIAG-129, MYST-024, THEME-016); their
  VS Code statements stay as they are.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- The StRS these SwRS derive from: see the open questions.

### 7. What does not change

- No rendered syntax changes, so the writing skill `skills/writing-for-markdown-okf-schema-studio/`
  is not touched.
- No change to `src/host-vscode/` beyond leaving the new resolver field unset, no new dependency,
  no new dependency-cruiser exception (the new code sits in `core` and `page`; `core` takes no DOM).
- The file-size ratchet holds (800 lines in `src/`, 1 500 in `test/`).

## Decisions of the grill (`02-answers.md`) and how this part applies them

1. embed-Q1, engines in v1: draw.io, Excalidraw and the built-in PlantUML are all in, each its own
   asset module, hence its own chunk in a consuming build (section 3).
2. embed-Q2, issue 413: the whole request absorbs `browser-capable-host`; the `issue:` line and the
   sample application belong to part 4. This part carries no `issue:` line; its PR body names the
   issue as context only.
3. embed-Q3, split: this is part 2, "standalone page (transport, theme, fonts, engines loaded
   without URL)", sections 1 to 5.
4. embed-Q4, `.comments.json` threads not shown: a web host matter (part 3); nothing here.
5. embed-Q5 and embed-Q9, three modes (`readonly`, `limited` = reading mode without the edit
   button, `readwrite`): the API and the page behaviour of the modes are part 3 (intent of
   `embed-host`). This part keeps the page's current read-only and editing behaviour untouched.
6. embed-Q6, browsers: the proof runs in Chromium; nothing in this part blocks Firefox or Safari,
   and nothing claims them.
7. embed-Q7, preferences in the host page's `localStorage`: part 3. The page itself writes no
   storage; the frame transport hands its saved state to the parent (section 1).
8. embed-Q8, experimental, same version, published with every release: part 4. Nothing here is
   announced as supported.
9. embed-Q10, specify for the running batch: this specification targets batch-14.

## Out of scope

- Part 1 (`embed-core`): browser build of core and session, asynchronous `SchemaFiles` and paths,
  MyST in a worker.
- Part 3 (`embed-host`): the web host and its ports, `createStudio`, `setText`, `setTheme`,
  `refresh`, `dispose`, the three modes, undo and redo, file pickers, clipboard, keys handed back,
  preferences, the origins passed to the page CSP, the iframe itself and its `srcdoc`.
- Part 4: the package, its release, the sample Vite application and the measured package size.
- For the first version (request): pasting an image, Git, PlantUML with Java, side-by-side source
  and preview, HTML export.
- Any change to the VS Code page, its CSP, its bundles or how they load.

## Evidence

No build, test or browser runs while specifying (the machine is being measured); every check below
runs during the rounds.

1. **Standalone page in a sandboxed frame** (new Chromium page test under `test/page/`, built like
   `test/page/chromiumPage.ts` and the spies of `test/page/drawioCsp.test.ts`): a parent page
   served with the request's host CSP, no CORS, holding `iframe sandbox="allow-scripts"` whose
   `srcdoc` is `assembleStandalonePage` applied to `buildPreviewWebviewHtml` in inline mode, with
   the assets read from the **built** `out/embed/page/` modules at the head under test (not copies).
   It proves: the runtime boots and sends its ready message through the envelope; a host message
   from the parent reaches the page and one dispatched by another frame does not; no request at all
   leaves the frame (Playwright request log empty, no `fetch`, XHR, worker, WebAssembly, `eval`,
   `new Function`); no CSP violation is reported (a `securitypolicyviolation` listener in the frame
   and the console); `setState` reaches the parent and the state comes back at the next load.
2. **Each engine draws in that frame**, one document per engine, in light and dark, checked in
   pixels as the existing CSP tests do: Mermaid, a KaTeX formula (glyphs from the `data:` fonts:
   the frame's `document.fonts` reports the KaTeX faces loaded), a Vega chart, a built-in PlantUML
   diagram, an Excalidraw drawing, a draw.io diagram (proved first). A document with none of them
   gets no engine element, and a document whose asset the lookup lacks shows the "renderer is not
   available" state.
3. **Theme contract**: the same frame with `light`, then a `themeChanged` to dark with no reload;
   the background and text colours read in pixels match the standalone token sets, and the forced
   cream mode still applies.
4. **Unit tests** (simulated, every pull request): `createFrameTransport` (sender filter, envelope,
   initial state, malformed state element); `main.ts` choosing the VS Code transport when
   `acquireVsCodeApi` exists; the assembler (each placeholder replaced with its nonce, unknown or
   missing asset leaves nothing, the state element added, no placeholder left); the builder in
   inline mode writes no URL (no `src=`, `href=`, `url(` with a non-`data:` value) and the inline
   CSP has no `'self'`; the drawio prologue installs the storage stand-in only when the real one
   throws. Each new test fails on the code before the change (constitution, section 3).
5. **VS Code unchanged**: the existing page, CSP, bundle and VSIX tests pass with no assertion
   changed (`test/page/runtimeBundle.test.ts`, `drawioCsp.test.ts`, `excalidrawCsp.test.ts`,
   `chartCsp.test.ts`, `test/build/bundleSplit.test.ts`, the security tests on the VSIX), and a test
   proves the VS Code resolver's page HTML has no placeholder and is identical with and without
   this change for a document using every engine.
6. **Chromium cannot silently skip**: the new Chromium tests join the `test:breakout` list of
   `package.json`, so the `visual` job runs them with `STUDIO_REQUIRE_CHROMIUM=1`; they live under
   `test/page/` and the new code under `src/core/`, `src/page/`, `src/session/`, so
   `scripts/visual-scope-paths.txt` already covers them. A change to `scripts/` only (the new build
   step) is covered because `esbuild.mjs` changes too.
7. **Size**: the test of item 1 prints the size of each asset module (bytes and gzip) into its
   report, for part 4's measured package size.
8. Gates: `just check`, `just requirements-lint`, `just preflight` (on Windows the static and
   security stages, CI runs the others), CI green including the `visual` jobs.

Host matrix: the page runs in two hosts, one line each.

- VS Code webview (resolver without inline mode): same HTML, CSP, bundles and loading as `main`
  170f3d3d; proved by item 5.
- Standalone sandboxed `srcdoc` frame in Chromium (inline mode): items 1 to 3.

## Open questions for the Chief of Staff

1. **StRS of the embedding use case.** The new SwRS need a StRS to derive from. Which part creates
   the StRS "Embed the Studio in a web application" (draft, with a main path): this part, so its
   SwRS have a parent now, or part 3, with this part's SwRS attached then? And its scope token
   (trust-security or lifecycle-sync)? Its acceptance is not in real VS Code, so part 4 would add
   it to `ACCEPTANCE_OUTSIDE_VSCODE` (`scripts/check-marker-companions.mjs`) and to "Benches" of
   `requirements/guidelines/project.guidelines.md`: the owner's word is needed for that rule
   change.
2. **CHANGELOG line.** This part changes nothing a VS Code user sees and the feature is not usable
   before part 3. One `## Unreleased` line per part, or only part 4's "Experimental: embed the
   Studio in a web application" line (parts 1 to 3 then use a commit type that adds none)?
3. **Mermaid and KaTeX in the VSIX.** The intent says Mermaid's split modules and the KaTeX font
   URLs "go". This specification reads it as "go from the standalone assets" and keeps the VSIX as
   it is (VS Code unchanged, performance study running). Confirm, or should the VSIX switch to the
   single Mermaid script and `data:` fonts too (a VS Code loading change, to measure)?
4. **Saved state through the parent.** The frame transport posts the page's saved state to the
   parent and reads it back from the page at the next load. Is that the wanted split with part 3,
   or should part 3 keep no page state at all (a full load would then forget the theme-button
   mode and the scroll anchor the page keeps there today)?
