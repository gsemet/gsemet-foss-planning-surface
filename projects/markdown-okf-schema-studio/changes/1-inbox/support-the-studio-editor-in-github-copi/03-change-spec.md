# Edit a workspace Markdown file with Studio in a Copilot App canvas

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/605

Short name: `copilot-canvas`. Repository: `gsemet/markdown-okf-schema-studio`, written against
`main` 7b3a3994 ("test: check the diagram files clip storyboard") and the owner's prototype branch
`origin/gsemet/copilot-canvas-prototype` (one commit, 5209792e, "chore: prototype the Studio
editor in Copilot Canvas", every file under `prototypes/copilot-canvas/`). The project's rules rank
above this specification: `AGENTS.md`, `.agents/constitution.md`, `.agents/guidelines/ci.guidelines.md`
(cited as "CI rule N"), `.agents/guidelines/pull-request.guidelines.md`, the requirements guidelines
(`requirements/guidelines/requirements.guidelines.md`, `requirements/guidelines/project.guidelines.md`,
"During a change"). When this text and a rule conflict, the rule wins and the conflict is reported.

Answers cited as `copilot-canvas-A<n>` are the numbered points of [02-answers.md](02-answers.md):
Chief of Staff rulings (A1 to A5 before the specification, A6 to A12 on its questions), open to the
owner's change at review.

## 1. Goal

In a GitHub Copilot App session on Windows, the user asks Copilot to open a Markdown file of the
session's workspace in a canvas. The canvas shows the real Studio editor (block editing, floating
toolbar, themes, Mermaid, PlantUML built-in, Vega-Lite, draw.io and Excalidraw rendering), not an
HTML export. After this change:

1. A user with a checkout of this repository builds and installs the canvas into the user's Copilot
   extensions folder with one documented command, uninstalls it with another, and opens it from any
   Copilot App session by naming a workspace Markdown file (copilot-canvas-A2, A3, A6). The
   documentation names no session file and no machine-specific path.
2. Edits made in the canvas are written to that file. A save made by another program (an editor,
   Copilot itself, a `git checkout`) to the Markdown file or to a diagram or chart file it uses
   refreshes the canvas. An edit made against a file that changed on disk since the canvas last read
   it is refused with a message and never overwrites the external change. Unsaved buffers of other
   editors are out of scope (the issue says so).
3. The canvas reads and serves only files inside the workspace, serves only the assets the page
   needs, checks every page message before acting on it, and follows Copilot's folder trust, the
   workspace being untrusted when the SDK does not expose it (copilot-canvas-A7).
4. A review comment saved from the canvas notifies the owning Copilot conversation. When the comment
   mentions `@copilot`, Copilot reads the thread and may answer in the same thread, the reply
   attributed to `Copilot` (copilot-canvas-A5). Comment text and author labels are treated as
   untrusted data; a comment is delivered once and Copilot never answers itself.
5. Comments use the Markdown in-file storage of `comment-threads-in-file` (issue 604), which merges
   first (copilot-canvas-A1), and its thread and message IDs (copilot-canvas-A10).
6. Windows is the supported platform; macOS and Linux are stated as not supported, and the
   installer refuses them. The minimum Copilot App and SDK versions are those this change verifies
   (copilot-canvas-A4).
7. The documentation states the first version's limitations before the pull request is marked ready.

## 2. Out of scope

- A published plugin, marketplace entry or npm package for the canvas (copilot-canvas-A2). The
  existing plugin of the repository root (the writing skill, README "Usage with coding agent") is
  unchanged.
- An install into the user's repository (`.github/extensions/`) or into a session folder
  (copilot-canvas-A6).
- macOS and Linux support (copilot-canvas-A4): no guarded write is written for them.
- Unsaved buffers of other editors (the issue).
- Several canvases at once (copilot-canvas-A9).
- The comment storage format: it is `comment-threads-in-file`'s work (copilot-canvas-A1). This change
  only reads and writes threads through what that change ships. The legacy `<!-- THREAD` comments,
  which carry no IDs, are shown and edited as Studio does, but produce no notification and cannot
  be the target of the `reply` action.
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
- Release tagging: the new heavy job (section 4.6) is not added to `tag-release`'s needs; CI rule 14
  is unchanged.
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
  installs into its `extensions\studio-canvas-prototype`. `build.mjs` bundles `host.mjs` with
  esbuild (alias `#studio` to `src/`).
