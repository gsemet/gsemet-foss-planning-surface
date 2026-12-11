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
- embed-Q11: a mode change during an edit saves the typed text first, then changes mode (scenario
  5).
- embed-Q12: `setText` clears the undo history: the application's text is the reference
  (scenario 7).
- embed-Q13: one undo step per autosave, as in VS Code (scenario 4).
- embed-Q14: the new StRS "Embed the Studio in a web application" is approved; part 3 drafts it;
  it is proved by this sample application in Chromium, outside real VS Code, with the bench
  exception that needs (section 7).
- embed-Q15: `dispose()` with an unresponsive page rejects and the instance stays (part 3's
  behaviour; documented in section 6).
- embed-Q16: Ctrl/Cmd+S writes the open block (`onChange`), then hands the key back to the
  application (scenario 4).
- embed-Q17: the edit button is absent in `limited` and `readonly` (scenario 5).
- embed-Q18: KaTeX and the code highlighter sit in the render worker and load at the first
  `createStudio` in v1; the worker size is reported on its own line; KaTeX styles and fonts stay a
  lazy chunk (section 1, scenario 2, `size.json`).
- embed-Q19: the desktop application loads its pages over http(s) or a scheme that behaves like
  it: Chromium over http is the proof (section 4, out of scope).
- embed-Q20: package name `markdown-okf-schema-studio-embed`.
- Rulings R1, R5 to R10 of 02-answers.md, as they apply to this part: R1 (the worker text module is
  part 2's; this part only packages it), R5 (copy and paste proved here; synthetic `keydown`;
  omitted `mode` is `readwrite`), R6 (acceptance moved or added to the sample scenarios; this part
  creates SwRS only for its own behaviour), R7 (thin entry; one smoke scenario under the Vite dev
  server; sizes measured, no maximum), R8 (`.vscodeignore` lines), R9 (CHANGELOG, commit types and
  CI jobs follow the project's guidelines; Mermaid and KaTeX in the VSIX do not change), R10
  (overlap with backlog item 544).

## What changes

### 1. The package build

- A new build script, `scripts/embed-package.mjs` (esbuild, like `esbuild.mjs` and
  `scripts/page-bundle.mjs`), with a new npm script `package:embed` and a justfile target
  `just package-embed`. It builds into `out/embed/package/`, then packs it with `npm pack` into
  `out/reports/package/markdown-okf-schema-studio-embed-<version>.tgz`.
- **Thin entry (R7).** The package entry `index.js` is built from a new, small module
  `src/host-web/packageEntry.ts`: it exports `createStudio` as an `async` function that loads the
  web host, session and core (the public module of `embed-host`, `src/host-web/createStudio.ts`)
  by a dynamic `import()` on its first call, and exports the API types (type-only exports, no
  code). Before the first `createStudio`, an application that imports the package downloads this
  thin entry only; host, session and core are one chunk of their own, loaded on the first call.
  `packageEntry.ts` adds no behaviour: same signature, same result, same errors as
  `createStudio.ts`.
- Format: ESM only, `"type": "module"`, one entry (`index.js`) and its `index.d.ts` (one file
  holding every public type; the build fails when it imports another file). Every engine (Mermaid,
  KaTeX styles and fonts, Vega, built-in PlantUML, draw.io, Excalidraw), the page runtime and
  styles, and the MyST render worker's text module are modules of their own that the package
  reaches only by a dynamic `import()` with a static relative specifier, so that a standard Vite
  build of the consuming application, with no plugin and no configuration, makes one chunk per
  engine and loads none of them before they are needed.
- **What this part packages, not builds (R1).** The engine and page modules and the render worker's
  text module are the ones `embed-page` emits under `out/embed/page/` (rows of its asset table and
  its index module); part 3 starts the worker from that text in a `blob:` worker. This script
  copies them into the package and reaches them through part 2's index module; it rebuilds none of
  them.
- **KaTeX and the highlighter (embed-Q18).** In v1 KaTeX (the math renderer) and the code
  highlighter run in the render worker, so they load with the worker at the first `createStudio`,
  not on need. KaTeX's styles and fonts stay a lazy chunk, loaded only for a document with a
  formula. The worker module's size is reported on its own line (section 5).
- Nothing runs at import time: importing the entry creates no iframe, no worker, no listener and
  loads no other module. Several instances in one page share one loaded copy of each engine and of
  the worker text (the module cache does this; the build must not duplicate a module across
  chunks).
- The package loads no file by URL: no `new URL(..., import.meta.url)`, no asset file, no font
  file, no `fetch`. Styles, fonts (`data:`) and engine code are strings inside the JavaScript, as
  `embed-page` delivers them.
- **Build checks**, run by the script on the built `out/embed/package/` and failing it:
  - `import.meta.url` anywhere in the output;
  - a file that is not JavaScript and not in the allowed list: `package.json`, `LICENSE`,
    `THIRD-PARTY-NOTICES.md`, `index.d.ts`;
  - an `eval(` or `new Function(` call in the package's own code, that is the chunks built from
    `src/` (thin entry, host, session, core). The vendored engine modules are not scanned for these
    strings: whether they run under the CSP without `unsafe-eval` is proved by scenario 3 (no CSP
    violation in the console while each engine draws).
- Its `package.json` is generated, never hand-edited: `name: "markdown-okf-schema-studio-embed"`
  (embed-Q20), `version` copied from the root `package.json` (embed-Q8), `type`, `exports` (`"."`
  with `types` and `import`), `sideEffects: false`, `license: "MIT"`, no `dependencies`
  (everything is bundled), and a `description` that says "experimental".
- **Licences.** The package carries the project's `LICENSE` and a `THIRD-PARTY-NOTICES.md` generated
  at build time from:
  - the esbuild metafile of this script's own bundle (thin entry, host, session, core);
  - the metafiles of the engine bundles and of the worker bundle, through the package lists
    `embed-page` writes for its modules;
  - the licences `embed-page` copies next to its modules (`katex/LICENSE`, `plantuml/LICENSE`,
    `excalidraw/LICENSE`, `drawio/LICENSE`), the vendored draw.io notices
    (`scripts/drawio-notices.txt`) and the Excalidraw licences (`scripts/excalidraw-licenses.txt`).

  One entry per bundled npm package (name, version, licence text from its `node_modules` folder).
  The build fails when a bundled package has no licence text.
- `.vscodeignore` gains `docs/embed/**` and `examples/**` (R8); `out/embed/**` is already added by
  `embed-page`. The VSIX keeps the same files.

### 2. The public API snapshot

- `docs/embed/api.d.ts`: a committed copy of the package's `index.d.ts`. `just embed-api-check`
  (run by `just check`) fails when the built `index.d.ts` differs from it, with the diff. A PR that
  changes the API updates the snapshot in the same PR, so the change is visible in review.
- `scripts/release_notes.py --check` (run by `just release-notes-check` and the repository check)
  gains one rule, which applies only while the current version has no tag yet (`v<version>` is not
  a tag of the repository): when `docs/embed/api.d.ts` differs from its content at the previous
  version tag, the release notes of the current version must hold a section titled "Embedding API"
  (embed-Q8). Once the current version is tagged, the rule is not checked. Tested in
  `test/build/test_release.py`: a changed snapshot without the section is refused, with it
  accepted; an unchanged snapshot needs none; a current version that already has its tag is not
  checked.

### 3. The release

- `.github/workflows/release.yml`, job `package`: after `npm run package`, run
  `npm run package:embed` (still with install scripts off), and attach the `.tgz` to the GitHub
  release in the existing "Attach VSIX and images to GitHub release" step. It is not published to
  the npm registry. The Marketplace and Open VSX steps do not change.
- `test/build/test_workflows.py`: a new test that the release builds the embed package and attaches
  its `.tgz`, and that the attach step still precedes the Open VSX step.
- Install line for consumers, in the documentation:
  `npm install https://github.com/gsemet/markdown-okf-schema-studio/releases/download/vX.Y.Z/markdown-okf-schema-studio-embed-X.Y.Z.tgz`.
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
- **Its dependencies in the project's tooling.** `just dev` and `just dev-ci` (every stage but
  `security`) run `npm ci` in `examples/embed-vite/`. Its lock file joins `just update` (upgraded
  and relocked as the root one), `just audit` (`npm audit` in that folder too) and
  `.github/dependabot.yml` (a second `npm` entry, `directory: /examples/embed-vite`, same schedule,
  grouping and `build` prefix).
