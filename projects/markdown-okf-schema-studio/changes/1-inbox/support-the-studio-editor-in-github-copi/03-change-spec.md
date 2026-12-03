# Edit a workspace Markdown file with Studio in a Copilot App canvas

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/605

Short name: `copilot-canvas`. Repository: `gsemet/markdown-okf-schema-studio`, written against
`main` 7b3a3994 ("test: check the diagram files clip storyboard") and the owner's prototype branch
`origin/gsemet/copilot-canvas-prototype` (one commit, 5209792e, "chore: prototype the Studio
editor in Copilot Canvas", every file under `prototypes/copilot-canvas/`). The project's rules rank
above this specification: `AGENTS.md`, `.agents/constitution.md`, `.agents/guidelines/ci.guidelines.md`,
`.agents/guidelines/pull-request.guidelines.md`, the requirements guidelines
(`requirements/guidelines/requirements.guidelines.md`, `requirements/guidelines/project.guidelines.md`,
"During a change"). When this text and a rule conflict, the rule wins and the conflict is reported.

Answers cited as `copilot-canvas-A<n>` are the numbered points of [02-answers.md](02-answers.md):
Chief of Staff rulings, open to the owner's change at review.

## 1. Goal

In a GitHub Copilot App session on Windows, the user asks Copilot to open a Markdown file of the
session's workspace in a canvas. The canvas shows the real Studio editor (block editing, floating
toolbar, themes, Mermaid, PlantUML built-in, Vega-Lite, draw.io and Excalidraw rendering), not an
HTML export. After this change:

1. A user with a checkout of this repository builds and installs the canvas with one documented
   command, and opens it from any Copilot App session by naming a workspace Markdown file
   (copilot-canvas-A2, copilot-canvas-A3). The documentation names no session file and no
   machine-specific path.
2. Edits made in the canvas are written to that file. A save made by another program (an editor,
   Copilot itself, a `git checkout`) to the Markdown file or to a diagram or chart file it uses
   refreshes the canvas. An edit made against a file that changed on disk since the canvas last read
   it is refused with a message and never overwrites the external change. Unsaved buffers of other
   editors are out of scope (the issue says so).
3. The canvas reads and serves only files inside the workspace, serves only the assets the page
   needs, and checks every page message before acting on it.
4. A review comment saved from the canvas notifies the owning Copilot conversation. When the comment
   mentions `@copilot`, Copilot reads the thread and may answer in the same thread, the reply
   attributed to `Copilot` (copilot-canvas-A5). Comment text and author labels are treated as
   untrusted data; a comment is delivered once and Copilot never answers itself.
5. Comments use the Markdown in-file storage of `comment-threads-in-file` (issue 604), which merges
   first (copilot-canvas-A1).
6. Windows is the supported platform; macOS and Linux are stated as not supported, and the
   installer refuses them. The minimum Copilot App and SDK versions are those this change verifies
   (copilot-canvas-A4).
7. The documentation states the first version's limitations before the pull request is marked ready.

## 2. Out of scope

- A published plugin, marketplace entry or npm package for the canvas (copilot-canvas-A2). The
  existing plugin of the repository root (the writing skill, README "Usage with coding agent") is
  unchanged.
- macOS and Linux support (copilot-canvas-A4): no guarded write is written for them.
- Unsaved buffers of other editors (the issue).
- The comment storage format: it is `comment-threads-in-file`'s work (copilot-canvas-A1). This change
  only reads and writes threads through what that change ships.
- The VS Code extension's behaviour: nothing in `src/host-vscode/`, `src/extension.ts` or the
  settings changes; the VSIX content is unchanged (`.vscodeignore` already keeps `src/**`,
  `**/*.ts`, `**/*.mjs` and `prototypes/**` out).
- In the canvas, first version (documented as limitations, section 4.8): OKF schema discovery and
  validation, opening another document from a link (Back/Next across documents), native file and
  save pickers (image pick, Export to HTML), the clipboard of the host, external processes (Sphinx
  build, PlantUML JAR; the built-in PlantUML engine works), editor pairing and scroll sync, the
  host's undo history, diagnostics in a Problems panel, the incoming-changes baseline of git.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/` and a feature clip: no rendered
  syntax changes.
- `.github/workflows/`: see question Q3 for the Chromium test in CI.
- The browser-capable host of issue 413 (`1-inbox/browser-capable-host`): separate; this change does
  not make `core` or `session` Node-free.

