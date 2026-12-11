# Embeddable Studio 3/4: web host, createStudio and three modes

## Goal

A web application (React and Vite, also shipped as an Electron app) shows and edits one Markdown
file with the Studio as it would with any text editor: text in, changes out. The files live on a
remote server and are read asynchronously. This part delivers the browser host and the public API,
`createStudio(container, options)`. The application implements no `HostServices` port, provides no
settings and does not speak the page protocol (request, "Expected API").

Part 3 of 4 of "Make the Studio embeddable in a web application". The stack runs in this order:
`embed-core` (core and session build for the browser, `SchemaFiles` preloaded for an asynchronous
host, MyST rendering able to run in a worker), `embed-page` (the self-contained page in a
`sandbox="allow-scripts"` iframe filled through `srcdoc`, the frame transport, engines, fonts and the
text module of the render worker as JavaScript, the theme contract), this part, then
`make-the-studio-embeddable-in-a-web-appl` (the package, its release and the sample application).
This part builds on what the first two deliver and does not redo it. Like every part, it keeps the
behaviour of the VS Code extension unchanged and passes review on its own (intent).

## Decisions this specification carries

From [02-answers.md](02-answers.md), each one applied below:

- embed-Q1: draw.io, Excalidraw and the built-in PlantUML are in the first version. The web host
  renders PlantUML with the built-in engine only (`capabilities.processes` false), as
  `src/session/features/plantUml.ts` already does for such a host.
- embed-Q2: this CR is part of the stack that absorbs `browser-capable-host` (issue 413); the
  standalone harness becomes the sample application of part 4, not of this part. This part carries
  no `issue:` line.
- embed-Q3: this part is item (3): web host, `createStudio`, undo and redo.
- embed-Q4: `.comments.json` threads are not shown. The web host never reads a sidecar file, and the
  API gives the Studio no way to write one. Comments are those stored in the Markdown.
- embed-Q5, embed-Q9 and embed-Q17: three modes replace the request's `readOnly` / `setReadOnly`:
  `readonly`, `limited`, `readwrite`, changeable at run time; the Edit button is absent in `limited`
  and `readonly` (section 3).
- embed-Q6: Chromium (Electron, Chrome, Edge) is the browser this part proves; nothing blocks Firefox
  or Safari, and nothing claims them.
- embed-Q7: preferences survive a reload, kept in the host page's `localStorage`, with nothing asked
  of the application (section 6).
- embed-Q8: the API is experimental. This part writes its contract in the API's doc comments; the
  release notes and the publication belong to part 4.
- embed-Q10: specified for the running batch, batch-14.
- embed-Q11: a mode change during an edit writes the typed text first, then changes mode
  (section 3).
- embed-Q12: `setText`, and the Reload of the conflict notice, clear the undo history (sections 4
  and 5).
- embed-Q13: one undo step per autosave of the block editor, as in VS Code (section 5).
- embed-Q14: a new StRS "Embed the Studio in a web application", drafted by this part and proved in
  Chromium outside real VS Code, with the bench exception that needs (section 8).
- embed-Q15: `dispose()` rejects, and the instance stays, when the page does not answer the flush
  within its bound (section 4).
- embed-Q16: Ctrl/Cmd+S writes the open block (`onChange`), then hands the key back to the
  application (section 4).
- embed-Q18: KaTeX and the code highlighter may sit in the render worker, loaded at the first
  `createStudio`; KaTeX styles and fonts stay a lazy asset of the page (section 1, `previewRenderer`).
  The worker's size on its own line is part 4's measurement.
- embed-Q19: the desktop application loads its pages over http(s) or a scheme that behaves like it;
  this part's Chromium tests serve their test page over `http://127.0.0.1` (Evidence 2).
- embed-Q20: the package name `markdown-okf-schema-studio-embed` is part 4's; nothing here names it.
- Griller's rulings R1 to R10 (`02-answers.md`) are applied where they touch this part: R1
  (section 1, `previewRenderer`), R2 (section 2), R4 (section 3), R5 (sections 3, 4 and 7), R6
  (section 8), R7 (section 4), R9 (sections 6 and 10), R10 (section 10).

## What changes

### 1. A new host layer, `src/host-web/`