- In-memory files with latency: a `files` object (`read`, `list`, `url`, `find`) over a fixed tree
  of fixtures (`examples/embed-vite/fixtures/`), each answer delayed (a fixed delay per call,
  settable from the test). `read` answers `null` for a missing file and rejects for a binary one;
  `url` returns `data:` URLs for most files and, for the fixtures the test names, an http URL served
  by `serve.mjs` (below). For a file the test marks expired, `url` returns a URL that fails once,
  then a fresh one when the Studio asks again.
- The fixtures cover each item of the proof below: a document with a relative image, a KaTeX
  formula, a Mermaid, a PlantUML (built-in), a draw.io and an Excalidraw diagram, a front matter
  with an OKF schema, a link inside the root and one that leaves it, and a `.comments.json` sidecar.
  A second document holds only text.
- The application shows the controls the proof drives: open a document, the three modes, theme,
  `setText` with an external change, `refresh`, `dispose`, recreate, a second instance, and a log
  of `onChange` and `onOpen` calls and of the `keydown` events its container receives, which the
  test reads. It creates the Studio without `mode` once, to show the default (`readwrite`, R5).
- A static server, `examples/embed-vite/serve.mjs` (`node:http`, no dependency), serves the
  `vite build` output with the request's CSP header
  (`script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'; font-src 'self' data:;
  worker-src 'self' blob:; style-src 'self' 'unsafe-inline'`) and no `Access-Control-*` header;
  one flag serves it with no CSP (the web version). It also serves the fixtures that `url()`
  returns as http URLs, on a second port (a different origin) and with no `Access-Control-*`
  header, so images and media load cross-origin without CORS; an expired URL answers once with an
  error status.
