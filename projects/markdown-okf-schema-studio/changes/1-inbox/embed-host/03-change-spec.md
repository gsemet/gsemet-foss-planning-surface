# Embeddable Studio 3/4: web host, createStudio and three modes

## Goal

A web application (React and Vite, also shipped as an Electron app) shows and edits one Markdown
file with the Studio as it would with any text editor: text in, changes out. The files live on a
remote server and are read asynchronously. This part delivers the browser host and the public API,
`createStudio(container, options)`. The application implements no `HostServices` port, provides no
settings and does not speak the page protocol (request, "Expected API").

Part 3 of 4 of "Make the Studio embeddable in a web application". The stack runs in this order:
`embed-core` (core and session build for the browser, `SchemaFiles` and `paths` usable
asynchronously, MyST rendering able to run in a worker), `embed-page` (the self-contained page in a
`sandbox="allow-scripts"` iframe filled through `srcdoc`, injectable transport, engines and fonts as
JavaScript, the theme contract), this part, then `make-the-studio-embeddable-in-a-web-appl` (the
package, its release and the sample application). This part builds on what the first two deliver and
does not redo it. Like every part, it keeps the behaviour of the VS Code extension unchanged and
passes review on its own (intent).

## Decisions this specification carries

From [02-answers.md](02-answers.md), each one applied below:

- embed-Q1: draw.io, Excalidraw and the built-in PlantUML are in the first version. The web host
  renders PlantUML with the built-in engine only (`capabilities.processes` false), as
  `src/session/features/plantUml.ts` already does for such a host.
- embed-Q2: this CR is part of the stack that absorbs `browser-capable-host` (issue 413); the
  standalone harness becomes the sample application of part 4, not of this part.
- embed-Q3: this part is item (3): web host, `createStudio`, undo and redo.
- embed-Q4: `.comments.json` threads are not shown. The web host never reads a sidecar file, and the
  API gives the Studio no way to write one. Comments are those stored in the Markdown.
- embed-Q5 and embed-Q9: three modes replace the request's `readOnly` / `setReadOnly`: `readonly`,
  `limited`, `readwrite`, changeable at run time (section 3).
- embed-Q6: Chromium (Electron, Chrome, Edge) is the browser this part proves; nothing blocks Firefox
  or Safari, and nothing claims them.
- embed-Q7: preferences survive a reload, kept in the host page's `localStorage`, with nothing asked
  of the application (section 6).
- embed-Q8: the API is experimental. This part writes its contract in the API's doc comments; the
  release notes and the publication belong to part 4.
- embed-Q10: specified for the running batch, batch-14.

## What changes

### 1. A new host layer, `src/host-web/`

- A new folder `src/host-web/`, the browser host, beside `src/host-vscode/` and `src/host-memory/`.
  It may import `core`, `host-api`, `session` and `host-memory`, and the DOM; it imports no `vscode`,
  no Node built-in and no `src/page/` module (the page code reaches it as the injected JavaScript
  `embed-page` provides). It starts from `src/host-memory/` (`memoryDocumentStore.ts`,
  `memoryFileSystem.ts`, `memoryHostPorts.ts`), which today is only complete enough for tests
  (`test/host-memory/memoryHostSession.test.ts` builds it with `as unknown as HostServices`).
- `.dependency-cruiser.cjs`: `HOSTS` and the layer rules name `src/host-web/` with the imports above,
  and a rule keeps every other layer from importing it. No entry is added to the exception list
  (constitution, section 2).