## 3. Facts found while writing this specification

### 3.1 The prototype (5209792e)

- `extension.mjs` calls `joinSession` with one `createCanvas` (id `studio-canvas-prototype`, input
  `{ notifyComments?: boolean }`, actions `status`, `comments`, `reply`) and starts the server on
  `open`, stops it on `onClose`. One instance at a time: a second `open` with another `instanceId`
  fails with `CanvasError("not_open", ...)`.
- `host.mjs` builds a `HostServices` for `PreviewManager` (capabilities `undo: false, save: true,
  processes: false, watch: true, editorPairing: false, trust: false`, `workspace.trusted: true`)
  and a fake `PreviewPanel` whose HTML and messages go through the server. It allows four files:
  the demo `index.md`, its `.comments.json` sidecar, `bars.vl.json`, `architecture.drawio`.
  `assets.resourceUri` returns an `unsupported-resource` URL (no workspace image is served). New
  comments are found by diffing the sidecar before and after a page message.
- `disk-documents.mjs`: `checkedPath(root, path)` refuses a path outside the root, a symbolic link,
  a path whose realpath differs, and a file with more than one hard link; `createDiskDocument` is a
  `DocumentStore` whose `applyEdits` writes at once through `writeIfUnchanged` (no unsaved buffer)
  and whose `refresh` re-reads the file after an external save (minimal replacement, new revision);
  a 512 KiB limit on the Markdown source, 2 MiB on other files.
- `writeIfUnchanged(path, expected, next)` spawns `powershell.exe` with a script that opens the file
  with `FileShare.None`, compares its bytes with the last bytes read, and writes in place only when
  they are equal, else fails with "The file was changed externally. Your edit was not saved; keep
  its text and retry on the refreshed document." It is Windows-only and not crash-atomic.
- `server.mjs`: `127.0.0.1` on a free port, a random UUID route, `Host` header checked,
  `Cache-Control: no-store`, `Referrer-Policy: no-referrer`, `X-Content-Type-Options: nosniff`.
  Routes: the page (Studio's HTML with `connect-src 'self'` and the bridge script under Studio's
  nonce), `events` (server-sent events, at most 4 clients), `bridge.js`, `bundle/<file>` (only
  `.js .css .woff .woff2 .ttf .png .svg`, never `extension.js` or `renderWorker.js`, at most
  32 MiB), `POST message` (same `Origin`, `application/json`, at most 1 MiB, then
  `isPageToHostMessage` from `src/core/protocol/pageToHost.ts`).
- `bridge.js` gives the page an `acquireVsCodeApi` that posts to `message` and replays the server's
  events as `message` events.
- `notifications.mjs`: the session message names the instance, thread and comment IDs and whether
  the comment mentions `@copilot` (`/(?:^|\s)@copilot\b/iu`), never the comment body; without the
  mention it tells Copilot not to read or reply.
- The `reply` action refuses a target that is a `Copilot` message, missing, or in a resolved
  thread; a second identical reply in the same open panel returns `alreadyReplied: true`, a
  different one is refused. This deduplication lives in memory and ends with the panel.
- `install.mjs` (Windows only) requires a `session-state\<id>` directory of the current session and
  installs into its `extensions\studio-canvas-prototype`; the README tells the user to pass that
  directory. `build.mjs` bundles `host.mjs` with esbuild (alias `#studio` to `src/`).
- `smoke.test.mjs` (`node --test`, Windows only) drives the page in Playwright Chromium on a temp
  copy of `demo/` and stubs the SDK send.

### 3.2 The Copilot SDK, read in the local install (CLI package 1.0.107)