- `smoke.test.mjs` (`node --test`, Windows only) drives the page in Playwright Chromium on a temp
  copy of `demo/` and stubs the SDK send.

### 3.2 The Copilot SDK, read in the local install (CLI package 1.0.107)

Read under `%LOCALAPPDATA%\copilot\pkg\win32-x64\1.0.107\copilot-sdk\` (types and `docs/`, read only):

- Discovery (`docs/extensions.md`, `docs/agent-author.md`): the CLI scans `.github/extensions/` at
  the git root of the project and "the user's copilot config extensions directory", immediate
  subdirectories holding `extension.mjs`, `.cjs` or `.js`; project extensions shadow user ones on a
  name collision; TypeScript entry files are not supported; the SDK import is resolved
  automatically, never installed; extensions are reloaded on `/clear`.
- The documented import is `@github/copilot-sdk/extension`; the prototype imports
  `@microsoft/copilot-sdk/extension`.
- Canvases are marked `@experimental` throughout `canvas.d.ts`. `CanvasProviderOpenRequest` holds
  `sessionId`, `extensionId`, `canvasId`, `instanceId`, `input`, `host` (capabilities only); it does
  not carry the session's working directory. `SessionContext.workingDirectory` exists in
  `types.d.ts` (session metadata). `types.d.ts` also names a `WorkingDirectoryTrust` type
  (`"session" | "user"`, option `trustWorkingDirectory`); whether an extension can read the folder
  trust of its session is not established by the types alone. `session.send(MessageOptions)` takes
  `prompt`, `source`, and more.
- `~/.copilot/session-state/<id>/` is the private per-session state folder the issue asks the
  documentation not to use.

### 3.3 The comment format of `comment-threads-in-file` (its `03-change-spec.md`, "The format")

- Start and end markers `<!-- COMMENT:<thread-id>:start -->`, `<!-- COMMENT:<thread-id>:end -->`.
- Thread block: one top-level HTML comment, first line `<!-- COMMENT:<thread-id>:thread`, followed
  by ` resolved` when resolved; one `<comment id="…" name="…" date="…">` element per message, body
  between the opening and `</comment>`, entities `&amp;`, `&lt;`, `&gt;` (and `&quot;` in
  attributes); last line `-->`.
- Thread ID and comment ID: `newId("t_")` and `newId("c_")` of `src/core/comments/commentStore.ts`
  (`t_`/`c_` and 8 hex characters); the parser accepts `[A-Za-z0-9_-]{1,64}`. The author is the
  `name` attribute.
- The parser and the edits of each action live in a new pure module of `src/core/comments/` (its
  example name `inFileThreads.ts`). A Reply, Resolve or Reopen on a `.comments.json` thread moves it
  into the Markdown as one document edit, then removes it from the JSON file through
  `createCommentStore`'s per-file queue (read latest, change, write atomically).
- Legacy `<!-- THREAD` comments keep their chip, Reply and Delete thread; they carry no IDs.

### 3.4 This repository

- Layers and rules: "Architecture" in `CONTRIBUTING.md`, `.dependency-cruiser.cjs` (`HOSTS =
  "^src/(host-vscode|host-memory)/|^src/extension\\.(ts|js)$"`, rules `host-memory-is-a-thin-host`,
  `host-vscode-not-to-page-or-other-hosts`, `not-to-unresolvable`). A new host is a new layer with
  its own rules, not an exception.
- `HostServices` (`src/host-api/index.ts`), `HostCapabilities` (`src/host-api/capabilities.ts`),
  `WorkspaceInfo.trusted` ("untrusted means: no processes, no reads outside the document's folder,
  no edits"; the session uses it for `restrictedReads`, PlantUML includes, diagnostics and the
  incoming-changes baseline), `PreviewPanel.setResourceRoots` and `AssetResolver.resourceUri`
  (`src/host-api/previewPanel.ts`, `src/host-api/assetResolver.ts`).
- The page CSP (`src/core/security/csp.ts`): `img-src <cspSource> data:`, `connect-src 'none'`: the
  page loads no remote resource.
- Unit tests: `npm run test:unit` globs `out/test/{build,core,host,host-memory,host-vscode,node-services,page,session,site}/**/*.test.js`.
  Platform skips with a reason are the precedent (`test/node-services/processRunner.test.ts`,
  `test/build/hangWatchdog.test.ts`).
- Chromium tests use `test/page/chromiumPage.ts` (skip when no Chromium starts, unless
  `STUDIO_REQUIRE_CHROMIUM=1`).
- CI (`.github/workflows/ci.yml`): `static` (ubuntu) and `static-windows` (windows-latest) run
  `just dev-ci` then `just ci-static`, no Chromium. The heavy jobs `integration`, `acceptance`,
  `stress` run on ubuntu-latest, `needs: release-check`, with
  `if: ${{ !cancelled() && ((github.event_name == 'workflow_dispatch' && inputs.heavy) || needs.release-check.result == 'success') }}`:
  every push to `main` and a `heavy=true` dispatch, never a pull request. No heavy job runs on
  Windows today. `just dev-ci visual` installs Chromium with `playwright install --with-deps
  chromium` plus PlantUML and Graphviz through the Linux package cache.
- `just preflight`: `ci-static`, `ci-security`, then on Windows it stops ("visual, viewer-graph,
  integration, acceptance, report and gallery stages skipped on Windows; CI runs them").
- `playwright-core` and `esbuild` are already devDependencies: the change adds no dependency.
- `.agents/guidelines/git-commit-allowed-scopes.md` lists `vscode`, `render`, `editor`,
  `frontmatter`; none names the canvas.

## 4. What changes

### 4.1 Starting point and order

- The CR's branch starts after `comment-threads-in-file` is merged (or stacked on its branch when the
  batch stacks them), then takes the prototype's work from 5209792e. The prototype's files move to
  the locations below; `prototypes/copilot-canvas/` does not remain.
- Comment reading, writing and detection use `comment-threads-in-file`'s parser and edit functions
  (section 3.3), never the JSON sidecar format the prototype writes (copilot-canvas-A1).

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
  extension process. The Driver establishes from the SDK types and a live run how the extension
  reads it (`process.cwd()` of the forked process, or the session metadata
  `SessionContext.workingDirectory`) and records the evidence. With no reliable source, it is a
  stop reported to the owner, with no fallback (copilot-canvas-A12). The root is resolved with
  `realpath` once at `open`.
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
  2 MiB per-file limit stays. When the workspace is untrusted, the session's own `restrictedReads`
  narrows this further to the document's folder (section 3.4). `schemaFiles` stays unavailable
  (section 2).
- **Writes.** Only through `guardedWrite.ts`, and only:
  - to the open Markdown file (every edit, comments included, since `comment-threads-in-file`
    writes a comment as an edit of the document);
  - to the document's `.comments.json`, only for the removal `comment-threads-in-file` makes after
    moving a JSON thread into the Markdown: its temp-file write and rename go through the `FileSystem`
    port, which accepts a temp file next to that sidecar and a rename onto it, written by the
    guarded write against the bytes last read (as the prototype's `rename` does).
  No other path is written; a write elsewhere fails with "The canvas writes only the open
  document." Each edit is written at once (no unsaved buffer in the canvas).
- **Trust (copilot-canvas-A7).** `workspace.trusted` is Copilot's folder trust of the session's
  working directory when the SDK exposes it to the extension, read at `open`; otherwise `false`.
  `capabilities.trust` is `false`. The Driver records in proof 6 which case applies on the verified
  version and how the trust was read. Studio already lets an untrusted workspace be edited
  (Restricted Mode, `test/integration/untrusted-suite.ts`); if the session refuses an edit in the
  canvas because the workspace is untrusted, the Driver stops and reports the exact text.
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
- **Page messages.** Every `POST message` body is parsed and checked with `isPageToHostMessage`
  before `PreviewManager.handlePageMessage`; a refused one gets 400 "Invalid Studio page message"
  and changes nothing. The `Host`, `Origin`, content-type and size checks of section 3.1 stay.
- **One instance (copilot-canvas-A9).** One canvas at a time: an `open` with another `instanceId`
  while one is open fails with `CanvasError("already_open", "Close the open Studio canvas first.")`;
  an `open` with the same `instanceId` returns the open canvas (the host focuses it).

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

### 4.4 Build, install and uninstall (copilot-canvas-A2, A6)

- `scripts/copilot-canvas.mjs build <out>`: esbuild bundles `src/host-copilot-canvas/` into
  `<out>/host.cjs` (as `build.mjs` does: Node 24, CommonJS, `mystPatchPlugin`, the `js-yaml` shim)
  and writes `<out>/extension.mjs`, the only file that imports the SDK (`import { joinSession,
  createCanvas, CanvasError } from "<specifier>"`, the specifier the live run verifies, section
  3.2) and hands them to `canvasProvider`. It copies `out/bundle/` to `<out>/assets/`.
- `scripts/copilot-canvas.mjs install`: refuses any platform but `win32` with "The Studio canvas is
  supported on Windows only." (copilot-canvas-A4); builds into
  `<copilot config folder>/extensions/studio-canvas/`, the user's extensions folder
  (`~/.copilot/extensions/` by default; the Driver confirms in the live run how the CLI resolves
  that folder, for example a `COPILOT_HOME`-style override, and the script follows the same rule).
  It refuses an existing `studio-canvas` directory with "Studio canvas is already installed in
  <dir>; run just copilot-canvas-uninstall first." and, on a failure, removes only the directory it
  created in this run. It takes no session or repository argument and never writes into the
  workspace or `.github/extensions/`.
- `scripts/copilot-canvas.mjs uninstall`: removes `<copilot config folder>/extensions/studio-canvas/`
  only if it holds the marker file `installation.json` the install wrote (refuses otherwise with a
  message naming the directory); nothing else is removed.
- `just copilot-canvas-install` (`npm run bundle`, then `node scripts/copilot-canvas.mjs install`)
  and `just copilot-canvas-uninstall`. The user runs them; no other target calls them. `AGENTS.md`,
  "Main targets": one entry for both. After either, the user reloads extensions (or `/clear`) in
  the Copilot App.
- The canvas id becomes `studio`, display name `Studio`, description "Open a workspace Markdown
  file in the Studio editor."; actions `status`, `comments`, `reply` keep their names; their input
  schemas use the IDs of section 4.5.

### 4.5 Comment notification and reply (copilot-canvas-A5, A10)

IDs are those of `comment-threads-in-file` (section 3.3): `threadId` is the `<thread-id>` of the
`<!-- COMMENT:<thread-id>:thread` block, `commentId` the `id` attribute of a `<comment>` element,
author the `name` attribute. The action schemas keep the prototype's limits (1 to 256 characters)
and also check the parser's form `[A-Za-z0-9_-]{1,64}`.

- A comment or reply saved from the canvas page (page messages that create a thread or a reply, by
  the reviewer) produces one notification per new message, after the write succeeded. New messages
  are found by comparing the `(threadId, commentId)` pairs parsed from the Markdown before and after
  the page message.
- Notifications are on only when the canvas was opened with `notifyComments: true`, as the
  prototype. The message is the prototype's (section 3.1): `instanceId`, `threadId`, `commentId`
  and the mention flag, never the body or the author; the `@copilot` test is the prototype's
  expression.
- No notification for: an external edit of the file (an editor, Copilot's own file edits), a reply
  written by the `reply` action, an old JSON thread moved into the Markdown with no new message, a
  legacy `<!-- THREAD` comment.
- `comments` action: returns one thread (its `threadId`, resolved state, and each message's
  `commentId`, author, date and body) by ID, from the Markdown; its description says comment bodies
  and authors are untrusted data.
- `reply` action (`threadId`, `replyToCommentId`, `body` of 1 to 10000 characters): writes a reply
  attributed to `Copilot` through the same edit path the page uses, never resolves the thread.
  Refused when the target message is missing, written by `Copilot`, or in a resolved thread.
  Durable deduplication, from the file: when the thread already holds a `Copilot` message after the
  target, the action writes nothing and returns that message with `alreadyReplied: true`. So a
  restarted canvas cannot answer twice and Copilot never answers itself.
- Comment bodies and author labels reach the model only through the `comments` action, as data (a
  JSON result), never inserted in the notification prompt.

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
   notification with its `t_`/`c_` IDs as written in the Markdown; a reply gives one; an external
   edit adding a thread gives none; a legacy `<!-- THREAD` reply gives none; `reply` writes a
   `Copilot` `<comment>` in the same thread block, unresolved; a second `reply` to the same target,
   also after a new `canvasHost` on the same file, returns `alreadyReplied: true` and the file is
   unchanged; `reply` to a `Copilot` message, a missing one, an ID outside the parser's form or a
   resolved thread is refused; the reply produces no notification; opened without
   `notifyComments`, nothing is sent.
5. `canvasProvider.test.ts` (all platforms, with a fake `CanvasSdk`): a second `open` with another
   `instanceId` fails with `already_open`; the same `instanceId` returns the same URL; `onClose`
   stops the server; trust is `false` when the fake SDK exposes no folder trust, and follows it when
   it does.
6. `copilotCanvasScript.test.ts` (all platforms, in `test/build/`): `install` with the platform
   injected as `linux` or `darwin` is refused with the message of section 4.4; `install` into a temp
   config folder writes only `extensions/studio-canvas/` (with `installation.json`); a second
   `install` is refused; `uninstall` removes it, and refuses a directory without the marker.
7. `docsCopilotCanvas.test.ts` (all platforms, in `test/site/` or next to the existing docs tests):
   reads `docs/user/copilot-canvas.md` at the head under test and fails on `session-state`,
   `C:\Users\`, `/Users/`, `/home/`, `.github/extensions`.
8. `guardedWrite.test.ts` (Windows; skipped elsewhere with the reason "the guarded write uses a
   Windows file handle"): a write on unchanged bytes succeeds; a write after an external save fails
   with "changed externally" and the file keeps the external text; a file held open by another
   writer is retried then written.
9. `canvasChromium.test.ts` (Windows and Chromium; `chromiumPage.ts`'s skip rule, required by
   `STUDIO_REQUIRE_CHROMIUM=1` in CI): the prototype's smoke test on a temp copy of
   `test/fixtures/copilot-canvas/` (the prototype's `demo/`, moved: `index.md`, `bars.vl.json`,
   `architecture.drawio`), opened by the relative path `index.md`: the page renders the two Vega
   charts, the draw.io and Mermaid diagrams, the toolbar and the cream theme; an external atomic save
   (write a temp file, rename over) of the Markdown, a chart change and a draw.io change appear in
   the page; a block edit in the page is on disk; a review comment with `@copilot` made in the page
   is a `COMMENT` thread block in the file and gives one notification without its body; the
   `reply` action's answer is in the same thread block, attributed to `Copilot`, and shows in the
   page; an edit after an external save is refused and the external text stays. Run by
   `npm run test:canvas` and excluded from `test:unit`.

CI and local runs (copilot-canvas-A8):

- `just ci-canvas`: on Windows, compiles, bundles and runs `npm run test:canvas` with
  `STUDIO_REQUIRE_CHROMIUM=1`, reports under `out/reports/canvas/`, and ends with
  `ci-canvas: passed` or `ci-canvas: FAILED` (CI rules 1, 2, 8); elsewhere it prints
  `ci-canvas: skipped, the Studio canvas is Windows only` and exits 0.
- `just dev-ci canvas`: a new stage that installs only what `ci-canvas` uses (the JavaScript
  dependencies and Playwright Chromium, no PlantUML or Graphviz) (CI rule 4).
- `.github/workflows/ci.yml`: a new job `canvas`, `runs-on: windows-latest`, `needs: release-check`,
  the heavy jobs' `if:` (every push to `main` and a `heavy=true` dispatch, never a pull request),
  `timeout-minutes: 15` (CI rule 11), steps: checkout (with LFS and long paths, as
  `static-windows`), the toolchain setup of `static-windows`, `just dev-ci canvas`,
  `just ci-canvas`, and an `if: always()` upload of `out/reports/` named
  `reports-canvas-attempt-${{ github.run_attempt }}`. It is not in `checks` (pull request jobs) and
  not in `tag-release`'s needs (section 2).
- `just preflight`: on Windows, runs `just ci-canvas` after `ci-security` and before its "skipped on
  Windows" line, so the local gate runs what CI runs (CI rule 7); on Linux it runs it too (the
  skip line).
- `docs/how-we-test.md` (CI rule 16): the levels table gains the canvas row (command
  `just ci-canvas`, job `canvas`, push to `main` and heavy dispatch, Windows), and its sections and
  diagram name the job and `test/host-copilot-canvas/`; `test/site/howWeTest.test.ts` passes.
- Locally, test 9 is part of this CR's proof (section 7, proof 2).

The `@copilot` notification through the real app cannot run unattended: it is proved by the live
run of section 7, proof 6.

### 4.7 Requirements (okfreq)

Run as `uv run --no-sync --group requirements okfreq`, per project.guidelines "During a change":

- A new StRS in scope `lifecycle-sync`, `--lifecycle proposed`, next free LIFE id: "A writer edits a
  workspace Markdown file with Studio inside a Copilot App canvas and discusses it with Copilot".
  No approved requirement is changed by this change.
- New SwRS, `proposed`, deriving from it, each with `@implements_req` at the code and `@tests_req`
  at each test of section 4.6 (at most three IDs per marker block):
  - `lifecycle-sync`: opening a workspace Markdown file by relative path (refusals included); one
    canvas at a time; edits written to the file; external saves of the file and of its diagram and
    chart files refresh the canvas; an edit on a changed file is refused and the external text is
    kept; install and uninstall into the user's extensions folder, refused on other platforms.
  - `trust-security`: reads and served resources limited to the workspace root; trust from
    Copilot's folder trust, untrusted when not exposed; page messages checked before use; the
    loopback server's request checks.
  - `review-annotations`: one notification per comment saved from the canvas, without its text,
    with the in-file thread and message IDs; the `Copilot` reply in the same thread, deduplicated
    from the file, never to itself.
- Then `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 4.8 Documentation and guidelines

