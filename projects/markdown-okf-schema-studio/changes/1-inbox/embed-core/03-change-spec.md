# embed-core: core and session build for the browser

Change Specification of `embed-core`, part 1 of 4 of the embeddable Studio
(`embed-core` → `embed-page` → `embed-host` → `make-the-studio-embeddable-in-a-web-appl`).
Decisions are cited as `embed-Q<n>` from `02-answers.md`. Project rules: the constitution
(`.agents/constitution.md`) and `AGENTS.md` of the repository; this spec does not restate them.

## Goal

A web application must one day show Studio's preview of a document that lives on a remote
server, without VS Code and without Node. This part makes the engine room ready for that: the
`src/core` and `src/session` layers, with the MyST engine, build for the browser and can be fed by
a host that answers files asynchronously over a network. Nothing changes for a VS Code user.

In this part:

1. a browser build of core and session, checked by `just check` so it cannot regress;
2. `SchemaFiles` (synchronous today) can be served by a host that reads files asynchronously;
   `HostPaths` keeps its synchronous contract, answered from the host's model;
3. `src/core/path/hostPath.ts` no longer needs Node in a browser build; `process.env`,
   `process.platform` and `Buffer` leave core and session;
4. a MyST render can run in a web worker.

## Shared decisions (context for this part)

These decisions of the whole request bind later parts; this part must not contradict them.

- embed-Q3: four stacked CRs; this is part (1), "core and session build for the browser".
- embed-Q2: the request absorbs `browser-capable-host` (issue 413); the issue line belongs to
  part 4, not to this CR.
- embed-Q1: draw.io, Excalidraw and the built-in PlantUML each become a separate chunk of the
  consuming build. This part only keeps core free of anything that would stop that: the built-in
  PlantUML path of core must build for the browser (see "PlantUML").
- embed-Q4: `.comments.json` threads are not shown in the web application; this part adds no
  write path.
- embed-Q5, embed-Q9: three modes (readonly, limited, readwrite) replace `readOnly`; they are
  page and host work of parts 2 and 3. Nothing here.
- embed-Q6: Chromium is the browser proved. This part's browser proof runs in Chromium; it does
  not block or claim Firefox and Safari.
- embed-Q7: preferences in the host page's `localStorage`: part 3. Nothing here.
- embed-Q8: experimental, same version as the extension, API breaks in the release notes: part 4
  announces it. This part adds no release-note entry (see "Release notes").
- embed-Q10: specified for batch-14.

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

- Add the shim that `PATH_SHIM` already announces: `src/core/path/browserPath.ts` (split into
  helper modules if it would pass the 800-line limit). It exports the same shape as `node:path`
  for what core and session use: `dirname`, `resolve`, `join`, `basename`, `isAbsolute`,
  `relative`, `sep`, `extname`, `parse`, and the `win32` and `posix`
  flavours with the same functions (used by `src/core/mapping/imageReference.ts:26`,
  `src/core/mapping/mystTargets.ts:104` and `src/core/render/plantUmlRenderer.ts:233`, `:296`).
  The default flavour of the shim is posix; `resolve` uses `/` as its working directory.
- Only the browser build uses it: the browser type-check maps `node:path` to it, and the browser
  bundle aliases `node:path` to it. `hostPath.ts` and its 28 importers do not change.
- The `.dependency-cruiser.cjs` exception list does not grow; `browserPath.ts` imports nothing
  from Node.
- Whether the shim is written in the repository or taken from npm is open question Q2; this spec
  describes the in-repository variant, which needs no new dependency.

### 2. Lazy `require` calls

`src/core/render/mathRenderer.ts:54` (`require("katex")`) and `src/core/render/mystRenderer.ts:85`
(`require("./highlight")`) are CommonJS `require` calls that the `lazy-requires` plugin of
`extensionBundleOptions` turns into `./lazy/katex.js` and `./lazy/highlight.js`.

- Move both loads into one core module, `src/core/render/lazyModules.ts`, keeping the `require`
  calls and their laziness for the extension bundle (the plugin's mapping keeps producing the two
  lazy files).
- Add `src/core/render/lazyModules.browser.ts` with static imports of `katex` and `./highlight`;
  the browser type-check and bundle alias `lazyModules` to it. The browser bundle therefore holds
  KaTeX and Shiki (JavaScript regex engine, no wasm) in one file; splitting them is left to the
  consuming build of part 4 (open question Q3).

### 3. PlantUML: `process.env` and `process.platform`

`src/core/render/plantUmlRenderer.ts` reads `process.env` and `process.platform` as defaults of
`resolveJavaCommand` (line 253, DIAG-089), `resolveCommandOnPath` (line 290, DIAG-084) and
`renderPlantUmlDiagrams` (lines 416-417), and types them `NodeJS.ProcessEnv` / `NodeJS.Platform`
(10 references).

- The `ProcessRunner` port (`src/host-api/processRunner.ts`) gains two read-only properties:
  `environment: Readonly<Record<string, string | undefined>>` and `platform: string` (a core
  string type, not `NodeJS.Platform`).