- **Desktop application (embed-Q19).** The desktop application loads its pages over http(s) or a
  scheme that behaves like it, so Chromium loading the sample over http from `serve.mjs`, under the
  CSP, is the proof for it. No Electron run is added.

### 5. The end-to-end proof and its CI job

- `just ci-embed` (and an npm script `test:embed`): builds the package, packs it, copies the sample
  with its installed `node_modules` to `out/embed/sample/` (the source folder is never changed),
  runs `npm install --no-save <the .tgz>` there, runs `npx vite build` (no argument), serves the
  output with `serve.mjs` and runs the scenarios below with `playwright-core` in Chromium (the
  browser `just dev` and `just dev-ci visual` install). Reports under `out/reports/embed/`: one
  screenshot per step, the console and network logs, and `size.json`. It ends with
  `ci-embed: passed` or `ci-embed: FAILED`.
- The scenarios, in `test/embed/` (a new test folder), each failing on the previous code. Scenarios
  4 to 8, 10 and 11 rerun assertions of part 3's Chromium tests (`test/host-web/*InChromium.test.ts`)
  on the packed package, built by Vite and served under the CSP; the others are this part's own.
  1. **Thin entry before `createStudio` (R7).** After the page loads and before the first
     `createStudio`, the network log holds only the application's own chunks (which include the
     thin entry): no host, session or core chunk, no engine chunk, no worker module; no iframe, no
     worker. The first `createStudio` then requests the host chunk and the worker module, once.
  2. **Text-only document.** Rendered; no Mermaid, Vega, PlantUML, draw.io, Excalidraw or KaTeX
     styles chunk is requested. The worker module (which holds KaTeX and the highlighter,
     embed-Q18) is requested at the first `createStudio`, as scenario 1 shows.
  3. **Full document.** KaTeX, Mermaid, PlantUML, draw.io and Excalidraw drawn, each chunk
     requested once; the relative image shown, from an http URL of the second origin with no CORS
     header; the properties table validated against the schema (one error from a fixture value);
     no CSP violation in the console (this is the proof that no engine needs `unsafe-eval`); the
     iframe makes no request other than image and media requests (Playwright request types `image`
     and `media`).
  4. **Edit in `readwrite`.** Editing a block gives `onChange` the full new text; one undo step per
     autosave (embed-Q13), undo and redo restore each text; Ctrl/Cmd+S while a block is open gives
     `onChange` the typed text, then the container receives the key as a synthetic `keydown`
     (`isTrusted` false, R5, embed-Q16); copy then paste a block gives the same Markdown; with the
     clipboard permission refused, a copy button shows "Could not copy." (R5).
  5. **Modes at run time, no recreate.** `limited`: the edit button is absent (embed-Q17), a
     checkbox toggles and `onChange` fires; `readonly`: the edit button is absent, no write gesture
     is offered and nothing fires. Switching from `readwrite` to `limited` while a block is being
     edited sends the typed text to `onChange` first, then changes mode (embed-Q11). A Studio
     created without `mode` is in `readwrite`.
  6. **Expired image URL.** The image fails once, the Studio asks `url` again, the image shows.
  7. **`setText`.** While a block is being edited: the edit is kept, a notice offers to reload,
     the text box is not overwritten; after a reload, undo does nothing (the history is cleared,
     embed-Q12). `setText` with the current text calls nothing.
  8. **Links.** A link inside the root calls `onOpen({ file, line? })`; an external link calls
     `onOpen({ url })`; a link that leaves the root is shown unavailable and `read` is never called
     with a path outside it (the fake `files` records every call).
  9. **Comments sidecar.** With a `.comments.json` sidecar next to the document, no thread is shown
     (the `files` API has no write, so nothing can be written).
  10. **Preferences.** A preference changed in the Studio (for example the palette mode) survives a
      page reload.
  11. **Dispose.** `dispose()` while a block is open: the last `onChange` arrives before the promise
      resolves; then `createStudio` again on the same container works.
  12. **Two instances** on one page: each engine chunk and the worker module requested once.
  13. **No CSP (web version).** The same document opened with the server's no-CSP flag renders the
      same.
  14. **Vite dev server smoke (R7).** The sample started with `npx vite` (dev server, no
      configuration) with the packed package installed: the full document opens and renders, with
      no error in the console.