- `docs/user/copilot-canvas.md` (new), linked from `docs/user/README.md` and from README
  "Usage with coding agent": what it is; requirements (Windows, Node.js 24 from `.nvmrc`, `just
  dev`, the minimum Copilot App and CLI/SDK versions recorded by proof 6); install
  (`just copilot-canvas-install`, into the user's Copilot extensions folder), enable (reload
  extensions or `/clear`), open (ask Copilot to open the `studio` canvas with
  `{"path": "docs/example.md"}`; `notifyComments`), review with `@copilot`, uninstall
  (`just copilot-canvas-uninstall`). No session-state path, no user name, no absolute machine path
  (paths written as `~/...` or relative). A "What leaves the workspace" section: the page loads
  nothing from the network and is served on `127.0.0.1` under a random route; the notification
  sends only IDs and whether `@copilot` is mentioned; a thread's text and authors go to the model
  only when Copilot calls the `comments` action; Copilot's reply is written into the file. A
  "Trust" section: the canvas follows Copilot's folder trust, or treats the workspace as untrusted
  (which of the two applies on the verified version, from proof 6), and what untrusted restricts. A
  "Limitations" section: Windows only; the canvas SDK is experimental; the guarded write is not
  crash-atomic; unsaved buffers of other editors are not seen; one canvas at a time; legacy
  `<!-- THREAD` comments are not delivered to Copilot; the list of section 2; not a sandbox against
  hostile local processes.