- `createNodeProcessRunner` (node-services) fills them with `process.env` and `process.platform`;
  every other `ProcessRunner` in `src/` and `test/` gets explicit values.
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
  the same values as today.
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

### 7. `SchemaFiles` for an asynchronous host

`SchemaFiles` (`src/core/frontmatter/schemaFiles.ts`) is synchronous: `isDirectory`, `isFile`,
`listFiles`, `realpath`, `readText`. `findSchemaDirectory` (FMSCHEMA-019) walks the ancestors for
`_schema` / `_schemas`; `resolveSchemaRefs` (FMSCHEMA-023) confines `$ref` to the schema folder;
`getResolvedSchema` (`schemaRegistry.ts`) caches schemas and revalidates them through synchronous
dependency closures that keep the `files` object.

The answers do not say whether the port becomes asynchronous or preloaded (open question Q1).
This spec describes the preload variant, which keeps the frontmatter code synchronous; the coder
waits for Q1's answer before starting this area.

- `HostServices.schemaFiles` (`src/host-api/index.ts`) becomes optional. VS Code keeps
  `nodeSchemaFiles` and its behaviour.
- New core module `src/core/frontmatter/preloadedSchemaFiles.ts`:
  `createPreloadedSchemaFiles(files: FileSystem)` returns `{ schemaFiles, prepare(filePath,
  stopDir): Promise<void> }`. `prepare` walks the same ancestors as `findSchemaDirectory`, then
  loads the found schema folder's tree (stat, readDirectory, realpath, readFile), re-reading only
  files whose size or modification time changed. After `prepare`, every synchronous query
  `findSchemaDirectory`, `matchSchemaFile`, `readSchemaFile` and `refTarget` can make is answered
  from memory, because `$ref` cannot leave the schema folder.