- `size.json` and the target's output give the measured size (raw and gzipped) of the `.tgz`, of the
  unpacked package, of the thin entry, of the host chunk, of the worker module (on its own line,
  embed-Q18), of each engine chunk and of the KaTeX styles chunk, as the consuming Vite build
  produced them. Measured and reported, never enforced: no maximum (R7).
- CI (R9, `.agents/guidelines/ci.guidelines.md`): a new job `embed` in `.github/workflows/ci.yml`,
  `just dev-ci visual` then `just ci-embed`, Ubuntu, `timeout-minutes: 15` (to recalibrate at about
  twice the first healthy run, CI rule 11), reports uploaded, added to the `needs` of `checks`. It
  needs no VS Code window, so it is a simulated job in the sense of CI rule 13; when it runs on a
  pull request is open question 1. `just preflight` runs `just ci-embed` after `ci-viewer-graph`,
  skipped on Windows like the other browser stages (CI rule 7); `test/build/test_workflows.py`
  checks both.
- The texts that list jobs and stages name the new job and target:
  - CI rule 13 of `.agents/guidelines/ci.guidelines.md`, among the jobs a pull request runs (or
    skips, per open question 1);
  - `AGENTS.md`, "Main targets": the target `just ci-embed` and `just package-embed`, and the job
    `embed` in the list of CI jobs;
  - the Windows skip message of `just preflight` (`preflight: visual, viewer-graph, …, embed, …
    stages skipped on Windows; CI runs them …`).
- `docs/how-we-test.md` names the new job and the new test folder `test/embed/` (CI rule 16;
  `test/site/howWeTest.test.ts` fails otherwise).

### 6. Documentation