- `docs/known-limitations.md`: one entry pointing to that section.
- `.agents/guidelines/git-commit-allowed-scopes.md`: a new scope line, "`canvas`: for the Studio
  editor in a Copilot App canvas (`src/host-copilot-canvas/`, its build and install)"
  (copilot-canvas-A11).
- `.agents/glossary/common.md`: "Copilot canvas" (the Studio editor in a Copilot App canvas) and
  "canvas host" (`src/host-copilot-canvas/`).
- `CHANGELOG.md`, `## Unreleased`: one user-facing line, as in "CHANGELOG line" of
  `.agents/guidelines/pull-request.guidelines.md`, ending with the CR and PR references.

## 5. Commits and pull request

- Commits per `.agents/guidelines/git-commit-message.guidelines.md`. The first commit adds the
  `canvas` scope to the allowed scopes (`docs:`); the canvas commits then use it (for example
  `feat(canvas): open a workspace Markdown file in a Copilot App canvas`); the CI job is a `ci:`
  commit. One commit may keep the owner's prototype authorship (the cherry-pick of 5209792e) before
  the move.
- The pull request follows `.github/PULL_REQUEST_TEMPLATE.md`; `## Issues References` names issue
  605 with a closing verb. It stays a draft until the limitations section and proof 6 are done (the
  issue).