- The session creates one long-lived instance per host when `schemaFiles` is absent (the
  registry's closures keep a reference to it) and awaits `prepare` before `analyzeFrontmatter` in
  `src/session/features/rendering.ts` (around line 240) and before `findSchemaDirectory` in
  `src/session/features/links.ts:153`. The synchronous `analyze()` of
  `src/session/features/frontmatter.ts:84` uses the cache as it stands.
- A schema change under a preloaded folder is seen at the next `prepare`, which every render
  runs; FMSCHEMA-019 and FMSCHEMA-023 behaviour is the same as with `nodeSchemaFiles`.

### 8. `HostPaths`

`HostPaths` (`src/host-api/hostPaths.ts`: `canonicalPath`, `sourceExists`, `userName`) stays
synchronous. Its doc already says a host without a disk answers from its own model;
`src/host-memory/memoryHostPorts.ts` does so. This part extends that doc with the remote case:
a host that reads a remote server answers `canonicalPath` by normalising, `sourceExists` from the
files it has listed, and `userName` from its configuration. No call site changes
(`previewManager.ts:349`, `:357`, `sessionFactory.ts:87`, `comments.ts:478`,
`sourceEdits.ts:258`, `workspaceChoices.ts:103`).

### 9. Rendering in a web worker

The Node render worker (`src/node-services/renderWorker.ts`, LIFE-004) stays as it is. A
transport-neutral variant is added for the browser:

- `src/core/render/renderWorkerProtocol.ts`: the messages (`render` with id and
  `SourceRenderInput`; `ready`, `done` with `SourceRenderOutput`, `failed`; file requests and
  their answers) and an endpoint interface `{ postMessage(message), onMessage(listener) }`.
- `serveSourceRenders(endpoint)` (core): the worker side. It calls `preloadMystEngine` and
  `renderPreviewSource(input, files)` with a read-only `FileSystem` that forwards `stat`,
  `readFile`, `readDirectory`, `realpath` and `isSymbolicLink` over the endpoint; writes reject.
- `src/host-memory/endpointRenderer.ts`: a `PreviewRenderer` (`render`, `warm`, `dispose`) over a
  `startWorker()` factory that answers the worker's file requests from the host's `FileSystem`
  and terminates the worker when a render is aborted, as the Node renderer does.
- `src/host-memory/browserRenderWorker.ts`: the browser worker entry
  (`serveSourceRenders` on `self`), built as one self-contained file by the browser build of
  area 10. Shipping and loading that file in a page is part 2's work.
- The import-boundary rules hold: core and host-memory import no Node built-in.

### 10. Browser build check

- `tsconfig.browser.json`: `lib` ES2022 + DOM (+ WebWorker for the worker entry, in a second
  config if the two libs clash), `types: []`, module `preserve`, moduleResolution `bundler`,
  `paths` mapping `node:path` to `browserPath.ts` and `lazyModules` to `lazyModules.browser.ts`;
  includes `src/core`, `src/host-api`, `src/session` and `src/host-memory`. Any use of `process`,
  `Buffer`, `require` or `NodeJS.*` fails this type-check.
- `scripts/check-browser-build.mjs`: bundles `browserRenderWorker.ts` and a session entry with
  esbuild `platform: "browser"`, `mystPatchPlugin` (`scripts/myst-patches.mjs`, CORE-070), the
  `js-yaml` shim and the two aliases, sharing its options with `scripts/page-bundle.mjs`; fails on
  any error, any unresolved module and any Node built-in in the output.
- `package.json` script `check:browser` runs both; new justfile target `just check-browser`, added
  as a step of `just check` (after `compile`), so `just ci-static` and `just ci-static windows`
  run it. No new CI job (brief extra). `ci.guidelines.md` applies to the justfile change.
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
4. Unit test in a `node:vm` context with web globals only (no `process`, `Buffer`, `require`,
   `global`): the browser worker bundle produced by `check-browser-build.mjs` is loaded, renders
   are driven through the endpoint, and the HTML equals the in-process `renderPreviewSource`
   output for fixtures with math, a code block, a directive, an include and a table. The test
   reads the bundle built from the head under test, not a stored copy.
5. Chromium test `test/page/renderWorkerInChromium.test.ts` (breakout suite, `just ci-visual 1`,
   `STUDIO_REQUIRE_CHROMIUM=1`, helper `test/page/chromiumPage.ts`): a real `blob:` Worker runs
   the bundle, renders a fixture, and an aborted render terminates the worker. The path is already
   in `scripts/visual-scope-paths.txt` (`test/page/`); `src/core` changes trigger it.
6. Session test on host-memory (`test/host-memory/`): every `FileSystem` call answers after a
   delay, the host has no `schemaFiles`, and the frontmatter of a document is validated against a
   schema found in `_schema` with a `$ref` (FMSCHEMA-019 and 023 behaviour); then a schema file
   changes and the next render sees it.
7. Unit tests of `resource-policy.ts`: `isBroadRestrictedRoot` with `homeFolder` and
   `caseInsensitivePaths` set and unset; the existing TRUST-002 tests pass with the Node file
   system (guard).
8. Unit tests of `plantUmlRenderer.ts`: `resolveJavaCommand` and `resolveCommandOnPath` take
   `environment` and `platform` from the runner; the existing DIAG-084 and DIAG-089 tests pass
   (guard).
9. `test/node-services/renderWorker*` and the LIFE-004 tests pass unchanged (guard); the extension
   bundle still contains `lazy/katex.js` and `lazy/highlight.js` (guard).
10. `just check-boundaries`, `just check-limits`, `just check-exports`, `just check-markers` and
    `just preflight` pass. New exports with no consumer in `src/` yet (used from part 2) get an
    entry in `scripts/unused-exports-allowlist.json` with a reason naming `embed-page`.

## Requirements

No observable VS Code behaviour changes, so no SwRS is added or changed in this part (see open
question Q4). Markers move with the code they mark: FMSCHEMA-019, FMSCHEMA-023, TRUST-002,
DIAG-084, DIAG-089; LIFE-004 does not move. Run `just requirements-update`; a log entry in
`requirements/tiers/log.md` only if a marker moved.

## Release notes

None in this part: the embeddable Studio is announced by part 4 (embed-Q8).

## Out of scope

- The page, its transport, theme, fonts and engine loading (part 2).
- The web host, `createStudio`, the three modes, undo/redo, preferences in `localStorage`
  (part 3).
- The npm package, the GitHub release asset, the Vite sample application and its CSP, issue 413
  (part 4).
- Splitting KaTeX, Shiki, draw.io, Excalidraw and PlantUML into chunks of a consuming build
  (part 4).
- Firefox and Safari proof (embed-Q6).
- Any change to the writing skill `skills/writing-for-markdown-okf-schema-studio/` (no rendered
  syntax changes).
- A new CI job, a host matrix or a default matrix.

## Commits

Suggested scopes: `build` (browser check, tsconfig, justfile), `render` (worker protocol,
PlantUML, lazy modules), `frontmatter` (schema preload). One commit per area is acceptable;
history stays linear.

## Open questions for the Chief of Staff

- Q1. `SchemaFiles` for an asynchronous host: preload the schema folder before each analysis
  (this spec's variant: frontmatter code stays synchronous, one more port-free cache in core), or
  make `SchemaFiles` and the frontmatter analysis asynchronous end to end (larger diff in
  `okfFrontmatter.ts`, `schemaRegistry.ts` and the synchronous `frontmatter.analyze()`)?
- Q2. Path shim: written in the repository (`browserPath.ts`, posix + win32, no new dependency,
  this spec's variant), or an npm dependency? `path-browserify` is posix only, so win32 would still
  be written here.
- Q3. Browser worker bundle: one file with KaTeX and Shiki inside is acceptable in part 1, with
  lazy loading left to part 4?
- Q4. Part 1 changes no VS Code behaviour: confirm no SwRS is needed, or name the SwRS (for
  example a LIFE requirement "the preview renders with a host that has no disk") to add now
  rather than in part 3.