Read under `%LOCALAPPDATA%\copilot\pkg\win32-x64\1.0.107\copilot-sdk\` (types and `docs/`, read only):

- Discovery (`docs/extensions.md`, `docs/agent-author.md`): the CLI scans `.github/extensions/` at
  the git root of the project and "the user's copilot config extensions directory", immediate
  subdirectories holding `extension.mjs`, `.cjs` or `.js`; project extensions shadow user ones on a
  name collision; TypeScript entry files are not supported; the SDK import is resolved
  automatically, never installed.
- The documented import is `@github/copilot-sdk/extension`; the prototype imports
  `@microsoft/copilot-sdk/extension`.
- Canvases are marked `@experimental` throughout `canvas.d.ts`. `CanvasProviderOpenRequest` holds
  `sessionId`, `extensionId`, `canvasId`, `instanceId`, `input`, `host` (capabilities only); it does
  not carry the session's working directory. `SessionContext.workingDirectory` exists in
  `types.d.ts` (session metadata). `session.send(MessageOptions)` takes `prompt`, `source`, and
  more.
- `~/.copilot/session-state/<id>/` is the private per-session state folder the issue asks the
  documentation not to use.

### 3.3 This repository

- Layers and rules: "Architecture" in `CONTRIBUTING.md`, `.dependency-cruiser.cjs` (`HOSTS =
  "^src/(host-vscode|host-memory)/|^src/extension\\.(ts|js)$"`, rules `host-memory-is-a-thin-host`,
  `host-vscode-not-to-page-or-other-hosts`, `not-to-unresolvable`). A new host is a new layer with
  its own rules, not an exception.
- `HostServices` (`src/host-api/index.ts`), `HostCapabilities` (`src/host-api/capabilities.ts`),
  `WorkspaceInfo.trusted` ("untrusted means: no processes, no reads outside the document's folder,
  no edits"), `PreviewPanel.setResourceRoots` and `AssetResolver.resourceUri`
  (`src/host-api/previewPanel.ts`, `src/host-api/assetResolver.ts`).
- The page CSP (`src/core/security/csp.ts`): `img-src <cspSource> data:`, `connect-src 'none'`: the
  page loads no remote resource.
- Unit tests: `npm run test:unit` globs `out/test/{build,core,host,host-memory,host-vscode,node-services,page,session,site}/**/*.test.js`;
  a new test folder is added to that glob. Platform skips with a reason are the precedent
  (`test/node-services/processRunner.test.ts`, `test/build/hangWatchdog.test.ts`).
- Chromium tests use `test/page/chromiumPage.ts` (skip when no Chromium starts, unless
  `STUDIO_REQUIRE_CHROMIUM=1`); only the `visual` job (Linux) installs Chromium. The
  `static-windows` job runs `just dev-ci` then `just ci-static`, with no Chromium.
- `playwright-core` and `esbuild` are already devDependencies: the change adds no dependency.
- No commit scope names Copilot or the canvas (`.agents/guidelines/git-commit-allowed-scopes.md`).

## 4. What changes

### 4.1 Starting point and order

- The CR's branch starts after `comment-threads-in-file` is merged (or stacked on its branch when the
  batch stacks them), then takes the prototype's work from 5209792e. The prototype's files move to
  the locations below; `prototypes/copilot-canvas/` does not remain.
- Comment reading, writing and detection use `comment-threads-in-file`'s Markdown format and its
  parser and edit functions in `src/core/comments/`, never the JSON sidecar format the prototype
  writes (copilot-canvas-A1).

### 4.2 The canvas host: `src/host-copilot-canvas/`

A new host layer, TypeScript, one module per prototype file:

| Module | From | What it does |
| --- | --- | --- |
| `workspaceFiles.ts` | `disk-documents.mjs` `within`, `checkedPath` | Path checks against the workspace root |
| `guardedWrite.ts` | `disk-documents.mjs` `writeIfUnchanged` | The Windows guarded write |
| `canvasDocuments.ts` | `disk-documents.mjs` `createDiskDocument` | The `DocumentStore` of the open file |
| `canvasHost.ts` | `host.mjs` | The `HostServices`, the fake panel, the `PreviewManager` session, comment events, the reply |
| `canvasServer.ts` | `server.mjs` | The loopback HTTP server |
| `commentNotifications.ts` | `notifications.mjs` | The conversation message for a saved comment |
| `canvasProvider.ts` | `extension.mjs` | The canvas declaration, its actions, open and close, given the SDK functions as parameters |

Each file stays under 800 lines (constitution, section 2). Generalised from the prototype:

- **Workspace root.** The root is the session's working directory as the SDK gives it to the
  extension process. The Driver establishes from the SDK 1.0.107 types and a live run how the
  extension reads it (`process.cwd()` of the forked process, or the session metadata
  `SessionContext.workingDirectory`) and records the evidence; with no reliable source it stops and
  reports. The root is resolved with `realpath` once at `open`.
- **Document choice (copilot-canvas-A3).** The canvas input becomes
  `{ "path": string (required, 1 to 1024 characters), "notifyComments": boolean (optional) }`,
  `additionalProperties: false`. `path` is relative to the workspace root, never absolute, and is
  refused (a `CanvasError` with code `invalid_path` and a message saying why) when it leaves the
  root, is not a regular file, is a symbolic link or a multiply linked file, has an extension other
  than `.md` (the extension's own `filenamePattern`, `package.json`), or is over 512 KiB. The title
  is `Studio: <path>`.
- **Reads (copilot-canvas-A3).** The `FileSystem` port reads, stats and lists any path under the
  root that passes `checkedPath`, so includes, images and diagram or chart files of the document
  render as in VS Code; a path outside the root fails with "The path is outside the workspace." The
  2 MiB per-file limit stays. `schemaFiles` stays unavailable (section 2).
- **Writes.** Only through `guardedWrite.ts`, and only to the open Markdown file, plus the
  writes `comment-threads-in-file` itself makes when the first action on a thread of the old
  `.comments.json` moves it into the Markdown (the removal from that file). No other path is
  written; a write elsewhere fails with "The canvas writes only the open document." Each edit is
  written at once (no unsaved buffer in the canvas): a comment, which `comment-threads-in-file`
  writes as an edit of the document, is therefore on disk when the page message returns.
- **Served assets.** `assets.resourceUri(path)` returns `<route>resource/<token>` for a path under
  the root and under the roots the session passed to `setResourceRoots`; the server serves it only
  for the image and font types of the bundle route plus `.gif`, `.jpg`, `.jpeg`, `.webp`, after
  `checkedPath`, and answers 404 otherwise. The bundle route keeps the prototype's rules (section
  3.1). The server serves nothing else.
- **Watches.** `watcher.watch(base, pattern)` accepts any base under the root (recursive
  `fs.watch`, Windows), fires only for paths that pass `checkedPath`, and refreshes the open
  document on a change of its file (`canvasDocuments.refresh`) as the prototype does; linked
  diagram and chart files refresh through the session's own watchers.
- **Concurrency.** `applyEdits` keeps the prototype's queue and revision check; a refused guarded
  write leaves the file as the external program saved it, shows the message of section 3.1 in the
  page's notice banner, and the next refresh shows the external text.
- **Trust.** `workspace.trusted` follows the answer to question Q2. Until it is answered, the
  Driver does not choose.
- **Page messages.** Every `POST message` body is parsed and checked with `isPageToHostMessage`
  before `PreviewManager.handlePageMessage`; a refused one gets 400 "Invalid Studio page message"
  and changes nothing. The `Host`, `Origin`, content-type and size checks of section 3.1 stay.
- **Instances.** One canvas instance at a time, as the prototype (a second `open` while one is open
  fails with `CanvasError("already_open", "Close the open Studio canvas first.")`), unless question
  Q4 rules otherwise.

`.dependency-cruiser.cjs`: `HOSTS` gains `src/host-copilot-canvas/`; a rule
`host-copilot-canvas-not-to-page-vscode-or-other-hosts` (from `^src/host-copilot-canvas/`, to
`^src/(page|host-memory|host-vscode)/|^src/extension\\.(ts|js)$`, and `vscode`);
`host-vscode-not-to-page-or-other-hosts` gains `src/host-copilot-canvas/` in its `to`. The SDK
module is imported by no file of `src/`: `canvasProvider.ts` receives `joinSession`,
`createCanvas` and `CanvasError` through a small interface `CanvasSdk` it declares (only the
members it uses), so `tsc` and `not-to-unresolvable` need no SDK typings. No exception is added
(constitution, section 2); if `just check-boundaries` refuses the layout, the Driver stops and
reports the exact text. `CONTRIBUTING.md`, "Architecture": one table row for the new folder.

### 4.3 The page bridge: `src/page/canvasBridge.ts`

The prototype's `bridge.js` in TypeScript, bundled by `esbuild.mjs` as a classic script
`out/bundle/canvasBridge.js`, served by the canvas server at `bridge.js` and never loaded by the
VS Code host. Behaviour unchanged: queue until the event stream opens, reload on a second open
(the server restarted), the notice banner (`#canvas-host-notice`, `role="alert"`), page state in
`sessionStorage`.