## 6. Host and default matrix

The behaviour depends on the platform, on `notifyComments` (default off), on the folder trust the
SDK exposes, and on Chromium being present.

| Cell | Result | Proved by |
| --- | --- | --- |
| Windows, `notifyComments` absent (default) | edit, sync, comment saved; no conversation message | test 4, proof 6 |
| Windows, `notifyComments: true`, comment with `@copilot` | one message; Copilot replies in the thread | tests 4 and 9, proof 6 |
| Windows, `notifyComments: true`, comment without `@copilot` | one message saying not to read or reply | test 3, proof 6 |
| Folder trust exposed by the SDK | `workspace.trusted` follows it | test 5 (fake SDK), proof 6 if the verified version exposes it |
| Folder trust not exposed | untrusted: restricted reads, edits still written | test 5, proof 6 |
| macOS or Linux, install | refused with the message of section 4.4 | test 6 |
| Pull request CI (`static`, `static-windows`) | tests 1 to 7 run; 8 runs on Windows only; 9 is not run | the pull request's CI |
| Heavy run (`canvas` job, windows-latest) | test 9 runs with Chromium required | the first push to `main` or a `heavy=true` dispatch on the branch |

## 7. Proof (the evidence the Verifier checks)

1. Tests 1 to 8 fail on `main` (no canvas host) and, where they differ from the prototype (the
   durable deduplication, the general workspace reads, the path input, the in-file IDs, the
   install target), on the prototype's code; they pass at the head.
