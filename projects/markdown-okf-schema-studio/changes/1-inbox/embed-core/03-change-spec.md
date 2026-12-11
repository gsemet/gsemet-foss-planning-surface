# embed-core: core and session build for the browser

Change Specification of `embed-core`, part 1 of 4 of the embeddable Studio
(`embed-core` → `embed-page` → `embed-host` → `make-the-studio-embeddable-in-a-web-appl`).
Decisions are cited as `embed-Q<n>` and the griller's rulings as `R<n>`, both from
`02-answers.md`. Project rules: the constitution (`.agents/constitution.md`) and `AGENTS.md` of
the repository; this spec does not restate them.

## Goal

A web application must one day show Studio's preview of a document that lives on a remote
server, without VS Code and without Node. This part makes the engine room ready for that: the
`src/core` and `src/session` layers, with the MyST engine, build for the browser and can be fed by
a host that answers files asynchronously over a network. Nothing changes for a VS Code user.

In this part:

1. a browser build of core and session, checked by `just check` so it cannot regress;
2. a host may omit `SchemaFiles` (synchronous today): the session then preloads the schema folder
   from the host's asynchronous `FileSystem` (R2); `HostPaths` keeps its synchronous contract,
   answered from the host's model;
3. `src/core/path/hostPath.ts` no longer needs Node in a browser build; `process.env`,
   `process.platform` and `Buffer` leave core and session;
4. a MyST render can run in a web worker: part 1 writes the worker code and proves it builds and
   runs in a browser; it does not ship it (R1).

## Shared decisions (context for this part)

These decisions of the whole request bind later parts; this part must not contradict them.

- embed-Q3: four stacked CRs; this is part (1), "core and session build for the browser".
- embed-Q2: the request absorbs `browser-capable-host` (issue 413); the issue line belongs to
  part 4, not to this CR.
- embed-Q1: draw.io, Excalidraw and the built-in PlantUML each become a separate chunk of the
  consuming build. This part only keeps core free of anything that would stop that: the built-in
  PlantUML path of core must build for the browser (see area 3).
- embed-Q4: `.comments.json` threads are not shown in the web application; this part adds no
  write path.
- embed-Q5, embed-Q9, embed-Q11, embed-Q16, embed-Q17, R4, R5: the three modes, the mode change
  during an edit, Ctrl/Cmd+S, the absent edit button, the session's refusals in `limited`, keys
  handed back and the clipboard: parts 2 and 3. Nothing here.
- embed-Q6: Chromium is the browser proved. This part's browser proof runs in Chromium; it does
  not block or claim Firefox and Safari.
- embed-Q7: preferences in the host page's `localStorage`: part 3. Nothing here.
- embed-Q8: experimental, same version as the extension, API breaks in the release notes: part 4
  announces it. This part adds no release-note entry (see "Release notes").
- embed-Q10: specified for batch-14.
- embed-Q12, embed-Q13, embed-Q15: undo after `setText`, undo steps, `dispose()` with an
  unresponsive page: part 3. Nothing here.
- embed-Q14, R6: the StRS "Embed the Studio in a web application" and its SwRS are created by
  part 3; this part adds none (R3).
- embed-Q18: KaTeX and the code highlighter may sit in the render worker in v1; the worker size is
  reported on its own line (part 4 measures it, R7). KaTeX styles and fonts stay a lazy chunk of
  the page side. Area 2 puts KaTeX and the highlighter inside the browser worker bundle, which
  this decision allows.
- embed-Q19, embed-Q20: desktop application over http(s), package name
  `markdown-okf-schema-studio-embed`: part 4. Nothing here.
