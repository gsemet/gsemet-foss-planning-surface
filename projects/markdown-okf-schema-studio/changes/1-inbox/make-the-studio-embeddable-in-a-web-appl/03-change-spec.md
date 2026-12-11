# Embeddable Studio 4/4: package and sample application

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/413

## Goal

A web application (React and Vite, also shipped as an Electron app) installs the Studio from a
GitHub release, as one file, and uses it as it would any text editor: `createStudio(container,
options)`, text in, changes out. This part ships what parts 1 to 3 built: the installable package,
its release with every version of the extension, and a sample Vite application that proves the
whole request end to end in Chromium, under the desktop application's CSP and without CORS.

The VS Code extension does not change: same VSIX content, same behaviour.

Fourth and last CR of one stack, in this order: `embed-core` (core and session build for the
browser), `embed-page` (standalone page, engines without URL), `embed-host` (web host,
`createStudio`, three modes, undo and redo), then this one. It adds no behaviour to the host, the
page or the session: when the sample application shows a gap in an earlier part, the fix goes to
that part's branch (rebased), never into this one.

## Decisions it carries (02-answers.md)

- embed-Q1: draw.io, Excalidraw and the built-in PlantUML are in v1, each a separate chunk of the
  consuming application's build (as Mermaid, KaTeX and Vega).
- embed-Q2: absorbs `browser-capable-host` (issue 413); the standalone harness becomes the Vite
  sample application of this part.
- embed-Q3: four stacked CRs; this is part 4, the package on the GitHub release and the sample
  application under the CSP.
- embed-Q4: `.comments.json` threads are not shown; the sample proves that a sidecar file present
  in the in-memory files neither shows nor is written.
- embed-Q5 and embed-Q9: three modes, `readonly` (pure reading), `limited` (VS Code's reading mode
  without the edit button: checkboxes, radio buttons, comments and every other write gesture
  reading mode offers), `readwrite` (edit button enabled); the sample switches between them at run
  time.
- embed-Q6: Chromium (Electron, Chrome, Edge) is proved; Firefox and Safari are neither blocked nor
  claimed. The documentation says so in these words.
- embed-Q7: preferences survive a reload in the host page's `localStorage`, nothing asked of the
  application; the sample proves it with a reload.
- embed-Q8: experimental, published with every release, same version number as the extension; the
  API may change between releases and a break is noted in the release notes.

## What changes

### 1. The package build