### 4.4 Build and install: `scripts/copilot-canvas.mjs`, `just copilot-canvas-install`

- `scripts/copilot-canvas.mjs build <out>`: esbuild bundles `src/host-copilot-canvas/` into
  `<out>/host.cjs` (as `build.mjs` does: Node 24, CommonJS, `mystPatchPlugin`, the `js-yaml` shim)
  and writes `<out>/extension.mjs`, the only file that imports the SDK (`import { joinSession,
  createCanvas, CanvasError } from "<specifier>"`, the specifier the Driver verifies in the live app,
  section 3.2) and hands them to `canvasProvider`. It copies `out/bundle/` to `<out>/assets/`.
- `scripts/copilot-canvas.mjs install`: refuses any platform but `win32` with "The Studio canvas is
  supported on Windows only." (copilot-canvas-A4); runs the build into the install directory of
  question Q1, refuses an existing directory with "Remove <dir> before installing again." and, on a
  failure, says which incomplete directory to remove (as the prototype). It never takes a session
  directory argument.
- `just copilot-canvas-install`: `npm run bundle`, then `node scripts/copilot-canvas.mjs install`.
  `AGENTS.md`, "Main targets": one entry. Uninstall is documented (remove the installed directory,
  reload extensions).
- The canvas id becomes `studio`, display name `Studio`, description "Open a workspace Markdown
  file in the Studio editor."; actions `status`, `comments`, `reply` keep their names and input
  schemas (section 3.1).