- R1: the browser render worker's code is written and made to build for the browser here; its
  text module (a row of the page's asset table and index) is emitted by part 2; part 3 starts it
  in a `blob:` worker; part 4 only packages it. See area 9.
- R2: `schemaFiles` and `paths`: preload approach; this part says exactly what the web host
  provides or leaves absent (areas 7 and 8), and part 3 matches it.
- R3: the browser path module is written in the repository, no new dependency; one worker file is
  fine in part 1; part 1 adds no SwRS.
- R7: before the first `createStudio` the application downloads a thin entry only: part 4. The
  worker bundle of this part is loaded by part 3 at the first `createStudio`, never at import.
- R8: `.vscodeignore` entries belong to parts 2 and 4; this part adds no file to the VSIX and
  changes no `.vscodeignore` line (its outputs stay under `out/browser-build/`, see area 10; the
  VSIX keeps the same files).
- R9: CHANGELOG, commit types and CI jobs follow the project's guidelines (see "Commits"). Mermaid
  and KaTeX in the VSIX do not change.
- R10: backlog item 544 (Copilot canvas) touches the same lines (`HOSTS`, the `test:unit` glob,
  CI) and the same `HostServices` port this part makes optional (`schemaFiles`, area 7): whichever
  lands second rebases.

## VS Code unchanged

The VS Code host keeps exactly its behaviour, its ports and its bundles:

- `createVscodeHost` (`src/host-vscode/vscodeHost.ts`) still passes `schemaFiles: nodeSchemaFiles`,
  `paths: nodeHostPaths`, the Node file system, the Node process runner and
  `previewRenderer: createWorkerRenderer()` (Node `worker_threads`, LIFE-004);
- the extension bundle (`esbuild.mjs`, `extensionBundleOptions` in `scripts/page-bundle.mjs`) still
  resolves `node:path` to Node's own module and still emits `lazy/katex.js` and
  `lazy/highlight.js`;
- no setting, message, command, card or SwRS behaviour changes; every existing test passes
  unchanged except where a test must follow a moved function (markers move with it).

## What changes, area by area

### 1. Path module

Today `src/core/path/hostPath.ts` is `import path = require("node:path"); export = path;` and is
the one Node import allowed in core (`NODE_DEBT` and `PATH_SHIM` in `.dependency-cruiser.cjs`:
"a browser build aliases node:path to a path shim (win32 and posix included) in this one
module").

- Add the shim that `PATH_SHIM` already announces, written in the repository with no new
  dependency (R3): `src/core/path/browserPath.ts` (split into helper modules if it would pass the
  800-line limit). It exports the same shape as `node:path` for what core and session use:
  `dirname`, `resolve`, `join`, `basename`, `isAbsolute`, `relative`, `sep`, `extname`, `parse`,
  and the `win32` and `posix` flavours with the same functions (used by
  `src/core/mapping/imageReference.ts:26`, `src/core/mapping/mystTargets.ts:104` and
  `src/core/render/plantUmlRenderer.ts:233`, `:296`). The default flavour of the shim is posix;
  `resolve` uses `/` as its working directory.
- Only the browser build uses it: the browser type-check maps `node:path` to it, and the browser
  bundle aliases `node:path` to it. `hostPath.ts` and its 28 importers do not change.
- The `.dependency-cruiser.cjs` exception list does not grow; `browserPath.ts` imports nothing
  from Node.

### 2. Lazy `require` calls

`src/core/render/mathRenderer.ts:54` (`require("katex")`) and `src/core/render/mystRenderer.ts:85`
(`require("./highlight")`) are CommonJS `require` calls that the `lazy-requires` plugin of
`extensionBundleOptions` turns into `./lazy/katex.js` and `./lazy/highlight.js`.

- Move both loads into one core module, `src/core/render/lazyModules.ts`, keeping the `require`
  calls and their laziness for the extension bundle (the plugin's mapping keeps producing the two
  lazy files).
- Add `src/core/render/lazyModules.browser.ts` with static imports of `katex` and `./highlight`;
  the browser type-check and bundle alias `lazyModules` to it. The browser worker bundle
  therefore holds KaTeX and Shiki (JavaScript regex engine, no wasm) in one file, as R3 and
  embed-Q18 allow; KaTeX's styles and fonts are not in it (they are page assets).

### 3. PlantUML: `process.env` and `process.platform`

`src/core/render/plantUmlRenderer.ts` reads `process.env` and `process.platform` as defaults of
`resolveJavaCommand` (line 253, DIAG-089), `resolveCommandOnPath` (line 290, DIAG-084) and
`renderPlantUmlDiagrams` (lines 416-417), and types them `NodeJS.ProcessEnv` / `NodeJS.Platform`
(10 references).

- The `ProcessRunner` port (`src/host-api/processRunner.ts`) gains two read-only properties:
  `environment: Readonly<Record<string, string | undefined>>` and `platform: string` (a core
  string type, not `NodeJS.Platform`).
- The core port `PlantUmlProcesses` (`src/core/render/plantUmlHost.ts:36`, today only `run`) gains
  the same two read-only properties, so a `ProcessRunner` still satisfies it and core reads them
  without knowing the host port.
- `createNodeProcessRunner` (node-services) fills them with `process.env` and `process.platform`;
  every other `ProcessRunner` or `PlantUmlProcesses` in `src/` and `test/` gets explicit values.
- `renderPipeline.ts` (lines 345-353) passes `environment` and `platform` from
  `options.plantUmlProcesses` to `renderPlantUmlDiagrams`; the `process.*` defaults and the
  `NodeJS.*` types leave `plantUmlRenderer.ts`.
- Without a process runner the existing message stays word for word: "PlantUML needs a host that
  can run programs; the built-in engine draws diagrams without one."
- DIAG-084 and DIAG-089 markers stay on the functions that carry the behaviour.

### 4. Resource policy: home folder and case folding

`src/core/security/resource-policy.ts` reads `process.env` in `homeFolder()` (line 146) and
`process.platform` in `foldCase()`, used by `isBroadRestrictedRoot` (line 165, TRUST-002), which
runs inside `ResourcePolicy` (line 243, possibly in the render worker) and in
`src/session/features/rendering.ts:80`.

- The `FileSystem` port (`src/core/files/fileSystem.ts`) gains two optional read-only properties:
  `homeFolder?: string` and `caseInsensitivePaths?: boolean`.
- `createNodeFileSystem` (node-services) computes them with today's logic, moved there unchanged
  (USERPROFILE first on win32, then HOME, then HOMEDRIVE+HOMEPATH; folding on win32 and darwin).
- `isBroadRestrictedRoot` and the policy read them from the `files` they already receive; an
  absent value means "no home folder" and "case-sensitive". The memory host leaves them unset.
- The Node render worker builds its file system with `createNodeFileSystem()`, so the worker sees
  the same values as today. The browser worker gets the host's values (area 9).
- TRUST-002 markers move with the code they mark.

### 5. `Buffer`

- New core module `src/core/files/base64.ts`: `encodeBase64(bytes: Uint8Array): string` and
  `decodeBase64(text: string): Uint8Array`, built on `btoa`/`atob` in chunks so 10 MB inputs do
  not overflow the call stack (`src/core/security/csp.ts` already uses `btoa`).
- `src/session/features/hostRequests.ts:319` (image paste, 10 MB limit) uses `decodeBase64`;
  `src/session/features/htmlExport.ts:39` (`dataUri`) uses `encodeBase64`. Invalid base64 keeps
  today's outcome for the paste request (same message and refusal).
- `src/session/features/links.ts:181` replaces `Buffer.from(...).toString("utf8")` with
  `new TextDecoder("utf-8", { ignoreBOM: true }).decode(...)`, which keeps a leading BOM as
  `Buffer` does, so link checks read the same text.

### 6. Timers

- `NodeJS.Timeout` in `src/session/features/comments.ts`, `frontmatter.ts`, `incomingChanges.ts`,
  `pageLoadState.ts` and `src/session/sharedRenders.ts` becomes
  `ReturnType<typeof setTimeout>`.
- `src/session/sharedRenders.ts:73` calls `unref()` only when the timer has it, so a browser
  numeric timer does not throw; under Node the timer is still unref'd.

### 7. `SchemaFiles` for an asynchronous host (preload, R2)

`SchemaFiles` (`src/core/frontmatter/schemaFiles.ts`) is synchronous: `isDirectory`, `isFile`,
`listFiles`, `realpath`, `readText`. `findSchemaDirectory` (FMSCHEMA-019) walks the ancestors for
`_schema` / `_schemas`; `resolveSchemaRefs` and `refTarget` (`okfFrontmatter.ts:204`, FMSCHEMA-023)
confine `$ref` to the schema folder: an absolute base is refused, and a relative base that names
an existing file whose real path is outside the folder is refused; `getResolvedSchema`
(`schemaRegistry.ts`) caches schemas and revalidates them through synchronous dependency closures
that keep the `files` object. The frontmatter code stays synchronous.

- `HostServices.schemaFiles` (`src/host-api/index.ts:73`) becomes optional. VS Code keeps
  `nodeSchemaFiles` and its behaviour.
- New core module `src/core/frontmatter/preloadedSchemaFiles.ts`:
  `createPreloadedSchemaFiles(files: FileSystem)` returns `{ schemaFiles, prepare(filePath,
  stopDir): Promise<void>, invalidate(): void }`.
  - `prepare` walks the same ancestors as `findSchemaDirectory`, then loads the found schema
    folder's tree (stat, readDirectory, realpath, readFile). A file already loaded is read again
    only when its `stat` reports a different `size`, or a different `mtimeMs` when the host gives
    one.
  - `$ref` outside the folder: `prepare` then reads the `$ref` values of the loaded schema files
    (with the parser `parseSchemaFile` uses) and, for each relative base that resolves outside the
    folder, tries the same candidates as `refTarget` (`REF_SUFFIX_FALLBACKS`) and records only
    whether each is a file and its `realpath`, never its text. `refTarget` therefore sees an
    existing outside file as existing and refuses it, exactly as with `nodeSchemaFiles` (R2); an
    absolute base is refused before any file query, as today.
  - After `prepare`, every synchronous query `findSchemaDirectory`, `matchSchemaFile`,
    `readSchemaFile` and `refTarget` can make is answered from memory. A path the preload never
    saw answers as a missing path does with `nodeSchemaFiles` (`isFile`/`isDirectory` false,
    `realpath` and `listFiles` empty or `undefined`, `readText` throws).
  - `invalidate()` forgets every loaded entry, so the next `prepare` reads the folder again.
- The session creates one long-lived instance per host when `schemaFiles` is absent (the
  registry's closures keep a reference to it) and awaits `prepare` before `analyzeFrontmatter` in
  `src/session/features/rendering.ts` (around line 240) and before `findSchemaDirectory` in
  `src/session/features/links.ts:153`. The synchronous `analyze()` of
  `src/session/features/frontmatter.ts:84` uses the cache as it stands.
  `PreviewManager.prepareRefresh` (`src/session/previewManager.ts:693`, the path of every
  explicit refresh, `refreshActive` included) calls `invalidate()`.
- When a schema changes: with `mtimeMs` from the host, the next render's `prepare` sees it; when
  the host's `stat` gives no `mtimeMs` and the size is the same, the change shows at the next
  explicit refresh (`refresh()` of the web API, part 3), not before (R2). FMSCHEMA-019 and
  FMSCHEMA-023 give the same results as with `nodeSchemaFiles` once the preload holds the current
  files.
- A host that wants no schemas at all: core exports `noSchemaFiles` (in `schemaFiles.ts`), a
  `SchemaFiles` that answers every path as missing; the host passes it as `schemaFiles`, and no
  preload runs. No host of this part uses it (allow-listed in
  `scripts/unused-exports-allowlist.json`, reason naming `embed-host` and backlog item 544).

What part 3 (`embed-host`) must do, and what this part promises it:

- `createWebHost` omits `schemaFiles`: the session preloads over the web host's `files`.
- Its `FileSystem.stat` gives `kind` and `size`; `mtimeMs` is optional, and without it a changed
  schema shows at `refresh()`, which must go through `PreviewManager.prepareRefresh` (as
  `refreshActive` does) so `invalidate()` runs.
- Its `FileSystem` answers `readDirectory` and `realpath` for the schema folder and its ancestors
  up to the workspace root (`realpath` may return the path itself, normalised, when the remote
  server has no links); `isSymbolicLink` may answer `false`.
- It may set `homeFolder` and `caseInsensitivePaths` on its `FileSystem` (area 4); left unset,
  there is no home folder and paths are case-sensitive.

### 8. `HostPaths`

`HostPaths` (`src/host-api/hostPaths.ts`: `canonicalPath`, `sourceExists`, `userName`) stays
synchronous and required. Its doc already says a host without a disk answers from its own model;
`src/host-memory/memoryHostPorts.ts` does so. This part extends that doc with the remote case.
No call site changes (`previewManager.ts:349`, `:357`, `sessionFactory.ts:87`, `comments.ts:478`,
`sourceEdits.ts:258`, `workspaceChoices.ts:103`).

What part 3 (`embed-host`) must implement, synchronously, from its model:

- `canonicalPath(path)`: the path normalised with the posix flavour of the path module (area 1),
  no file query;
- `sourceExists(path)`: true for the open document and for every file its `files` has listed or
  read, false otherwise;
- `userName()`: the name from the application's configuration, or `undefined` when none is
  given.

### 9. Rendering in a web worker (code and proof; shipping is part 2's, R1)

The Node render worker (`src/node-services/renderWorker.ts`, LIFE-004) stays as it is. A
transport-neutral variant is added for the browser:

- `src/core/render/renderWorkerProtocol.ts`: the messages (`render` with id, `SourceRenderInput`
  and the host's file-system facts `homeFolder` and `caseInsensitivePaths`; `ready`, `done` with
  `SourceRenderOutput`, `failed`; file requests and their answers) and an endpoint interface
  `{ postMessage(message), onMessage(listener) }`.
- `serveSourceRenders(endpoint)` (core): the worker side. It calls `preloadMystEngine` and
  `renderPreviewSource(input, files)` with a read-only `FileSystem` that forwards `stat`,
  `readFile`, `readDirectory`, `realpath` and `isSymbolicLink` over the endpoint, carries the
  `homeFolder` and `caseInsensitivePaths` of the `render` message, and rejects every write. The
  resource policy in the worker therefore decides as it would on the host side (area 4).
- `src/host-memory/endpointRenderer.ts`: a `PreviewRenderer` (`render`, `warm`, `dispose`) over a
  `startWorker()` factory that answers the worker's file requests from the host's `FileSystem`,
  copies that `FileSystem`'s `homeFolder` and `caseInsensitivePaths` into each `render` message,
  and terminates the worker when a render is aborted, as the Node renderer does.
- `src/host-memory/browserRenderWorker.ts`: the browser worker entry (`serveSourceRenders` on
  `self`). Part 1 produces it as one self-contained JavaScript file only as a build check and test
  output, under `out/browser-build/` (area 10); nothing of this part ships it.
- What the next parts do with it (R1), stated so the four specifications agree: part 2
  (`embed-page`) emits the worker's text module, a row of its asset table and index, built from
  `browserRenderWorker.ts` with the same esbuild options as area 10 (exported for reuse); part 3
  (`embed-host`) starts that text in a `blob:` worker and gives `endpointRenderer` its
  `startWorker()`; part 4 only packages it.
- The import-boundary rules hold: core and host-memory import no Node built-in.

### 10. Browser build check

- `tsconfig.browser.json`: `lib` ES2022 + DOM (+ WebWorker for the worker entry, in a second
  config if the two libs clash), `types: []`, module `preserve`, moduleResolution `bundler`,
  `paths` mapping `node:path` to `browserPath.ts` and `lazyModules` to `lazyModules.browser.ts`;
  includes `src/core`, `src/host-api`, `src/session` and `src/host-memory`. Any use of `process`,
  `Buffer`, `require` or `NodeJS.*` fails this type-check.
- `scripts/check-browser-build.mjs`: exports `browserBundleOptions` and
  `buildBrowserBundles(outdir)`, which bundles `browserRenderWorker.ts` (to
  `<outdir>/renderWorker.js`) and a session entry (to `<outdir>/session.js`) with esbuild
  `platform: "browser"`, `mystPatchPlugin` (`scripts/myst-patches.mjs`, CORE-070), the `js-yaml`
  shim and the two aliases, sharing its options with `scripts/page-bundle.mjs`; it fails on any
  error, any unresolved module and any Node built-in in the output. Run as a script, it builds
  into `out/browser-build/check/`.
- `package.json` script `check:browser` runs the type-check and the script; new justfile target
  `just check-browser`, added to `just check` as the step `check-browser:format` (it reads only
  sources and writes only `out/browser-build/check/`), so `just ci-static` and
  `just ci-static windows` run it through `just check`. The CI workflow is not changed: the step
  runs inside the existing `static` and `static-windows` jobs. `ci.guidelines.md` applies to the
  justfile change.
- `scripts/visual-scope-paths.txt` gains `scripts/check-browser-build.mjs` and
  `tsconfig.browser.json` in the "build tools" and "build and compiler settings" groups, since the
  Chromium test of evidence 5 builds the worker with them.
- Mention the step in the "Main targets" line of `AGENTS.md` and in CONTRIBUTING.md where the
  steps of `just check` are listed.

## Evidence

Each item fails on the code before this change, unless marked "guard".

1. `just check-browser` passes; before the change it fails on `node:path`, `process`, `Buffer` and
   `require` in core and session.
2. Unit test `test/core/path/browserPath.test.ts`: on a table of posix and win32 cases (drive
   letters, UNC paths, `..`, trailing separators, empty segments), every function of the shim
   returns what `node:path`'s `posix` and `win32` return.
3. Unit test of `base64.ts`: random byte arrays up to 10 MB encode and decode to what `Buffer`
   gives; the paste and HTML-export tests pass unchanged (guard).
4. Unit test `test/host-memory/browserRenderWorker.test.ts` (in `test:unit`, so in the `unit`
   step of `just check`): it calls `buildBrowserBundles("out/browser-build/unit")` itself, so it
   needs no other step to have run, then loads `out/browser-build/unit/renderWorker.js` in a
   `node:vm` context with web globals only (no `process`, `Buffer`, `require`, `global`), drives
   renders through the endpoint, and checks that the HTML equals the in-process
   `renderPreviewSource` output for fixtures with math, a code block, a directive, an include and
   a table, and that a `render` message with a `homeFolder` refuses that folder as a broad
   restricted root. It reads the bundle it built from the head under test, not a stored copy.
5. Chromium test `test/page/renderWorkerInChromium.test.ts`, added to the `test:breakout` script
   of `package.json` (so `just ci-visual 1`, with `STUDIO_REQUIRE_CHROMIUM=1`, runs it in the
   `visual` job; helper `test/page/chromiumPage.ts`, which skips it locally when no Chromium can
   start): it calls `buildBrowserBundles("out/browser-build/breakout")` itself, starts a real
   `blob:` Worker from `renderWorker.js`, renders a fixture, and an aborted render terminates the
   worker. Its path is covered by `test/page/` in `scripts/visual-scope-paths.txt`, and its build
   inputs by the entries area 10 adds.
6. Session test on host-memory (`test/host-memory/`): every `FileSystem` call answers after a
   delay, the host has no `schemaFiles`, and the frontmatter of a document is validated against a
   schema found in `_schema` with a `$ref` (FMSCHEMA-019 and 023 behaviour). Then:
   a. a schema file changes with a new `mtimeMs` and the next render sees it;
   b. with a `stat` that gives no `mtimeMs`, a same-size change is not seen by the next render
      and is seen after `prepareRefresh`;
   c. a `$ref` to an existing file outside the schema folder (`../outside.schema.json`) is
      refused with the same refusal the same fixture gives under `nodeSchemaFiles`, and that
      file's text is never read (the delayed `FileSystem` records no `readFile` of it);
   d. a host given `noSchemaFiles` validates against no schema and makes no `FileSystem` call
      for schemas.
7. Unit tests of `resource-policy.ts`: `isBroadRestrictedRoot` with `homeFolder` and
   `caseInsensitivePaths` set and unset; the existing TRUST-002 tests pass with the Node file
   system (guard).
8. Unit tests of `plantUmlRenderer.ts`: `resolveJavaCommand` and `resolveCommandOnPath` take
   `environment` and `platform` from the `PlantUmlProcesses` they are given; the existing DIAG-084
   and DIAG-089 tests pass (guard).
9. `test/node-services/renderWorker*` and the LIFE-004 tests pass unchanged (guard); the extension
   bundle still contains `lazy/katex.js` and `lazy/highlight.js` (guard); the VSIX file list of
   `just package` is the same as before (guard).
10. `just check-boundaries`, `just check-limits`, `just check-exports`, `just check-markers`,
    `test/build/visualScope.test.ts` and `just preflight` pass. New exports with no consumer in
    `src/` yet get an entry in `scripts/unused-exports-allowlist.json` with a reason naming the
    part that consumes them (`embed-page` for the worker entry's exports, `embed-host` for
    `endpointRenderer` and `noSchemaFiles`).

## Requirements

No observable VS Code behaviour changes, so no SwRS is added or changed in this part (R3). Markers
move with the code they mark: FMSCHEMA-019, FMSCHEMA-023, TRUST-002, DIAG-084, DIAG-089; LIFE-004
does not move. Run `just requirements-update`; a log entry in `requirements/tiers/log.md` only if
a marker moved.

## Release notes

None in this part: the embeddable Studio is announced by part 4 (embed-Q8). No `CHANGELOG.md`
line either (see "Commits").

## Out of scope

- The page, its transport, theme, fonts and engine loading, and the worker's text module (part 2).
- The web host, `createStudio`, the three modes, undo/redo, preferences in `localStorage`, the
  `blob:` worker and the StRS (part 3).
- The npm package, the GitHub release asset, the Vite sample application and its CSP, size
  measures, issue 413 (part 4).
- Splitting KaTeX, Shiki, draw.io, Excalidraw and PlantUML into chunks of a consuming build
  (part 4).
- Firefox and Safari proof (embed-Q6).
- Any change to the writing skill `skills/writing-for-markdown-okf-schema-studio/` (no rendered
  syntax changes).
- Any change to `.github/workflows/` or `.vscodeignore`.

## Commits

Per `git-commit-message.guidelines.md` and `git-commit-allowed-scopes.md` (scopes only on `feat`
and `fix`; none on `build`):

- `refactor:` for areas 1 to 9 (ports, path shim, lazy modules, base64, timers, schema preload,
  worker protocol and endpoint renderer): no user-visible change, so neither `feat` nor `fix`;
- `build:` for area 10 (tsconfig, script, `package.json` script, justfile step, visual-scope
  entries), with the `AGENTS.md` and CONTRIBUTING.md lines in the same commit or a `docs:` commit;
- tests go with the commit of the code they prove.

No commit is `feat` or `fix`, so the pull request adds no `## Unreleased` line to `CHANGELOG.md`;
its Changelog checkbox says "No user-facing change" (`pull-request.guidelines.md`). One commit per
area is acceptable; history stays linear.

## Open questions for the Chief of Staff

- Q1. Sibling specifications: `embed-page` (section 5, "No page code needs a worker: the MyST
  render worker belongs to the host side (part 1 and part 3)") and `embed-host` (section 1,
  `previewRenderer`, and its open question 6) predate R1. This spec gives the worker's text module
  to part 2, per R1. Should their writers align them, and does part 2 own the esbuild build of
  that text module (reusing `browserBundleOptions` of this part) or only its asset row?
- Q2. `noSchemaFiles` (area 7) answers critic fix 10 with an export no host of the stack uses yet.
  Keep it, or drop it and leave "a host without schemas" to backlog item 544?