- A new build script, `scripts/embed-package.mjs` (esbuild, like `esbuild.mjs` and
  `scripts/page-bundle.mjs`), with a new npm script `package:embed` and a justfile target
  `just package-embed`. It builds from the public module of `embed-host` (the file that exports
  `createStudio` and its types; that part's specification names it) into
  `out/embed/package/`, then packs it with `npm pack` into
  `out/reports/package/<embed-package-name>-<version>.tgz`.
- Format: ESM only, `"type": "module"`, one entry (`index.js`) and its `index.d.ts`. Every engine
  (Mermaid, KaTeX, Vega, built-in PlantUML, draw.io, Excalidraw) and the MyST render worker's source
  is a module of its own that the entry reaches only by a dynamic `import()` with a static relative
  specifier, so that a standard Vite build of the consuming application, with no plugin and no
  configuration, makes one chunk per engine and loads none of them before they are needed.
- Nothing runs at import time: importing the entry creates no iframe, no worker, no listener and
  loads no other module; the first `createStudio` does. Several instances in one page share one
  loaded copy of each engine and of the worker source (the module cache does this; the build must
  not duplicate a module across chunks).
- The package loads no file by URL: no `new URL(..., import.meta.url)`, no asset file, no font
  file, no `fetch`. Styles, fonts (`data:`) and engine code are strings inside the JavaScript, as
  `embed-page` delivers them. A build check fails when the output holds `import.meta.url`, a
  non-JavaScript file, or an `eval`/`new Function` call (the CSP has no `unsafe-eval`).
- Its `package.json` is generated, never hand-edited: name (open question 1), `version` copied from
  the root `package.json` (embed-Q8), `type`, `exports` (`"."` with `types` and `import`),
  `sideEffects: false`, `license: "MIT"`, no `dependencies` (everything is bundled), and a
  `description` that says "experimental".
- Licences: the package carries the project's `LICENSE` and a `THIRD-PARTY-NOTICES.md` generated at
  build time from the esbuild metafile: one entry per bundled npm package (name, version, licence
  text from its `node_modules` folder), plus the vendored draw.io notices
  (`scripts/drawio-notices.txt`) and Excalidraw licences (`scripts/excalidraw-licenses.txt`). The
  build fails when a bundled package has no licence text.
- `.vscodeignore` excludes `out/embed/**` and the sample application folder, so the VSIX is
  unchanged.

### 2. The public API snapshot

- `docs/embed/api.d.ts`: a committed copy of the package's `index.d.ts`. `just embed-api-check`
  (run by `just check`) fails when the built `index.d.ts` differs from it, with the diff. A PR that
  changes the API updates the snapshot in the same PR, so the change is visible in review.
- `scripts/release_notes.py --check` (run by `just release-notes-check` and the repository check)
  gains one rule: when `docs/embed/api.d.ts` differs from its content at the previous version tag,
  the release notes of the current version must hold a section titled "Embedding API" (embed-Q8).
  Tested in `test/build/test_release.py` (a changed snapshot without the section is refused, with it
  accepted, an unchanged snapshot needs none).

### 3. The release

- `.github/workflows/release.yml`, job `package`: after `npm run package`, run
  `npm run package:embed` (still with install scripts off), and attach the `.tgz` to the GitHub
  release in the existing "Attach VSIX and images to GitHub release" step. It is not published to
  the npm registry. The Marketplace and Open VSX steps do not change.
- `test/build/test_workflows.py`: a new test that the release builds the embed package and attaches
  its `.tgz`, and that the attach step still precedes the Open VSX step.
- Install line for consumers, in the documentation:
  `npm install https://github.com/gsemet/markdown-okf-schema-studio/releases/download/vX.Y.Z/<embed-package-name>-X.Y.Z.tgz`.
- `just security-scan`: gitleaks also scans the unpacked `.tgz` it builds from the working tree, as
  it does the VSIX (`scripts/gitleaks_scan.py`); `test/build/` gets the matching test.
- `.agents/guidelines/release-process.guidelines.md` and "How to Release" in `CONTRIBUTING.md`: the
  release attaches the embed package, and the notes carry "Embedding API" when the snapshot changed.

### 4. The sample application

- `examples/embed-vite/` (outside `src/`, so outside the layers and the boundary check): a React and
  Vite application with its own `package.json` and `package-lock.json` (exact versions of `react`,
  `react-dom`, `vite`; the package under test is not in its lock file), `index.html`, `src/` and
  no `vite.config.*` file and no Vite plugin. The JSX goes through Vite's default esbuild transform.
  Adding these three development dependencies is allowed by this CR (constitution, section 5).
- In-memory files with latency: a `files` object (`read`, `list`, `url`, `find`) over a fixed tree
  of fixtures (`examples/embed-vite/fixtures/`), each answer delayed (a fixed delay per call,
  settable from the test). `read` answers `null` for a missing file and rejects for a binary one;
  `url` returns `data:` URLs and, for a file the test marks expired, a URL that fails once, then a
  fresh one when the Studio asks again.
- The fixtures cover each item of the proof below: a document with a relative image, a KaTeX
  formula, a Mermaid, a PlantUML (built-in), a draw.io and an Excalidraw diagram, a front matter
  with an OKF schema, a link inside the root and one that leaves it, and a `.comments.json` sidecar.
  A second document holds only text (to prove that no engine chunk loads for it).
- The application shows the controls the proof drives: open a document, the three modes, theme,
  `setText` with an external change, `refresh`, `dispose`, recreate, a second instance, and a log
  of `onChange` and `onOpen` calls the test reads.
- A static server, `examples/embed-vite/serve.mjs` (`node:http`, no dependency), serves the
  `vite build` output with the request's CSP header
  (`script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'; font-src 'self' data:;
  worker-src 'self' blob:; style-src 'self' 'unsafe-inline'`) and no `Access-Control-*` header; one
  flag serves it with no CSP (the web version).

### 5. The end-to-end proof and its CI job

- `just ci-embed` (and an npm script `test:embed`): builds the package, packs it, copies the sample
  to `out/embed/sample/`, runs `npm ci` there then `npm install --no-save <the .tgz>`, runs
  `npx vite build` (no argument), serves the output with `serve.mjs` and runs the scenarios below
  with `playwright-core` in Chromium (the browser `just dev` and `just dev-ci visual` install).
  Reports under `out/reports/embed/`: one screenshot per step, the console and network logs, and
  `size.json`. It ends with `ci-embed: passed` or `ci-embed: FAILED`.
- The scenarios, in `test/embed/` (a new test folder), each failing on the previous code:
  1. Nothing before `createStudio`: the loaded page has requested only the application's entry
     chunk; no iframe, no worker.
  2. Open the text-only document: rendered; no engine chunk requested.
  3. Open the full document: KaTeX, Mermaid, PlantUML, draw.io and Excalidraw drawn, each chunk
     requested once; the relative image shown; the properties table validated against the schema
     (one error from a fixture value); no CSP violation in the console; no request from the iframe.
  4. Edit a block in `readwrite`: `onChange` receives the full new text; undo and redo restore
     each text; copy then paste a block gives the same Markdown.
  5. `limited`: the edit button is absent or disabled, a checkbox toggles and `onChange` fires;
     `readonly`: no write gesture is offered and nothing fires. Switched at run time, no recreate.
  6. Expired image URL: the image fails once, the Studio asks `url` again, the image shows.
  7. `setText` while a block is being edited: the edit is kept, a notice offers to reload, the text
     box is not overwritten; `setText` with the current text calls nothing.
  8. A link inside the root calls `onOpen({ file, line? })`; an external link calls
     `onOpen({ url })`; a link that leaves the root is shown unavailable and `read` is never called
     with a path outside it (the fake `files` records every call).
  9. With a `.comments.json` sidecar next to the document, no thread is shown (the `files` API
     has no write, so nothing can be written).
  10. A preference changed in the Studio (for example the palette mode) survives a page reload.
  11. `dispose()` while a block is open: the last `onChange` arrives before the promise resolves;
      then `createStudio` again on the same container works.
  12. Two instances on one page: each engine chunk and the worker source requested once.
  13. The same document opened with the server's no-CSP flag renders the same.
- `size.json` and the target's output give the measured size of the `.tgz`, of the unpacked
  package, of the entry chunk and of each engine chunk (raw and gzipped), as the consuming Vite
  build produced them. Measured and reported, not enforced (open question 3).
- CI: a new job `embed` in `.github/workflows/ci.yml`, `just dev-ci visual` then `just ci-embed`,
  Ubuntu, `timeout-minutes: 15` (to recalibrate at about twice the first healthy run, CI rule 11),
  reports uploaded, added to the `needs` of `checks`. When it runs on a pull request is open
  question 4. `just preflight` runs `just ci-embed` after `ci-viewer-graph`, skipped on Windows like
  the other browser stages (CI rule 7); `test/build/test_workflows.py` checks both.
- `docs/how-we-test.md` names the new job and the new test folder `test/embed/` (CI rule 16;
  `test/site/howWeTest.test.ts` fails otherwise).

### 6. Documentation

- `docs/embed/README.md` (English): status experimental (embed-Q8), install line, the API with its
  three modes, the `files` contract (`null` versus rejection, no path outside the root, `find`
  optional and the document's folder without it, `url` short-lived and asked again), the CSP and
  sandbox it works under, browsers (embed-Q6), preferences in `localStorage` (embed-Q7),
  `.comments.json` not shown (embed-Q4), what v1 leaves out (pasting an image, Git, PlantUML with
  Java, side-by-side source and preview, HTML export), and the measured sizes of the release.
- `README.md` gets one line and a link to it; `CHANGELOG.md` a line under "Unreleased".
- The writing skill does not change: no rendered syntax changes.

### 7. Requirements

- New SwRS with `okfreq new` for the package's own behaviour (it loads nothing before the first
  `createStudio`, one chunk per engine loaded on need and shared by instances, no file loaded by
  URL, works under the CSP without CORS, version equal to the extension's), with
  `@implements_req` at `scripts/embed-package.mjs` and `@tests_req` at the scenarios of
  `test/embed/`. The SwRS of `embed-host` gain a `@tests_req` at the scenario that checks them end
  to end. Their scope (e2e group) and the StRS they trace to are open question 2.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

## Out of scope

- Any new behaviour of the core, session, page or host (parts 1 to 3).
- Publication to the npm registry; a stable API (experimental per embed-Q8).
- Firefox and Safari proof (embed-Q6).
- Pasting an image, Git, PlantUML with Java, side-by-side source and preview, HTML export, and
  showing or writing `.comments.json` threads.
- A real Electron run: Chromium through Playwright stands for it (embed-Q6).

## Evidence

- `just ci-embed` green locally (Linux or macOS) and in the `embed` CI job: the 13 scenarios, their
  screenshots under `out/reports/embed/`, and `size.json`.
- The VSIX is unchanged: the file list of the unpacked VSIX (`scripts/unpack_vsix.py`) built from
  this branch equals the one built from `embed-host`'s head, compared in the PR's test plan.
- `just package-embed` output checked: ESM only, `index.d.ts` present, no `import.meta.url`, no
  non-JavaScript file, no `eval`/`new Function`, `LICENSE` and `THIRD-PARTY-NOTICES.md` present
  with one entry per bundled package, version equal to the root `package.json`'s. These checks read
  the built package at the head under test, not a copy.
- `just embed-api-check` green and red on a changed `index.d.ts`; `test/build/test_release.py` and
  `test/build/test_workflows.py` cover the release rules above.
- `just preflight` green (Windows: static and security stages; CI runs the rest).
- The PR body states the measured sizes (package, entry chunk, each engine chunk, gzipped).

## Open questions for the Chief of Staff

1. **Package name.** The request leaves names free. Proposed: `markdown-okf-schema-studio-embed`
   (unscoped, so the `.tgz` name is plain and nothing reserves a scope on npm). Confirm or name it.
2. **Requirements traceability.** The e2e groups are frozen. Which group carries the package's SwRS:
   `lifecycle-sync` (open, refresh, reload) is proposed, `trust-security` would fit the CSP checks.
   And is a new StRS ("embed the Studio in a web application") needed, which the owner must
   approve, or do the SwRS trace to an existing StRS?
3. **Size budget.** The request asks for a measured size. Report only (proposed), or enforce a
   maximum, and which?
4. **When the `embed` job runs.** On every pull request (proposed: it needs no VS Code and runs in
   about the time of `viewer-graph`), only in the visual scope (adding `examples/` and the package
   script to `scripts/visual-scope-paths.txt`), or only on pushes to `main` like the heavy jobs?
5. **Comment on issue 413.** Post, once this PR merges (issue in English): "The Studio can now be
   embedded in a web application: an experimental package is attached to each GitHub release from
   vX.Y.Z on, with a Vite sample application. See docs/embed/README.md." Approve or change the text;
   close the issue then?