- `docs/embed/README.md` (English): status experimental (embed-Q8), install line, the API with its
  three modes (omitted `mode` is `readwrite`; the edit button absent in `limited` and `readonly`),
  the `files` contract (`null` versus rejection, no path outside the root, `find` optional and the
  document's folder without it, `url` short-lived and asked again), keys handed back as a synthetic
  `keydown` on the container (Ctrl/Cmd+S writes the open block first), undo (one step per autosave,
  history cleared by `setText`), `dispose()` rejecting when the page does not answer (the instance
  stays, embed-Q15), the CSP and sandbox it works under, browsers (embed-Q6) and the desktop
  application over http(s) (embed-Q19), preferences in `localStorage` (embed-Q7), `.comments.json`
  not shown (embed-Q4), what v1 leaves out (pasting an image, Git, PlantUML with Java,
  side-by-side source and preview, HTML export), and the measured sizes of the release.
- `README.md` gets one line and a link to it; `CHANGELOG.md` a line under "Unreleased", per
  `.agents/guidelines/pull-request.guidelines.md` (R9).
- The writing skill does not change: no rendered syntax changes. Mermaid and KaTeX in the VSIX do
  not change (R9).

### 7. Requirements

- The StRS "Embed the Studio in a web application" and its SwRS are created `proposed` by
  `embed-host` in the `lifecycle-sync` scope, with the bench exception, and accepted there by its
  Chromium tests (R6, embed-Q14). This part:
  - moves or adds the StRS's acceptance (`@tests_req` of the StRS and its main paths) to the
    scenarios of `test/embed/` that prove each main path in the sample application (scenarios 4, 5,
    7 and 11 for S1 to S4);
  - adds `test/embed` to `ACCEPTANCE_OUTSIDE_DIRS` of `scripts/check-marker-companions.mjs`, so the
    acceptance outside real VS Code that part 3's exception allows is accepted in the new folder,
    with its test in `test/build/`;
  - adds a `@tests_req` for the SwRS of `embed-page` and `embed-host` at the scenario that checks
    each of them end to end.
- New SwRS with `okfreq new`, only for this part's own behaviour, derived from that StRS and in its
  scope: the package loads only a thin entry before the first `createStudio`; one chunk per engine,
  loaded on need and shared by instances; no file loaded by URL; works under the CSP without CORS;
  version equal to the extension's; a changed API snapshot needs an "Embedding API" section in the
  untagged version's release notes. Each with `@implements_req` at `scripts/embed-package.mjs`,
  `src/host-web/packageEntry.ts` or `scripts/release_notes.py`, and `@tests_req` at the scenarios of
  `test/embed/` or the tests of `test/build/`.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

### 8. Overlap with backlog item 544 (R10)

Backlog item 544 (Copilot canvas) touches the same lines: `HOSTS` of `.dependency-cruiser.cjs`, the
`test:unit` glob of `package.json` and the CI workflow. This part touches the CI workflow, the
justfile and `package.json`'s scripts. Whichever lands second rebases and keeps both changes.

## Out of scope

- Any new behaviour of the core, session, page or host (parts 1 to 3); `packageEntry.ts` only
  defers the load.
- Rebuilding the engine, page or worker modules (part 2 emits them, R1).
- Publication to the npm registry; a stable API (experimental per embed-Q8).
- A size maximum (R7).
- Firefox and Safari proof (embed-Q6).
- A real Electron run: Chromium over http through Playwright stands for it (embed-Q19).
- Pasting an image, Git, PlantUML with Java, side-by-side source and preview, HTML export, and
  showing or writing `.comments.json` threads.

## Evidence

- `just ci-embed` green locally (Linux or macOS) and in the `embed` CI job: the 14 scenarios, their
  screenshots under `out/reports/embed/`, and `size.json` with the worker on its own line.
- The VSIX is unchanged: the file list of the unpacked VSIX (`scripts/unpack_vsix.py`) built from
  this branch equals the one built from `embed-host`'s head, compared in the PR's test plan.
- `just package-embed` output checked: ESM only, `index.d.ts` present, no `import.meta.url`, only
  the allowed non-JavaScript files, no `eval`/`new Function` in the package's own code, `LICENSE`
  and `THIRD-PARTY-NOTICES.md` present with one entry per bundled package (engines and worker
  included), name `markdown-okf-schema-studio-embed`, version equal to the root `package.json`'s.
  These checks read the built package at the head under test, not a copy.
- `just embed-api-check` green, and red on a changed `index.d.ts`; `test/build/test_release.py`
  (including the tagged-version case) and `test/build/test_workflows.py` cover the release rules
  above.
- `just dev` installs the sample's dependencies; `just audit` and `.github/dependabot.yml` cover its
  lock file.
- `just requirements-lint` green with the StRS acceptance in `test/embed/`.
- `just preflight` green (Windows: static and security stages; CI runs the rest).
- The PR body states the measured sizes (package, thin entry, host chunk, worker, each engine chunk,
  gzipped).

## Open questions for the Chief of Staff

1. **When the `embed` job runs.** It needs no VS Code window, so CI rule 13 allows it on a pull
   request. On every pull request (proposed: it runs in about the time of `viewer-graph`), only in
   the visual scope (adding `examples/`, `scripts/embed-package.mjs` and `src/host-web/` to
   `scripts/visual-scope-paths.txt`), or only on pushes to `main` like the heavy jobs?
2. **Comment on issue 413.** Post, once this PR merges (issue in English): "The Studio can now be
   embedded in a web application: an experimental package is attached to each GitHub release from
   vX.Y.Z on, with a Vite sample application. See docs/embed/README.md." Approve or change the text;
   close the issue then?