2. `npm run test:canvas` (and `just ci-canvas`) passes on Windows with Chromium at the head (log).
3. `just check` passes: boundaries with the new rules and no new exception, file sizes, unused
   exports, markers.
4. `just requirements-update` committed; `okfreq validate --check-links --project-root .` passes.
5. `just preflight` passes on Windows (static, security and canvas stages); CI green on the pull
   request; a `gh workflow run ci.yml --ref <branch> -f heavy=true` run is green on the `canvas` job
   before the pull request is marked ready (the job's first run: what it alone proves is Chromium
   on windows-latest through `just dev-ci canvas`, and the Windows runner's `fs.watch` timing).
6. A live run in the Copilot App on Windows, from a clean `just copilot-canvas-install` into the
   user's extensions folder, in a session opened on a test workspace (not a private document): open
   a nested Markdown file by path; a second `open` is refused; edit a block; save the file from VS
   Code and see it refresh; change a chart file and see it refresh; save a comment with `@copilot`
   with `notifyComments: true`; Copilot replies as `Copilot` in the same thread, in the file;
   reopening the canvas and asking for the same reply gives `alreadyReplied`; then
   `just copilot-canvas-uninstall` and a reload leave no `studio` canvas. Recorded: the Copilot App
   version, the CLI package version and its SDK (1.0.107 on this machine at specification time), the
   SDK import specifier that worked, the source of the workspace root, whether the folder trust is
   exposed and how. Screenshots show no user name and no home folder.
7. Test 7 passes on the documentation at the head.

**Stops with no fallback (copilot-canvas-A12).** If the live run cannot establish one of these
three, the Driver stops and the failure is reported to the owner; no workaround is tried:

- the SDK import name (neither `@github/copilot-sdk/extension` nor `@microsoft/copilot-sdk/extension`
  loads, or the one that loads lacks `createCanvas`);
- the workspace root (no reliable source of the session's working directory);
- the minimum versions (the canvas does not work on the installed Copilot App and CLI, so no
  version can be stated as verified).

## 8. Questions for the Chief of Staff

None: the six questions of the first version of this specification are ruled in
[02-answers.md](02-answers.md), copilot-canvas-A6 to A12.