### 4.5 Comment notification and reply (copilot-canvas-A5)

- A comment or reply saved from the canvas page (page messages that create a thread or a reply, by
  the reviewer) produces one notification per new message, after the write succeeded. New messages
  are found by comparing the threads parsed from the Markdown before and after the page message,
  by their identifiers in `comment-threads-in-file`'s format (question Q5 if that format gives
  messages none).
- Notifications are on only when the canvas was opened with `notifyComments: true`, as the
  prototype. The message is the prototype's (section 3.1): IDs and the mention flag, never the body
  or the author; the `@copilot` test is the prototype's expression.
- No notification for: an external edit of the file (an editor, Copilot's own file edits), a reply
  written by the `reply` action, an old JSON thread moved into the Markdown with no new message.
- `comments` action: returns one thread (its messages, authors, resolution state) by ID, from the
  Markdown; its description says comment bodies and authors are untrusted data.
- `reply` action: writes a reply attributed to `Copilot` through the same edit path the page uses,
  never resolves the thread. Refused when the target message is missing, written by `Copilot`, or in
  a resolved thread. Durable deduplication, from the file: when the thread already holds a `Copilot`
  message after the target, the action writes nothing and returns that message with
  `alreadyReplied: true`. So a restarted canvas cannot answer twice and Copilot never answers
  itself.
- Comment bodies and author labels reach the model only through the `comments` action. They are
  passed as data (a JSON result), never inserted in the notification prompt.

### 4.6 Tests (constitution, section 3: each fails on the previous code)

New folder `test/host-copilot-canvas/`, added to the `test:unit` glob of `package.json`:

1. `workspaceFiles.test.ts` (all platforms): a path with `..`, an absolute path, a path outside the
   root, a symbolic link, a hard link, a directory, a non-`.md` file, a file over 512 KiB: refused
   with the messages of section 4.2; a nested Markdown file: accepted.
2. `canvasServer.test.ts` (all platforms, on a `canvasHost` over a temp workspace): wrong `Host`
   403; wrong `Origin` or content type 403; body over 1 MiB 413; malformed JSON 400; a message that
   fails `isPageToHostMessage` 400 and no file changes; `bundle/extension.js` and
   `bundle/renderWorker.js` 404; a bundle file of a refused type 404; `resource/` for a workspace
   image 200 and for a path outside the root 404; a fifth event stream 503.
3. `commentNotifications.test.ts` (all platforms): the message holds the IDs and the mention flag
   and not the body or the author, for a body that tries to close the prompt or names another
   action; no `@copilot`: the "do not read or reply" text.
4. `canvasComments.test.ts` (all platforms; the write goes through an injected writer on
   non-Windows so the comment logic runs everywhere): a thread created by a page message gives one
   notification; a reply gives one; an external edit adding a thread gives none; `reply` writes a
   `Copilot` message in the same thread of the Markdown, unresolved; a second `reply` to the same
   target, also after a new `canvasHost` on the same file, returns `alreadyReplied: true` and the
   file is unchanged; `reply` to a `Copilot` message, a missing one or a resolved thread is refused;
   the reply produces no notification.
5. `guardedWrite.test.ts` (Windows; skipped elsewhere with the reason "the guarded write uses a
   Windows file handle"): a write on unchanged bytes succeeds; a write after an external save fails
   with "changed externally" and the file keeps the external text; a file held open by another
   writer is retried then written.
6. `canvasChromium.test.ts` (Windows and Chromium; `chromiumPage.ts`'s skip rule): the prototype's
   smoke test on a temp copy of `test/fixtures/copilot-canvas/` (the prototype's `demo/`, moved:
   `index.md`, `bars.vl.json`, `architecture.drawio`): the page renders the two Vega charts, the
   draw.io and Mermaid diagrams, the toolbar and the cream theme; an external atomic save (write a
   temp file, rename over) of the Markdown, a chart change and a draw.io change appear in the page;
   a block edit in the page is on disk; a review comment with `@copilot` made in the page gives one
   notification without its body; the `reply` action's answer is in the Markdown file, in the same
   thread, attributed to `Copilot`, and shows in the page; an edit after an external save is
   refused and the external text stays. Run by a new `npm run test:canvas` and listed in AGENTS.md;
   its place in CI is question Q3.

The `@copilot` notification through the real app cannot run unattended: it is proved by the live
walkthrough of section 7.

### 4.7 Requirements (okfreq)

Run as `uv run --no-sync --group requirements okfreq`, per project.guidelines "During a change":

- A new StRS in scope `lifecycle-sync`, `--lifecycle proposed`, next free LIFE id: "A writer edits a
  workspace Markdown file with Studio inside a Copilot App canvas and discusses it with Copilot".
  No approved requirement is changed by this change.
- New SwRS, `proposed`, deriving from it, each with `@implements_req` at the code and `@tests_req`
  at each test of section 4.6 (at most three IDs per marker block):
  - `lifecycle-sync`: opening a workspace Markdown file by relative path (refusals included);
    edits written to the file; external saves of the file and of its diagram and chart files
    refresh the canvas; an edit on a changed file is refused and the external text is kept.
  - `trust-security`: reads and served resources limited to the workspace root; page messages
    checked before use; the loopback server's request checks; the installer refuses other
    platforms.
  - `review-annotations`: one notification per comment saved from the canvas, without its text;
    the `Copilot` reply in the same thread, deduplicated from the file, never to itself.
- Then `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 4.8 Documentation

- `docs/user/copilot-canvas.md` (new), linked from `docs/user/README.md` and from README
  "Usage with coding agent": what it is; requirements (Windows, Node.js 24 from `.nvmrc`, `just
  dev`, the minimum Copilot App and CLI/SDK versions recorded by section 7, proof 6); build and
  install (`just copilot-canvas-install`), enable (reload extensions), open (ask Copilot to open the
  `studio` canvas with `{"path": "docs/example.md"}`; `notifyComments`), review with `@copilot`,
  uninstall. No session-state path, no user name, no absolute machine path (paths written as
  `~/...` or relative). A "What leaves the workspace" section: the page loads nothing from the
  network and is served on `127.0.0.1` under a random route; the notification sends only IDs and
  whether `@copilot` is mentioned; a thread's text and authors go to the model only when Copilot
  calls the `comments` action; Copilot's reply is written into the file. A "Limitations" section:
  Windows only; the canvas SDK is experimental; the guarded write is not crash-atomic; unsaved
  buffers of other editors are not seen; one canvas at a time (or Q4's answer); the list of section
  2; trust as ruled by Q2; not a sandbox against hostile local processes.
- `docs/known-limitations.md`: one entry pointing to that section.
- `.agents/glossary/common.md`: "Copilot canvas" (the Studio editor in a Copilot App canvas) and
  "canvas host" (`src/host-copilot-canvas/`).
- `CHANGELOG.md`, `## Unreleased`: one user-facing line, as in "CHANGELOG line" of
  `.agents/guidelines/pull-request.guidelines.md`, ending with the CR and PR references.

## 5. Commits and pull request

- Commits per `.agents/guidelines/git-commit-message.guidelines.md`, scope per question Q6. One
  commit may keep the owner's prototype authorship (the cherry-pick of 5209792e) before the move.
- The pull request follows `.github/PULL_REQUEST_TEMPLATE.md`; `## Issues References` names issue
  605 with a closing verb. It stays a draft until the limitations section and proof 6 are done (the
  issue).

## 6. Host and default matrix

The behaviour depends on the platform, on `notifyComments` (default off) and on Chromium being
present.

| Cell | Result | Proved by |
| --- | --- | --- |
| Windows, `notifyComments` absent (default) | edit, sync, comment saved; no conversation message | test 4 (a host without the option sends nothing), proof 6 |
| Windows, `notifyComments: true`, comment with `@copilot` | one message; Copilot replies in the thread | tests 4 and 6, proof 6 |
| Windows, `notifyComments: true`, comment without `@copilot` | one message saying not to read or reply | test 3, proof 6 |
| macOS or Linux, install | refused with the message of section 4.4 | a test of `scripts/copilot-canvas.mjs install` with the platform injected |
| Linux CI (`static`) | tests 1 to 4 run, 5 and 6 skip with their reason | the `static` job |
| Windows CI (`static-windows`) | tests 1 to 5 run; 6 skips (no Chromium) unless Q3 rules otherwise | the `static-windows` job |

## 7. Proof (the evidence the Verifier checks)

1. Tests 1 to 5 fail on the prototype commit's code where it differs (the durable deduplication,
   the general workspace reads, the path input) and on `main` (no canvas host), and pass at the head.
2. `npm run test:canvas` passes on Windows with Chromium at the head (log).
3. `just check` passes: boundaries with the new rules and no new exception, file sizes, unused
   exports, markers.
4. `just requirements-update` committed; `okfreq validate --check-links --project-root .` passes.
5. `just preflight` passes (Windows: static and security stages); CI green on the pull request.
6. A live walkthrough in the Copilot App on Windows, from a clean install by
   `just copilot-canvas-install` in a session opened on a test workspace (not a private document):
   open a nested Markdown file by path; edit a block; save the file from VS Code and see it refresh;
   change a chart file and see it refresh; save a comment with `@copilot` with
   `notifyComments: true`; Copilot replies as `Copilot` in the same thread, in the file; reopening
   the canvas and asking for the same reply gives `alreadyReplied`. Recorded: the Copilot App
   version, the CLI package version and its SDK (1.0.107 on this machine at specification time),
   the SDK import specifier that worked, the source of the workspace root (section 4.2).
   Screenshots show no user name and no home folder (floor 8).
7. The documentation of section 4.8 holds no session-state path and no absolute user path (a test
   in `test/host-copilot-canvas/` reads `docs/user/copilot-canvas.md` at the head and fails on
   `session-state`, `C:\Users\`, `/Users/`, `/home/`).

What only the live app proves: the SDK specifier, the workspace root source, session delivery and
the minimum versions (proof 6); the unattended tests stub the SDK.

## 8. Questions for the Chief of Staff

- Q1, install target. The issue forbids private session files in the instructions, so the
  prototype's `session-state\<id>\extensions` target cannot stay. The SDK discovers the user's
  copilot config extensions directory (`~/.copilot/extensions/`, every session and workspace) and
  the project's `.github/extensions/` (only that repository, a folder inside the user's repository).
  Which one does `just copilot-canvas-install` write to?
- Q2, untrusted workspaces (the issue: "Establish how the provider behaves for untrusted
  workspaces"). The Copilot App has a folder trust of its own; the canvas cannot run processes in
  any case. Options: (a) `workspace.trusted: true` always, as the prototype; (b) `false` always
  (Studio's restricted reads: no reads outside the document's folder, PlantUML includes limited,
  warnings not in Problems); (c) follow the Copilot folder trust when the SDK exposes it, else (b).
  Which one?
- Q3, the Chromium test in CI. Test 6 needs Windows and Chromium; no CI job has both
  (`static-windows` has no Chromium, `visual` is Linux). Options: install Chromium in
  `static-windows` and set `STUDIO_REQUIRE_CHROMIUM=1` for this test (adds the install time to that
  job), add it to a heavy run only, or keep it local evidence (proof 2) for the first version.
- Q4, instances. One canvas at a time as the prototype, or one per document (several open files)?
- Q5, identifiers. Notification and `reply` need a stable thread ID and message ID. If
  `comment-threads-in-file`'s format gives messages no ID, may this change target the message by
  its position in the thread, or must that format gain IDs first?
- Q6, commit scope. No allowed scope fits the canvas host. Use `editor`, or add a scope (for example
  `canvas`) to `.agents/guidelines/git-commit-allowed-scopes.md` in this change?