- `CONTRIBUTING.md`, "Architecture": a row for `src/host-web/` in the layer table.
- File-size ratchet: every new file stays under 800 lines (constitution, section 2).
- `createWebHost(...)` returns a complete `HostServices`, with no cast:
  - `capabilities`: `undo: true`, `save: false`, `processes: false`, `watch: false`,
    `editorPairing: false`, `trust: false`.
  - `documents`: one document, the one `createStudio` shows (section 4), with its own undo history
    (section 5).
  - `files` (the `FileSystem` port), `schemaFiles` and `paths`: over the application's `files`
    (section 2), in the asynchronous or preloaded form `embed-core` gives these ports.
  - `settings`: the defaults of the settings registry (`src/core/configuration/settingsRegistry.ts`),
    never changed; `onDidChange` never fires. `settingScopes`: absent.
  - `workspace`: one folder, the project root; `trusted: true`; `findFiles` as in section 2.
  - `ui`: section 7. `navigation`: section 4 (`onOpen`). `theme`: section 4 (`setTheme`).
  - `vcs`: no repository (Git is out of scope); `processes`: refuses every run; `watcher` and
    `linkedTargets`: watches that never fire (the application tells changes through `setText` and
    `refresh`); `diagnostics`: a sink that keeps nothing; `editors`: none; `logger`: the browser
    console.
  - `previewRenderer`: MyST rendering in a `blob:` worker, built from the worker code `embed-core`
    makes able to run there, one worker shared by every instance of the page's JavaScript realm
    (request, "Conditions": "Several instances share one engine, and MyST rendering runs in a
    worker").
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
- `read` resolving `null` means the file does not exist; a rejection means it exists and cannot be
  read as text. The Studio never reads bytes. Reads are cached per instance until `refresh()`.
- `list` answers `readDirectory` and `stat` of folders; the web host never walks the project with it.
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
- The page's Content-Security-Policy allows, for images and media, the origins of the URLs `url()`
  returned, and `data:`; it never uses `'self'` (request, "Conditions"). A URL whose origin the
  loaded page does not allow yet makes the panel load the page again (a new `srcdoc`) rather than
  patch it.

### 3. Three modes: `readonly`, `limited`, `readwrite`

- `createStudio` takes `mode: "readonly" | "limited" | "readwrite"`; `studio.setMode(mode)` changes it
  at run time. `readOnly` and `setReadOnly` of the request do not exist (embed-Q5).
- `readwrite`: the Studio as in a VS Code Studio tab: the Edit button is there and enabled, edit mode
  and every editor work, within the out-of-scope list.
- `limited`: VS Code's reading (preview) mode without the Edit button (embed-Q9): the reader cannot
  enter edit mode by any way (button absent, no shortcut, no saved edit mode restored), and every
  write gesture reading mode already offers works: task list checkboxes, radio buttons, comments
  (add, reply, resolve, delete, stored in the Markdown), and the others reading mode offers today.
- `readonly`: no write gesture at all. The Edit button is absent, checkboxes and radio buttons do not
  change, the comment threads stored in the Markdown are shown but cannot be created, answered,
  resolved or deleted, and undo and redo do nothing. The page shows these controls as unavailable or
  hides them; the session also refuses, in its page-message gate (`src/session/pageMessages.ts`),
  every page message that would apply an edit to the document, answers it with an error the page
  already knows how to show, and applies nothing. The page is not trusted for this: the refusal holds
  even if the page sent the message.
- The mode is a session value (an edit policy on `PreviewSession`, set by the host). The VS Code host
  always sets `readwrite`, so the extension behaves as today. The initial mode is in the page's boot
  context, so the Edit button never shows for a moment in `limited` or `readonly`. A change of mode
  reaches a loaded page through a new host-to-page message of `src/core/protocol/hostToPage.ts`,
  validated like the others, and does not reload the page.
- In `limited` and `readonly`, the stored edit mode (`markdownOkfSchemaStudio.editMode`,
  `src/session/workspaceChoices.ts`) is neither read nor written. A change from `readwrite` to another
  mode while edit mode is on leaves edit mode; what happens to an editor open at that moment is open
  question 1.

### 4. The public API: `createStudio`

The API lives in `src/host-web/createStudio.ts` (part 4 packages it; names are free per the request,
the ones below are this specification's):

```ts
const studio = await createStudio(container, {
  path: "docs/guide.md",       // POSIX, relative to the project root
  text,
  mode: "readwrite",           // "readonly" | "limited" | "readwrite"
  theme: "dark",               // "light" | "dark"
  userName: "Ada",             // optional: comment author, else "Anonymous"
  files,                       // section 2
  onChange(text) {},           // full text; the application saves it itself
  onOpen(target) {},           // a followed link: { file, line? } or { url }
});
studio.setText(text);
studio.setTheme(theme);
studio.setMode(mode);
studio.refresh();
await studio.dispose();
```

- `createStudio` creates the iframe (`sandbox="allow-scripts"`, no `allow-same-origin`, content
  through `srcdoc`) inside `container`, the web host, a `PreviewManager` and one session for `path`,
  and resolves once the page shows the document (as `requestDocument` does today, LIFE-003).
  Nothing is loaded before the first call.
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
    (`trackOutsideChange`, `src/session/features/blockEdits.ts`).
  - On a conflict with an edit in progress (the change touches the open editor, or reaches a final
    save not yet written), the edit is kept, the incoming text is held, and a notice in the page offers
    to reload. Nothing is overwritten silently. "Reload" replaces the document with the held text and
    closes the editor; until then the Studio keeps its own text and `onChange` keeps reporting it.
    What a reload does to the undo history is open question 3.
- `setTheme(theme)`: the host theme kind, through the theme contract of `embed-page`. The reader's
  own preview theme mode (forced white, cream, dark) still applies on top of it, as in VS Code.
- `refresh()`: forgets the cached reads and URLs and renders again, so images, schemas and linked
  files are read again (as `refreshActive` does in VS Code).
- `dispose()`: no input is lost. The page is asked to write the block being edited (the flush of the
  save command, `runSaveCommand`, with its bounded wait `FLUSH_WAIT_MS`); the last `onChange` is
  emitted if the text changed; then the session, the iframe and the host's listeners go, and the
  promise resolves. A second `dispose()` resolves at once. Every method called after `dispose()`
  does nothing. Disposing one instance never stops the shared worker or engines another instance
  uses.
- Keys the Studio does not handle are handed back to the application: the page reports a `keydown`
  it did not consume; the web host first applies the Studio's own document keys (section 5; Cmd/Ctrl+S
  writes the open block, then emits `onChange` if the text changed), and otherwise gives the key to
  the application (mechanism: open question 2).

### 5. Undo and redo

VS Code provides them today: a text box being edited has its own undo (CR 119, `editUndo` /
`editRedo`, BLOCK-003), and the document's undo is VS Code's own.

- The text box undo stays as it is, in every host.
- The web document store keeps an undo history of the document: each `applyEdits` is one step, and an
  edit with `ownUndoStep` is always its own step (the granularity of the block editor's autosaves is
  open question 4). Undo and redo fire `onDidChange` with `reason: "undo"` / `"redo"`, as
  `src/host-vscode/documents.ts` reports VS Code's, so the session's outside-change handling
  (`src/session/hostEvents.ts`) treats them as it does in VS Code.
- Keys, when no text box of the page is being edited: Cmd/Ctrl+Z undo; Cmd+Shift+Z, Ctrl+Y and
  Ctrl+Shift+Z redo, the bindings of `package.json` for `editUndo` / `editRedo`. They are taken by
  the Studio, not handed back. In `readonly` they do nothing.
- A new edit after an undo drops the redo steps. The history belongs to the instance and ends with
  it.

### 6. Preferences in the host page's `localStorage`

- The `KeyValueStore` port (`src/host-api/keyValueStore.ts`) of the web host keeps the reader's
  choices (theme mode, view preferences, palette mode, collapsed descriptions, the keys of
  `src/session/workspaceChoices.ts`) in the `localStorage` of the application's window, under the
  existing `markdownOkfSchemaStudio.` keys, so they survive a reload (embed-Q7). The sandboxed iframe
  has an opaque origin, so the storage is the window's, not the page's.
- Every read and write is guarded: when `localStorage` is missing, refuses, or is full, the values are
  kept in memory for the instance and the Studio works as usual, with no message.
- The page's own saved state (the webview state of VS Code) is kept in memory per instance, through
  the transport of `embed-page`.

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
  (`navigator.clipboard`). A refusal rejects, and the existing failure answers show ("Could not
  copy.", the paste refusal). Copy and paste of selected text inside an editor keep the browser's own
  clipboard events in the page.
- Hidden in the web host, from the toolbar and from the status pages: Export to HTML
  (`data-sphinx-preview-export`, `pickSaveFile`), the Problems link (`showProblems`), the anchor
  button (scroll sync with a text editor, `data-sphinx-preview-anchor`), the Git changes and
  side-by-side buttons (`data-sphinx-preview-diff-toggle`, `data-sphinx-preview-sbs-toggle`), and every
  entry of the out-of-scope features (paste an image, Open as Text). The page builder takes the set of
  hidden controls from the host, so the VS Code page is unchanged.
- New messages these need (notice, notice answer, confirm, picker listing and choice, mode, key
  hand-back, asset failure) are added to `src/core/protocol/hostToPage.ts` and
  `src/core/protocol/pageToHost.ts` with validators, and the session ignores them from the VS Code
  page as it ignores any message it does not expect.

### 8. Requirements (okfreq)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change") first.

- A new StRS, created with `okfreq new`, in the `lifecycle-sync` scope: a web application shows and
  edits one Markdown file with the Studio, text in, changes out. `### Main paths` with at least:
  S1 open, edit, `onChange`, undo; S2 `setText` during an edit, notice, reload; S3 a mode change at
  run time (`readwrite` to `limited` to `readonly`); S4 `dispose` then a new `createStudio`. It is
  `draft` until the owner approves it.
- New SwRS, created with `okfreq new`, derived from it, each with its `@implements_req` at the code
  and a `@tests_req` at each test:
  - `lifecycle-sync`: `createStudio` shows the document; `onChange` after every Studio change and
    never after `setText`; `setText` with the same text does nothing; `setText` conflict notice and
    reload; `refresh` reads again; `dispose` emits the last text and resolves; `onOpen` for a file
    and for a URL; preferences kept in `localStorage`, memory when refused; a key not handled is
    handed back.
  - `trust-security`: no path outside the root is asked; `readonly` refuses every write message in
    the session; the page CSP lists the `url()` origins and no `'self'`; the iframe sandbox and
    `srcdoc`.
  - `block-editing`: document undo and redo in the web host, keys, and the redo steps dropped after a
    new edit; the three modes and what each offers; no edit mode in `limited`.
  - `review-annotations`: `.comments.json` is never read by the web host; comment author from
    `userName`, else "Anonymous".
  - `rendering-core`: an image URL from `url()`, asked again once after a load failure;
    `find` absent: only the document's folder is searched.
- Existing SwRS keep their text: the VS Code behaviour does not change. A marker that moves with code
  moves in the same commit.
- `just requirements-update` run and its generated files committed; a dated entry in
  `requirements/tiers/log.md`.

### 9. Glossary

`.agents/glossary/common.md`: "web host", "read-only mode", "limited mode", "read-write mode"
(what each mode offers, as in section 3), "hand back a key".

## Host and mode matrix

| Host | Mode | Edit button | Reading-mode writes (checkbox, radio, comments) | Undo/redo of the document | Out-of-scope buttons |
| --- | --- | --- | --- | --- | --- |
| VS Code | (always `readwrite`, no API) | as today | as today | VS Code's, as today | shown, as today |
| Web | `readwrite` | shown, enabled | yes | web store, keys of section 5 | hidden |
| Web | `limited` | absent | yes | web store, keys of section 5 | hidden |
| Web | `readonly` | absent | no (refused in the session too) | none | hidden |

## Out of scope

- The package, its `.d.ts`, licences, release and size, and the sample application with the
  request's CSP and no CORS: part 4.
- What parts 1 and 2 deliver: the browser build of core and session, the asynchronous or preloaded
  `SchemaFiles` and `paths`, the worker-capable MyST engine, the self-contained page, its transport,
  engines, fonts and theme contract.
- For the first version (request): pasting an image, Git, PlantUML with Java, side-by-side source and
  preview, HTML export.
- Showing or writing `.comments.json` threads (embed-Q4).
- Proving Firefox and Safari (embed-Q6).
- Any change of the VS Code extension's behaviour.

## Evidence

Run in the CR's worktree after `just dev`. While this specification was written no build, test or
browser ran (the machine was being measured).

1. Unit tests, `test/host-web/` (added to the `test:unit` glob of `package.json`), on Node with fakes
   of the application's `files`:
   - the web document store: undo, redo, the redo steps dropped after a new edit, `reason` of the
     change events, `ownUndoStep`;
   - the files adapter: a path with `..`, a leading `/` or one resolved outside the root is never
     passed to `read`, `list`, `url` or `find`; `null` and rejection of `read`; the cache and
     `refresh`; `findFiles` with `find` and, without it, one `list` of the document's folder only;
     no write reaches the application;
   - the `localStorage` store with a working storage, a throwing one and a missing one;
   - the readonly gate: for every page-to-host message type of `PAGE_TO_HOST_VALIDATORS`
     (`src/core/protocol/pageToHost.ts`), read from the shipped list, a session in `readonly` applies
     no edit to the document; in `limited`, edit mode cannot be entered and a checkbox toggle and a
     new comment are applied;
   - `createWebHost` type-checks as `HostServices` with no cast.
2. Chromium tests, `test/host-web/*InChromium.test.ts`, on the `test/page/chromiumPage.ts` pattern
   (run with `STUDIO_REQUIRE_CHROMIUM=1` in the `visual` job): a test page creates a `createStudio`
   instance over in-memory files with latency, in an iframe `sandbox="allow-scripts"` filled through
   `srcdoc`, with the page code of the build under test (not a copy):
   - open, edit a block, `onChange` with the full text; Ctrl+Z then Ctrl+Y outside the text box undo
     and redo the document;
   - `setText` with the same text (no change, no `onChange`), with a change elsewhere (the open editor
     moves), with a change in the open block (notice; the typed text stays; Reload shows the new text);
   - `setMode`: `readwrite` to `limited` (Edit button gone, a checkbox toggles, a comment is added in
     the Markdown) to `readonly` (nothing changes the text);
   - a link to a file below the root calls `onOpen({ file, line })`, an `https:` link
     `onOpen({ url })`, a link leaving the root is shown unavailable and calls nothing;
   - a relative image whose first URL fails loads with the second `url()` answer;
   - a key the Studio does not use reaches the application;
   - `dispose()` with typed text not yet saved emits it in the last `onChange`, then a new
     `createStudio` in the same container works;
   - a reload of the test page keeps a preference (the preview theme mode).
3. The VS Code extension is unchanged: the existing unit, contract, integration and visual suites pass
   without a changed assertion; the VS Code page carries no new visible control.
4. `just check` (boundaries with the new layer and no new exception, file sizes, unused exports),
   `just requirements-lint`, and `just preflight` pass (constitution, section 4). The visual jobs
   run: this part changes paths of `scripts/visual-scope-paths.txt` (`src/page/`, `src/core/preview/`).

## Questions for the Chief of Staff

1. Mode change during an open editor: when `setMode` leaves `readwrite` while a block editor holds
   typed text, should the Studio write that text first (as Cmd/Ctrl+S does, no input lost) and then
   leave edit mode, or refuse the change until the editor is closed? Proposed: write it first.
2. Key hand-back: how does the application receive a key the Studio does not handle: a `keydown`
   dispatched on `container` (bubbling, so the application's own listeners hear it unchanged), or an
   `onKey(event)` option of `createStudio`? Proposed: the dispatched `keydown`, since the request's
   API has no key callback.
3. Undo after a `setText`: does a `setText` (and a Reload of the conflict notice) clear the undo
   history, or become one more step the reader can undo? Proposed: clear it, since the application's
   text is the truth and an undo would bring back text the application replaced.
4. Undo granularity of a block edit: the block editor autosaves every 400 ms while typing. Is the
   document's undo one step per autosave (as VS Code's `workspace.applyEdit` records them today), or
   one step per editing of a block, from opening to closing?
5. Default mode: when `mode` is omitted, `readwrite` (the request's `readOnly: false`) or `readonly`?
   Proposed: `readwrite`.
6. Boundary with parts 1 and 2: this specification puts in part 3 the `blob:` worker of MyST rendering
   (`previewRenderer`), the page's notice, confirm and picker UI, the hiding of host-less buttons, and
   the `url()` placeholders and CSP origins. If the specifications of `embed-core` or `embed-page`
   already take any of them, which part keeps it?
7. Clipboard: in the sandboxed iframe, `navigator.clipboard` of the application's window may be
   refused for the copy buttons. Is the existing failure message ("Could not copy.") enough, or should
   the copy buttons be hidden when the browser refuses the clipboard?