- A new folder `src/host-web/`, the browser host, beside `src/host-vscode/` and `src/host-memory/`.
  It may import `core`, `host-api`, `session` and `host-memory`, and the DOM; it imports no `vscode`,
  no Node built-in and no `src/page/` module (the page code reaches it as the JavaScript asset
  modules `embed-page` builds). It starts from `src/host-memory/` (`memoryDocumentStore.ts`,
  `memoryFileSystem.ts`, `memoryHostPorts.ts`, and part 1's `endpointRenderer.ts`), which today is
  only complete enough for tests (`test/host-memory/memoryHostSession.test.ts` builds it with
  `as unknown as HostServices`).
- `.dependency-cruiser.cjs`: `HOSTS` and the layer rules name `src/host-web/` with the imports above,
  and a rule keeps every other layer from importing it. No entry is added to the exception list
  (constitution, section 2).
- `CONTRIBUTING.md`, "Architecture": a row for `src/host-web/` in the layer table.
- File-size ratchet: every new file stays under 800 lines (constitution, section 2).
- `createWebHost(...)` returns a complete `HostServices`, with no cast:
  - `capabilities`: `undo: true`, `save: false`, `processes: false`, `watch: false`,
    `editorPairing: false`, `trust: false`.
  - `documents`: one document, the one `createStudio` shows (section 4), with its own undo history
    (section 5). Its `save` resolves at once with nothing written: the application saves from
    `onChange`.
  - `files` (the `FileSystem` port) over the application's `files` (section 2); `schemaFiles`:
    absent, so the session uses part 1's preloaded schema files over `files` (R2); `paths`: section 2.
  - `settings`: the defaults of the settings registry (`src/core/configuration/settingsRegistry.ts`),
    never changed; `onDidChange` never fires. `settingScopes`: absent.
  - `workspace`: one folder, the project root; `trusted: true`; `findFiles` as in section 2.
  - `ui`: section 7. `navigation`: section 4 (`onOpen`). `theme`: section 4 (`setTheme`).
  - `vcs`: no repository (Git is out of scope); `processes`: refuses every run; `watcher` and
    `linkedTargets`: watches that never fire (the application tells changes through `setText` and
    `refresh`); `diagnostics`: a sink that keeps nothing; `editors`: none; `logger`: the browser
    console.
  - `previewRenderer`: part 1's `endpointRenderer.ts` over a `blob:` worker. The worker's code is the
    text module of the render worker that part 2 emits (a row of its asset table and index, R1):
    the web host loads that module, makes a `Blob` and an object URL of its text and starts a
    classic `Worker` from it (the request's CSP allows `worker-src blob:`). One worker is shared by
    every instance of the window's JavaScript realm (request, "Conditions": "Several instances share
    one engine, and MyST rendering runs in a worker"); it starts at the first `createStudio`, with
    KaTeX and the code highlighter inside it (embed-Q18), and stops when the last instance is
    disposed or when a render is aborted (part 1's renderer restarts it at the next render).
- The VS Code host (`src/host-vscode/`) is not changed by this section.

### 2. The application's files: `read`, `list`, `url`, optional `find`

The API's `files` object (request, "Expected API" and "Contract"):

```ts
interface StudioFiles {
  read(path: string): Promise<string | null>;
  list(dir: string): Promise<{ name: string; type: "file" | "directory" }[]>;
  url(path: string): Promise<string | null>;
  find?(pattern: string, limit: number): Promise<string[]>;
}
```

- Paths given to the application are POSIX and relative to the project root: no leading `/`, no
  `.` or `..` segment, no backslash. The web host maps them to internal absolute paths below a fixed
  root of its own and back.
- No path outside the root is ever asked. A reference that resolves outside it (a link, an image, an
  include, a schema) is treated as missing, with the Studio's existing missing-target behaviour; the
  application's `files` is not called for it. No file is ever written: the `FileSystem` port's writes
  reject, and the features that write a file (pasting an image, HTML export) are out of scope and
  hidden (section 7).
- A `.comments.json` path is never passed to `read` or `list` (embed-Q4): the web host answers it as
  missing without calling the application.
- `read` resolving `null` means the file does not exist; a rejection means it exists and cannot be
  read as text. The Studio never reads bytes: `readFile` encodes the text as UTF-8. Reads are cached
  per instance until `refresh()`.
- `list` answers `readDirectory` and the `stat` of folders; the web host never walks the project with
  it.
- `stat` of a file (`src/core/files/fileSystem.ts`, `FileStat`): from the cached `read` of that file;
  `kind` file, `size` the UTF-8 byte length of the text, `mtimeMs` the instance's refresh generation
  (a counter that `refresh()` increases), so part 1's preload sees a changed schema at `refresh()` and
  never before (R2). A `null` read makes `stat` reject with the not-found error that
  `isFileNotFound` recognises. `realpath` returns the path; `isSymbolicLink` is false.
- The `FileSystem` port's optional `homeFolder` and `caseInsensitivePaths` (part 1, area 4) are left
  unset: no home folder, case-sensitive paths.
- A `$ref` to an existing file outside the schema folder is refused as in VS Code (R2); the web host
  adds no rule of its own.
- `paths` (`HostPaths`, `src/host-api/hostPaths.ts`, answered from the host's model as part 1's doc
  says): `canonicalPath` normalises the path (no disk to ask); `sourceExists` is true for the shown
  document, and for any other path true only when a `read` or `list` of this instance has seen it;
  `userName` returns the `userName` option of `createStudio` (section 4), or `undefined`.
- `workspace.findFiles` (links by name in `src/session/features/links.ts`, `.bib` files in
  `src/session/bibScan.ts`): with `find`, the search is handed to it with the pattern and the limit,
  and its results outside the root are dropped. Without `find`, only the document's folder is
  searched, through one `list` of that folder.
- `url` gives the address of an image or a media file: a short-lived `http(s)` or `data:` URL, used
  only in `img`, `video` and `audio`, never fetched by the Studio. The web host's `AssetResolver`
  gives the page builder (`src/session/webview.ts`, `resourceUri`) a stable placeholder per path,
  and the web panel puts the URL of `url()` in its place before the page shows it. A `null` answer
  shows the missing-image state. When the page reports that one of these elements failed to load,
  the web host asks `url()` again once for that path and gives the page the new URL (an expired URL
  recovers; a second failure stays a broken image).
- The page's Content-Security-Policy (part 2's inline mode of `src/core/security/csp.ts`) gets, for
  images and media, the origins of the URLs `url()` returned, and `data:`; it never uses `'self'`
  (request, "Conditions"). A URL whose origin the loaded page does not allow yet makes the panel
  load the page again (a new `srcdoc`) rather than patch it.

### 3. Three modes: `readonly`, `limited`, `readwrite`

- `createStudio` takes `mode: "readonly" | "limited" | "readwrite"`; `studio.setMode(mode)` changes it
  at run time. An omitted `mode` means `readwrite` (R5). `readOnly` and `setReadOnly` of the request
  do not exist (embed-Q5).
- `readwrite`: the Studio as in a VS Code Studio tab: the Edit button is there and enabled, edit mode
  and every editor work, within the out-of-scope list.
- `limited`: VS Code's reading (preview) mode without the Edit button (embed-Q9, embed-Q17): the Edit
  button is absent, and the reader cannot enter edit mode by any way (no shortcut, no saved edit mode
  restored). Every write gesture reading mode already offers works: task list checkboxes, radio
  buttons, comments (add, reply, resolve, delete, stored in the Markdown), and the others reading
  mode offers today.
- `readonly`: no write gesture at all. The Edit button is absent (embed-Q17), checkboxes and radio
  buttons do not change, the comment threads stored in the Markdown are shown but cannot be created,
  answered, resolved or deleted, and undo and redo do nothing.
- The session enforces the mode; the page is not trusted for it. The page-message gate
  (`src/session/pageMessages.ts`) holds one table that classifies every page-to-host message type of
  `PAGE_TO_HOST_VALIDATORS` (`src/core/protocol/pageToHost.ts`) as:
  - no write (for example `previewReady`, `previewScroll`, `previewState`, `previewLink`,
    `previewThemeModeChanged`, `previewCopyText`): allowed in every mode;
  - a reading-mode write, a type reading mode sends today (for example `previewCheckboxToggle`, the
    comment and thread messages): allowed in `limited` and `readwrite`;
  - an edit-mode message, a type only edit mode sends (for example `previewEditModeChanged` entering
    edit mode, `previewEditOpen`, `previewEditSave`, `previewEditCancel`, `previewFrontmatterSave`,
    `previewFindReplace`): allowed in `readwrite` only (R4).
  A refused message is answered with an error the page already knows how to show, and nothing is
  applied. A new message type with no entry in the table fails a unit test (Evidence 1), so a future
  type cannot slip through unclassified. The page also shows the refused controls as unavailable or
  hides them.
- The mode is a session value (an edit policy on `PreviewSession`, set by the host). The VS Code host
  always sets `readwrite`, so the extension behaves as today. The initial mode is in the page's boot
  context, so the Edit button never shows for a moment in `limited` or `readonly`. A change of mode
  reaches a loaded page through a new host-to-page message of `src/core/protocol/hostToPage.ts`,
  validated like the others, and does not reload the page.
- In `limited` and `readonly`, the stored edit mode (`markdownOkfSchemaStudio.editMode`,
  `src/session/workspaceChoices.ts`) is neither read nor written.
- A change from `readwrite` to another mode while edit mode is on (embed-Q11): the Studio first writes
  the typed text of the open block, with the flush of section 4 (`onChange` if the text changed),
  then leaves edit mode and applies the new mode. `setMode` returns a promise that resolves once the
  new mode applies. What `setMode` does when the flush bound is exceeded is open question 3.

### 4. The public API: `createStudio`

The public module is `src/host-web/index.ts` (part 4 packages it; names are free per the request, the
ones below are this specification's). It is a thin entry (R7): it exports `createStudio` and the
API's types, and its `createStudio` loads the rest (`src/host-web/webStudio.ts`, the web host,
session and core) by a dynamic `import()` at the first call. Importing it creates no iframe, no
worker, no listener.

```ts
const studio = await createStudio(container, {
  path: "docs/guide.md",       // POSIX, relative to the project root
  text,
  mode: "readwrite",           // "readonly" | "limited" | "readwrite"; omitted: "readwrite"
  theme: "dark",               // "light" | "dark"
  userName: "Ada",             // optional: comment author, else "Anonymous"
  files,                       // section 2
  onChange(text) {},           // full text; the application saves it itself
  onOpen(target) {},           // a followed link: { file, line? } or { url }
});
studio.setText(text);
studio.setTheme(theme);
await studio.setMode(mode);
studio.refresh();
await studio.dispose();
```

- `createStudio` creates the iframe (`sandbox="allow-scripts"`, no `allow-same-origin`, content
  through `srcdoc` assembled by part 2's `assembleStandalonePage`) inside `container`, the web host,
  a `PreviewManager` and one session for `path`, and resolves once the page shows the document (as
  `requestDocument` does today, LIFE-003).
- The page assets (runtime, styles, KaTeX styles and fonts, each engine, the render worker's text)
  come from part 2's index module: one dynamic `import()` per asset, only when the page or the worker
  needs it. `src/host-web/index.ts` imports that index through one module specifier,
  `@studio/embed-page-assets`, declared for TypeScript in `src/host-web/` and resolved by the build
  step of section 10; `webStudio.ts` receives the asset lookup as a parameter, so unit tests give it
  fakes.
- `onChange(text)`: called with the whole text after every change the Studio made to the document
  (an edit, a checkbox, a comment, an undo, a redo), never for a `setText`. The application saves it.
- `onOpen(target)`: `navigation.showDocument` of a file below the root calls it with
  `{ file, line? }` (POSIX relative path, 1-based line when the link names one); `openExternal` calls
  it with `{ url }`. The Studio never navigates the iframe or the window itself.
- `userName`: the author of a new comment; absent or empty, "Anonymous" (through
  `src/core/comments/author.ts`, `resolveAuthor`; the web host has no Git or OS name).
- `setText(text)`: the document changed elsewhere.
  - The same text as the current one: nothing happens.
  - Otherwise the new text replaces the document as a change made outside the preview, which the
    session already handles: a change that does not touch the open block editor moves it
    (`trackOutsideChange`, `src/session/features/blockEdits.ts`). The undo history is cleared
    (embed-Q12): the application's text is the reference.
  - On a conflict with an edit in progress (the change touches the open editor, or reaches a final
    save not yet written), the edit is kept, the incoming text is held, and a notice in the page offers
    to reload. Nothing is overwritten silently. "Reload" replaces the document with the held text,
    closes the editor and clears the undo history (embed-Q12); until then the Studio keeps its own
    text and `onChange` keeps reporting it.
- `setTheme(theme)`: the host theme kind, through the theme contract of `embed-page`. The reader's
  own preview theme mode (forced white, cream, dark) still applies on top of it, as in VS Code.
- `refresh()`: forgets the cached reads and URLs, increases the refresh generation (section 2) and
  renders again, so images, schemas and linked files are read again (as `refreshActive` does in VS
  Code).
- The flush. `dispose()`, `setMode` (section 3) and Ctrl/Cmd+S write the block being edited through
  one session call that targets this instance's session whatever has the focus: it posts
  `previewSaveCommand` to that page and waits for its answer, bounded by `FLUSH_WAIT_MS`
  (`src/core/preview/flushWait.ts`). It does not go through `PreviewManager.runSaveCommand`, which
  acts only on the focused preview (`panel.active`). A page that is not ready or cannot be reached
  has nothing to flush. The VS Code save command keeps its behaviour.
- `dispose()` (embed-Q15): no input is lost. The flush runs; the last `onChange` is emitted if the
  text changed; then the session, the iframe and the host's listeners go, and the promise resolves.
  When the page does not answer within the bound, `dispose()` rejects with an error naming the
  cause ("The Studio could not write the text being edited."), and the instance stays as it was,
  usable, its typed text kept; the application may call `dispose()` again. A `dispose()` while
  another is running returns the same promise; after a resolved `dispose()`, another resolves at
  once and every other method does nothing. Disposing one instance never stops the worker or engines
  another instance uses.
- Keys (R5). The page reports a `keydown` it did not consume, with its key, code and modifiers. The
  web host:
  - applies the Studio's document keys first: undo and redo (section 5), taken by the Studio and not
    handed back;
  - Cmd/Ctrl+S (embed-Q16): runs the flush, emits `onChange` if the text changed, then hands the key
    back;
  - hands every other key back: it dispatches a new `keydown` (`KeyboardEvent`, bubbling, same key,
    code and modifiers) on `container`. It is a synthetic event (`isTrusted` false): the
    application's listeners hear it, and it triggers no browser action of its own. The Studio does
    not call `preventDefault` on a key it does not handle, so the browser treats the original key in
    the frame as it would without the Studio.

### 5. Undo and redo

VS Code provides them today: a text box being edited has its own undo (CR 119, `editUndo` /
`editRedo`, BLOCK-003), and the document's undo is VS Code's own.

- The text box undo stays as it is, in every host.
- The web document store keeps an undo history of the document: each `applyEdits` is one step, so a
  block being typed gives one step per autosave, as `workspace.applyEdit` records them in VS Code
  today (embed-Q13); an edit with `ownUndoStep` is always its own step. Undo and redo fire
  `onDidChange` with `reason: "undo"` / `"redo"`, as `src/host-vscode/documents.ts` reports VS Code's,
  so the session's outside-change handling (`src/session/hostEvents.ts`) treats them as it does in VS
  Code.
- Keys, when no text box of the page is being edited: Cmd/Ctrl+Z undo; Cmd+Shift+Z, Ctrl+Y and
  Ctrl+Shift+Z redo, the bindings of `package.json` for `editUndo` / `editRedo`. In `readonly` they do
  nothing and are not handed back.
- A new edit after an undo drops the redo steps. `setText` and the conflict Reload clear the history
  (embed-Q12). The history belongs to the instance and ends with it.

### 6. Preferences in the host page's `localStorage`

- The `KeyValueStore` port (`src/host-api/keyValueStore.ts`) of the web host keeps the reader's
  choices (theme mode, view preferences, palette mode, collapsed descriptions, the keys of
  `src/session/workspaceChoices.ts`) in the `localStorage` of the application's window, under the
  existing `markdownOkfSchemaStudio.` keys, so they survive a reload (embed-Q7). The sandboxed iframe
  has an opaque origin, so the storage is the window's, not the page's.
- Every read and write is guarded: when `localStorage` is missing, refuses, or is full, the values are
  kept in memory for the instance and the Studio works as usual, with no message.
- The page's own saved state (the webview state of VS Code) goes through the parent (R9): part 2's
  frame transport posts it in its `kind: "state"` envelope; the web host keeps the last one in memory
  per instance and writes it into the `data-studio-page-state` element at the next full load of that
  instance's page.

### 7. Messages, confirmations, file pickers, clipboard and hidden buttons

The `HostUi` port (`src/host-api/hostUi.ts`) has a browser answer, or the button that needs it is
hidden (request, "Contract"):

- `showInformation`, `showWarning`, `showError`: a notice inside the page (Studio's own message area,
  light and dark, keyboard reachable). `showWarning` with actions shows one button per label and
  resolves to the chosen label, or `undefined` when the notice is closed. This covers the existing
  warnings (link resolution, flush refusals, the "Copy text" action of `detachedEdits.ts`, the
  comments warnings) and the `setText` conflict notice (section 4).
- `confirm`: a modal question inside the page, with the confirm label and Cancel.
- `pickFile` (image and link pickers, `src/session/features/hostRequests.ts`): a picker inside the
  page built on `list` (browse from the document's folder, below the root only) and `find` (a search
  field, only when `find` is given). The extension filters of `PickFileOptions` apply. Cancel resolves
  `undefined`. Picked files are `local: true`.
- `readClipboard` / `writeClipboard`: the clipboard of the application's window
  (`navigator.clipboard`). A refusal rejects, and the existing failure answers show: the existing
  "Could not copy." message for a copy (R5), the existing paste refusal for a paste. Copy and paste of
  selected text inside an editor keep the browser's own clipboard events in the page.
- Hidden in the web host, from the toolbar and from the status pages: Export to HTML
  (`data-sphinx-preview-export`, `pickSaveFile`), the Problems link (`showProblems`), the anchor
  button (scroll sync with a text editor, `data-sphinx-preview-anchor`), the Git changes and
  side-by-side buttons (`data-sphinx-preview-diff-toggle`, `data-sphinx-preview-sbs-toggle`), and every
  entry of the out-of-scope features (paste an image, Open as Text). The page builder takes the set of
  hidden controls from the host, so the VS Code page is unchanged.
- New messages these need (notice, notice answer, confirm, picker listing and choice, mode, key
  hand-back, asset failure, flush answer if the existing save request does not serve) are added to
  `src/core/protocol/hostToPage.ts` and `src/core/protocol/pageToHost.ts` with validators, are
  classified in the gate's table (section 3), and the session ignores them from the VS Code page as it
  ignores any message it does not expect.

### 8. Requirements (okfreq)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change", "Benches") first.

- A new StRS "Embed the Studio in a web application" (embed-Q14, approved by the owner as a use
  case), created with `okfreq new … --lifecycle proposed` in the `lifecycle-sync` scope, never
  `draft` (R6, `project.guidelines.md`): a web application shows and edits one Markdown file with the
  Studio, text in, changes out. `### Main paths` with at least: S1 open, edit, `onChange`, undo; S2
  `setText` during an edit, notice, reload; S3 a mode change at run time (`readwrite` to `limited` to
  `readonly`); S4 `dispose` then a new `createStudio`.
- The bench exception for that StRS (approved in embed-Q14, R6): its acceptance is not in real VS
  Code but in this part's Chromium tests, so in the same commit:
  - `scripts/check-marker-companions.mjs`: `ACCEPTANCE_OUTSIDE_VSCODE` gains the new StRS id, and
    `ACCEPTANCE_OUTSIDE_DIRS` gains `test/host-web`; the doc comment of rule 5 names it;
  - `requirements/guidelines/project.guidelines.md`, "Benches": the exception list names the new StRS
    (the web application) and `test/host-web`; the two change together, as that section requires;
  - the Chromium tests of Evidence 2 carry `@accepts_req <StRS-ID>#S1` to `#S4`, one path per test.
  Part 4 moves or adds that acceptance to the sample-application scenarios (R6).
- New SwRS, created with `okfreq new … --lifecycle proposed`, derived from it, each with its
  `@implements_req` at the code and a `@tests_req` at each test:
  - `lifecycle-sync`: `createStudio` shows the document; nothing loaded before the first call;
    `onChange` after every Studio change and never after `setText`; `setText` with the same text does
    nothing; `setText` conflict notice and reload; `refresh` reads again; `dispose` emits the last
    text and resolves, or rejects and keeps the instance past the flush bound; `onOpen` for a file and
    for a URL; preferences kept in `localStorage`, memory when refused; a key not handled is handed
    back as a synthetic `keydown`; Ctrl/Cmd+S writes the open block then hands the key back.
  - `trust-security`: no path outside the root is asked; the session refuses, per mode, the messages
    of the gate's table; the page CSP lists the `url()` origins and no `'self'`; the iframe sandbox and
    `srcdoc`.
  - `block-editing`: document undo and redo in the web host, one step per autosave, keys, the redo
    steps dropped after a new edit, the history cleared by `setText`; the three modes and what each
    offers; no Edit button and no edit mode in `limited`; a mode change during an edit writes the text
    first.
  - `review-annotations`: `.comments.json` is never read by the web host; comment author from
    `userName`, else "Anonymous".
  - `rendering-core`: an image URL from `url()`, asked again once after a load failure;
    `find` absent: only the document's folder is searched; copy and paste through the application's
    clipboard, "Could not copy." when it refuses.
- Existing SwRS keep their text: the VS Code behaviour does not change. A marker that moves with code
  moves in the same commit.
- `just requirements-update` run and its generated files committed; a dated entry in
  `requirements/tiers/log.md`.

### 9. Glossary

`.agents/glossary/common.md`: "web host", "read-only mode", "limited mode", "read-write mode"
(what each mode offers, as in section 3), "hand back a key" (the synthetic `keydown` of section 4).

### 10. Build, checks and CI scope

- Browser check (part 1's `tsconfig.browser.json` and `scripts/check-browser-build.mjs`, run by
  `just check-browser` inside `just check`): `src/host-web/` joins the type-check's includes, and the
  bundle check also bundles `src/host-web/index.ts` with `@studio/embed-page-assets` resolved, failing
  on any Node built-in, `process`, `Buffer` or `require` there too.
- Build step shared by this part's Chromium tests and part 4: a new `scripts/web-host-bundle.mjs`,
  run by a new npm script `bundle:web-host` (after `bundle`, which builds part 2's
  `out/embed/page/` modules). It bundles `src/host-web/index.ts` with esbuild, `platform: "browser"`,
  ESM with code splitting, the options it shares with `scripts/page-bundle.mjs` and part 1's browser
  check (`mystPatchPlugin`, the `js-yaml` shim, the `node:path` and `lazyModules` aliases), and an
  alias of `@studio/embed-page-assets` to part 2's built index `out/embed/page/index.js`; output in
  `out/embed/host/`, which `.vscodeignore` already keeps out of the VSIX (`out/embed/**`, part 2,
  R8). It exports its options (`webHostBundleOptions`) so part 4's `scripts/embed-package.mjs` builds
  from the same entry and the same asset lookup. The Chromium tests read `out/embed/host/` built at
  the head under test, never a copy; `npm run test:breakout`'s preparation runs `bundle:web-host`.
- `package.json`: `test:unit` adds `host-web` to its glob; `test:breakout` lists the new Chromium
  tests of `test/host-web/`, so the `visual` job runs them with `STUDIO_REQUIRE_CHROMIUM=1` and they
  cannot skip silently.
- `scripts/visual-scope-paths.txt`: adds `src/host-web/`, `test/host-web/` and
  `scripts/web-host-bundle.mjs`, so a pull request that changes them runs the visual jobs
  (`test/build/visualScope.test.ts` proves the list).
- No new CI job: the Chromium tests run in the existing `visual` jobs (`ci.guidelines.md` applies to
  any justfile change). `CHANGELOG.md` and the commit types follow `pull-request.guidelines.md` and
  the commit guidelines (R9): the feature is announced by part 4.
- Overlap with backlog item 544 (Copilot canvas, R10): both change `HOSTS` in
  `.dependency-cruiser.cjs`, the `test:unit` glob of `package.json` and CI lines; whichever lands
  second rebases and keeps both entries.

## Host and mode matrix

| Host | Mode | Edit button | Edit mode | Reading-mode writes (checkbox, radio, comments) | Undo/redo of the document | Out-of-scope buttons |
| --- | --- | --- | --- | --- | --- | --- |
| VS Code | (always `readwrite`, no API) | as today | as today | as today | VS Code's, as today | shown, as today |
| Web | `readwrite` (also when `mode` is omitted) | shown, enabled | yes | yes | web store, keys of section 5 | hidden |
| Web | `limited` | absent | refused in the session | yes | web store, keys of section 5 | hidden |
| Web | `readonly` | absent | refused in the session | no (refused in the session) | none | hidden |

## Out of scope

- The package, its name, `.d.ts`, licences, release and measured sizes (the render worker's on its
  own line), the sample application with the request's CSP and no CORS, and its Vite dev-server smoke
  scenario: part 4.
- What parts 1 and 2 deliver: the browser build of core and session, the preloaded `SchemaFiles`,
  `HostPaths`' doc, the browser path module, the worker-capable MyST engine and `endpointRenderer.ts`,
  the self-contained page, its frame transport, assembler, asset modules (the render worker's text
  module included), engines, fonts and theme contract.
- For the first version (request): pasting an image, Git, PlantUML with Java, side-by-side source and
  preview, HTML export.
- Showing or writing `.comments.json` threads (embed-Q4).
- Proving Firefox and Safari (embed-Q6); a real Electron run (Chromium over http stands for it,
  embed-Q19).
- Any change of the VS Code extension's behaviour.

## Evidence

Run in the CR's worktree after `just dev`. While this specification was written no build, test or
browser ran (the machine was being measured). Each new test fails on the code before the change
(constitution, section 3).

1. Unit tests, `test/host-web/` (in the `test:unit` glob), on Node with fakes of the application's
   `files` that record every call:
   - the web document store: undo, redo, one step per `applyEdits`, the redo steps dropped after a new
     edit, the history cleared by `setText`, `reason` of the change events, `ownUndoStep`;
   - the files adapter: a path with `..`, a leading `/` or one resolved outside the root is never
     passed to `read`, `list`, `url` or `find`; a `.comments.json` path is never passed to `read` or
     `list`; `null` and rejection of `read`; `stat` of a file (size, `mtimeMs` from the refresh
     generation, not-found for `null`); the cache and `refresh`; `findFiles` with `find` and, without
     it, one `list` of the document's folder only; no write reaches the application;
   - `paths`: `sourceExists` true for the shown document; `userName` from the option;
   - the `localStorage` store with a working storage, a throwing one and a missing one;
   - the mode gate: the test reads `PAGE_TO_HOST_VALIDATORS` from the shipped
     `src/core/protocol/pageToHost.ts` and fails on any type the gate's table does not classify; for
     every type, a session in `readonly` applies no edit to the document; in `limited`, every
     edit-mode type is refused (edit mode cannot be entered, an edit save applies nothing) while a
     checkbox toggle and a new comment are applied; in `readwrite`, nothing is refused;
   - the flush: `dispose()` with a page that answers emits the last `onChange` and resolves; with a
     page that never answers, it rejects after `FLUSH_WAIT_MS` and the instance still works; the flush
     reaches the instance's page when another panel has the focus;
   - keys: Ctrl+Z / Ctrl+Y are taken; Ctrl+S flushes, then hands the key back; another key is handed
     back;
   - `createWebHost` type-checks as `HostServices` with no cast; importing `src/host-web/index.ts`
     loads nothing else until `createStudio` is called.
2. Chromium tests, `test/host-web/*InChromium.test.ts`, on the `test/page/chromiumPage.ts` pattern
   (`launch`, in `test:breakout`, `STUDIO_REQUIRE_CHROMIUM=1` in the `visual` job): a test page served
   over `http://127.0.0.1` by a local `node:http` server in the test (embed-Q19; a real origin, so
   `localStorage` works) loads `out/embed/host/` built at the head under test and creates a
   `createStudio` instance over in-memory files with latency, in an iframe `sandbox="allow-scripts"`
   filled through `srcdoc`. The tests carry `@accepts_req` for S1 to S4 of the new StRS:
   - S1: open, edit a block, `onChange` with the full text; Ctrl+Z then Ctrl+Y outside the text box
     undo and redo the document, one step per autosave;
   - S2: `setText` with the same text (no change, no `onChange`), with a change elsewhere (the open
     editor moves), with a change in the open block (notice; the typed text stays; Reload shows the
     new text and Ctrl+Z then changes nothing);
   - S3: `setMode` from `readwrite` with typed text in an open block (the text arrives in `onChange`
     before the promise resolves), to `limited` (Edit button absent, a checkbox toggles, a comment is
     added in the Markdown), to `readonly` (Edit button absent, nothing changes the text);
   - S4: `dispose()` with typed text not yet saved emits it in the last `onChange`, then a new
     `createStudio` in the same container works;
   - a link to a file below the root calls `onOpen({ file, line })`, an `https:` link
     `onOpen({ url })`, a link leaving the root is shown unavailable and calls nothing;
   - a relative image whose first URL fails loads with the second `url()` answer;
   - keys: a key the Studio does not use reaches a listener on `container` as a `keydown` with the
     same key and modifiers and `isTrusted` false; a browser shortcut (Ctrl+P) pressed in the frame
     reaches the listener the same way, and the Studio did not prevent its default in the frame;
     Ctrl+S with typed text emits `onChange`, then the listener hears the key;
   - clipboard, with the clipboard permissions granted to the context: the copy button of a code
     block puts its text in the window's clipboard, read back with `navigator.clipboard.readText()`;
     a paste in a text box being edited inserts text written to the clipboard beforehand; with the
     permissions refused, the copy button shows "Could not copy.";
   - a reload of the test page keeps a preference (the preview theme mode).
3. The VS Code extension is unchanged: the existing unit, contract, integration and visual suites pass
   without a changed assertion; the VS Code page carries no new visible control; the VSIX file list
   (`scripts/unpack_vsix.py`) equals the one built from `embed-page`'s head.
4. `just check` (boundaries with the new layer and no new exception, file sizes, unused exports, the
   browser check with `src/host-web/`, the marker placement with the new bench exception),
   `just requirements-lint`, and `just preflight` pass (constitution, section 4; on Windows the static
   and security stages, CI runs the others). The visual jobs run: this part changes paths of
   `scripts/visual-scope-paths.txt` (`src/session/`, `src/core/`, and the new `src/host-web/`,
   `test/host-web/`).

## Questions for the Chief of Staff

1. Part 2's asset table: R1 gives part 2 the render worker's text module, and this part also needs
   `@studio/embed-page-assets` to resolve to part 2's built index `out/embed/page/index.js`. The
   current `embed-page` specification lists neither the worker row nor that index path by name;
   confirm both land in `embed-page`, or this part's build step adds the worker row.
2. Part 4's scenario 5 says the Edit button is "absent or disabled" in `limited`; embed-Q17 rules it
   absent. Part 4's specification should follow.
3. `setMode` during an edit whose flush exceeds the bound (embed-Q11 says write first, embed-Q15
   covers only `dispose()`): should `setMode` reject and keep `readwrite`, the typed text kept, as
   `dispose()` does (proposed: nothing is lost and the application learns it), or apply the new mode
   and leave the text that did not arrive to the existing detached-edit recovery ("Copy text",
   `detachedEdits.ts`), as VS Code does when leaving edit mode with a page that does not answer?
