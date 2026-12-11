# CR-596 investigation: web host, createStudio and three modes

Round 0 of 3. Read only: I changed no worktree file and ran no build, test or check (the worktree has
no `node_modules` and no `out/`), so nothing below is a measured result. Every size and line count is
from reading the files at the base head (part 2, CR-595).

Specification: `03-change-spec.md` of this CR (sections 1 to 10, "Open questions: None").
Rules read: `.agents/constitution.md`, `AGENTS.md`.

## 1. Files and entry points

### 1.1 The contract the new host must meet (read, not changed)

- `src/host-api/index.ts` (`HostServices`) and its ports: `hostUi.ts`, `documentStore.ts`,
  `capabilities.ts`, `previewPanel.ts`, `assetResolver.ts` (`inlineBundles?: true` already exists),
  `keyValueStore.ts`, `hostPaths.ts`, `navigation.ts`. `createWebHost` must satisfy `HostServices`
  with no cast.
- `src/host-memory/`: `memoryDocumentStore.ts` (164 lines, no undo, no `reason`, synchronous
  `applyEdits`), `memoryHostPorts.ts` (paths, render queues, linked targets), `endpointRenderer.ts`
  (`createEndpointRenderer(files, startWorker): PreviewRenderer`), `browserRenderWorker.ts` (worker
  entry). The web host reuses these; it does not copy them.
- `src/session/`: `previewManager.ts` (715 lines, 85 under the 800-line cap), `sessionFactory.ts`,
  `previewSession.ts` (195), `pageMessages.ts` (312, `PAGE_MESSAGE_GATES` and the dispatcher),
  `webview.ts` (345; page builder, inline vs URL assets, CSP choice, boot context),
  `workspaceChoices.ts` (stored `markdownOkfSchemaStudio.editMode`), `hostEvents.ts` (565;
  `onDocumentChanged`, `refreshPreview`, `noteOutsideChange`, `onThemeChanged`),
  `features/blockEdits.ts` (665), `blockEditState.ts`, `editWaits.ts`.
- `src/core/protocol/`: `hostToPage.ts` (612), `pageToHost.ts` (472), `pageToHostMessages.ts` (537),
  `bootContext.ts`, `framePage.ts` (`FRAME_CHANNEL`). `src/core/security/csp.ts`
  (`createStandaloneContentSecurityPolicy(nonce, sources)`), `src/core/preview/standalonePage.ts`
  (`assembleStandalonePage`), `previewToolbar.ts` (static toolbar string), `flushWait.ts`
  (`FLUSH_WAIT_MS = 1500`), `src/page/frameTransport.ts`.
- Build and checks: `scripts/embed-page-assets.mjs`, `check-browser-build.mjs`, `page-bundle.mjs`,
  `tsconfig.browser.json`, `visual-scope-paths.txt`, `check-marker-companions.mjs`,
  `check-boundaries.mjs`, `.dependency-cruiser.cjs`, `package.json` scripts, `.vscodeignore`
  (already excludes `out/embed/**`), `scripts/package-content-allowlist.txt`.

### 1.2 New files (smallest set)

`src/host-web/` (one concern per file, each well under 800 lines):

| File | Job |
|---|---|
| `index.ts` | Thin public entry: exports `createStudio` and its option and handle types only. |
| `webStudio.ts` | `createStudio(container, options)`: builds the iframe panel, the host, the manager; returns `setText`, `getText`, `setMode`, `refresh`, `dispose`, `onOpen`... |
| `webHost.ts` | `createWebHost(...)`: assembles `HostServices` from the web ports and `host-memory` parts. |
| `webDocumentStore.ts` | Document store with undo and redo (one step per `applyEdits`, `reason` undo or redo), history cleared by `setText` and the conflict Reload. |
| `webFiles.ts` | `StudioFiles` adapter (`read`, `list`, `url`, optional `find`), POSIX relative paths, root confinement, `.comments.json` never asked; preloaded `SchemaFiles`, `mtimeMs` as refresh generation. |
| `webPanel.ts` | `iframe sandbox="allow-scripts"` with `srcdoc` from `assembleStandalonePage`; frame transport; the `AssetResolver` (inline bundles, image and media origins for the CSP, the `url()` retry). |
| `webUi.ts` | `HostUi` answers in the page: notice, confirm, picker. |
| `webPreferences.ts` | `KeyValueStore` over `localStorage` with in-memory fallback. |

Session and protocol (round 1): new files beside `previewSession.ts`, for example
`src/session/studioMode.ts` (mode table and policy) and `src/core/protocol/modes.ts` (mode type,
validators), rather than growing `previewManager.ts`.

Build: `scripts/web-host-bundle.mjs` (esbuild, `webHostBundleOptions` exported so a test can reuse
it), npm script `bundle:web-host`, output `out/embed/host/`.

Tests: `test/host-web/*` (unit), the Chromium acceptance tests (in the same style as
`test/page/standaloneFrameHarness.ts`, which already builds the asset modules into a temporary folder
and serves a host page over http).

### 1.3 Existing files that change (smallest edits)

- `src/session/pageMessages.ts`: complement `PAGE_MESSAGE_GATES` with a mode classification table
  (each page message type is classified as allowed in readonly, limited, readwrite), checked by an
  exhaustive test so a new message type cannot be added without a class.
- `src/session/previewSession.ts` (195): the mode and edit policy (stored edit mode ignored in limited
  and readonly; the Edit control absent).
- `src/session/previewManager.ts` (715): one small addition only, an instance-targeted flush call.
  `runSaveCommand` flushes the focused panel only, which the web host (several embeds in one page)
  cannot use. Put any logic in a new session file.
- `src/core/protocol/bootContext.ts`, `hostToPage.ts`, `pageToHost.ts`, `pageToHostMessages.ts`:
  the mode in the boot context and a host-to-page mode message; new messages for notice, confirm,
  picker, key hand-back, asset failure and flush answer, each with a validator. `hostToPage.ts` (612)
  and `pageToHostMessages.ts` (537) have room, but check the 800 cap after the additions.
- `src/core/preview/previewToolbar.ts` and the page side: the toolbar is a static string; hidden
  controls the host supplies and the absent Edit button need a page-side switch driven by the boot
  context (not a second toolbar string).
- `src/host-vscode/`: always sets readwrite, so VS Code behaviour is unchanged (no new visible
  control).
- `.dependency-cruiser.cjs`: add `host-web` to the `HOSTS` regex and to the rules that list hosts
  (`host-vscode-not-to-page-or-other-hosts`, `session-not-to-page-or-hosts`, `page-not-to-host`),
  plus a new rule: host-web may import `core`, `host-api`, `session` and `host-memory` only, and
  never `vscode`, `page` or Node. `CONTRIBUTING.md` Architecture table gets the row; the glossary
  (`.agents/glossary/common.md`) gets the new terms.
- `package.json`: `bundle:web-host`; the new tests in the `test:unit` glob and in `test:breakout`.
- `scripts/visual-scope-paths.txt`: add `src/host-web/`, `test/host-web/`,
  `scripts/web-host-bundle.mjs`.
- `scripts/check-browser-build.mjs` and `tsconfig.browser.json`: include `src/host-web`.
- `scripts/check-marker-companions.mjs` (bench exception, see risks) and
  `requirements/guidelines/project.guidelines.md` "Benches".
- `requirements/`: new StRS and SwRS, markers, `tiers/log.md` entry.

## 2. The smallest change

1. Add a mode (readonly, limited, readwrite) to the session as data, not as scattered `if`s: one
   classification table of page messages, one boot-context field, one host-to-page message for
   `setMode`, and a flush before a mode change. VS Code always passes readwrite.
2. Add the host ports the page cannot get in a browser (notice, confirm, picker, key hand-back, asset
   failure, flush answer) as protocol messages, each validated.
3. Add `src/host-web/` as a thin host over existing ports and `host-memory` pieces: web document
   store with undo and redo, a files adapter, localStorage store, an iframe panel and `createStudio`.
4. Build it as an ES module bundle for a browser (`out/embed/host/`), and prove it in Chromium over
   `http://127.0.0.1`.

Not part of it (per the spec's out of scope): anything beyond the API the spec lists. I found no
need to touch `src/core/render` or the renderers.

## 3. Risks

Every value derived from a changed size or value is a candidate for stale copies. Search by the old
value before closing each item (I list what I found by reading; the coder must also grep).

1. **File size.** `previewManager.ts` is 715 lines and `hostToPage.ts` 612, `blockEdits.ts` 665. Put
   mode logic in new session files; check `just check` (file size ratchet: 800 in `src`, 1500 in
   `test`) after each round.
2. **`setText` needs a multi-hunk line diff.** One replaced range always conflicts with an open block
   that sits between two changes; the spec expects the open block to survive an outside change that
   does not touch it. Reuse an existing diff helper if there is one (not read: check
   `src/core/` first; I did not find one in the files I read).
3. **Conflict detection for an open but untyped editor.** `lock.pageEditorOpen` only knows the
   `editId`; the block range must be recorded at `handleEditOpen` (in `features/blockEdits.ts` /
   `blockEditState.ts`) so `trackOutsideChange` and `keepTextOnOutsideChange` can tell whether a
   `setText` hits it. This touches code with existing tests: re-run them.
4. **`ownUndoStep` is nearly vacuous** for the web store: every `applyEdits` is already a step, so a
   check written against it passes before and after. Write the undo test against the observable
   result (text after undo, `reason`, history cleared by `setText`).
5. **`@studio/embed-page-assets`.** The generated asset module is imported through a specifier that
   tsc does not resolve without a `declare module`, and dependency-cruiser's `not-to-unresolvable`
   rule flags it. The fix is either a path alias in `tsconfig` and the cruiser config, or a
   documented exception for this one specifier. A rule exception is something the project forbids
   without the owner's word: prefer the alias; if only an exception works, report it, do not add it.
6. **Layering.** `host-web` must be added to `HOSTS` and to every rule that enumerates hosts, or
   `host-memory-is-a-thin-host` and the "not to other hosts" rules stay silent about it. The new
   rule must also forbid Node built-ins (`fs`, `path`, `os`).
7. **Marker blocks hold at most 3 IDs** (`@implements_req`, `@tests_req`, `@accepts_req`); a new file
   carrying more needs a split. The new StRS must be `proposed` in the lifecycle-sync scope, not
   `approved`. A requirement id added here and by another branch is checked by
   `just requirements-ids-check`.
8. **Bench exception in three places.** If the Chromium acceptance tests are "benches", the regex in
   `check-marker-companions.mjs`, its dirs and `project.guidelines.md` "Benches" must change
   together. Read `requirements/guidelines/project.guidelines.md` first (I did not read it).
9. **New tests must be listed** in the `test:unit` glob and in `test:breakout`, or they never run in
   CI (a test that is not run proves nothing). `visual-scope-paths.txt` must list the new paths so a
   PR changing only them still runs the visual jobs. CR-544 also edits `HOSTS` and the `test:unit`
   glob: expect a rebase conflict there, not a content conflict.
10. **Shared render worker.** The `blob:` worker is created once and shared by every `createStudio`
    instance in a page; `dispose` of one must not stop the others. Test two embeds.
11. **CSP.** The standalone policy takes image and media origins from the document's `url()`s and has
    no `'self'`. A rejected image must come back as an asset failure message and be retried once
    through `url()`; a test must show the blocked case, not only the allowed one.
12. **Keys handed back** as a synthetic `KeyboardEvent` (`isTrusted` false) dispatched on
    `container`: a host listener that checks `isTrusted` will ignore them; document it.
13. **Sandbox and storage.** The frame has an opaque origin: no `localStorage` inside it. Preferences
    must live in the host page (`webPreferences.ts`) and reach the page through the boot context or a
    message. In-memory fallback must be tested (storage can throw in a sandboxed host page).
14. **VS Code unchanged.** No new visible control, no change in the VSIX file list. `out/embed/**` is
    already excluded by `.vscodeignore`, so this CR ships no new VSIX file; the CoS note O-42 (CR-599
    VSIX allowlist) is therefore a verification point only: compare the file list of
    `scripts/unpack_vsix.py` to the part-2 head's. Do not edit
    `scripts/package-content-allowlist.txt` unless that comparison shows a new file.
15. **Not read, to confirm before round 1 starts:** `hostRequests.ts`, `links.ts`, `rendering.ts`,
    the page-side `hostHandlers.ts`, `pageInput.ts`, `editMode.ts`, `blockEditor.ts`,
    `test/page/chromiumPage.ts` (read the first 80 lines only), `core/comments/author.ts`, the
    requirements guidelines, and any existing diff helper.
16. **Windows.** `just preflight` on Windows runs the static and security stages only; Chromium jobs
    run in CI. Say so in the PR rather than claim a local pass.

## 4. Questions only the user can answer

None blocking. One point to report, not to ask: risk 5, if an alias does not work and only a
dependency-cruiser exception would, that needs the owner's word.

## 5. Evidence plan

- **Kind of change:** a feature (new host and new public API) plus a protocol change that must leave
  VS Code behaviour unchanged.
- **What shows it before and after:**
  - Unit tests that fail on the base head: the mode gate classification (exhaustive over every page
    message type), the document store (undo, redo, `reason`, history cleared), the files adapter
    (POSIX paths, confinement, `.comments.json` never asked), `setText` diff and conflict, flush
    before a mode change, key hand-back, localStorage fallback.
  - A Chromium run over `http://127.0.0.1` against the built `out/embed/host/` for S1 to S4 of the
    spec, plus `onOpen`, the image `url()` retry, keys, clipboard and the stored reload preference.
    The test output (pass lines) is the evidence; it fails when the bundle is absent.
  - The outputs of `just check`, `just check-browser`, `just requirements-lint` and
    `just preflight` (static and security stages on Windows).
  - The VSIX file list equal to the part-2 head's.
- **Technique:** run each new test once on the base head code with the implementation reverted or
  absent (it must fail for the stated reason), then on the change (pass); keep the two outputs.
- **Screenshots:** optional and secondary. If any, follow the project's screenshot guideline; no image
  shows the username or the home folder (floor rule 8).
- **Cannot be shown:** Firefox and Safari, a real Electron run, and the CI-only jobs (integration,
  acceptance, perf, stress) from a Windows machine.

## 6. Proposed split into 3 coder rounds

Each round ends green on `just check` and leaves the VS Code behaviour unchanged.

**Round 1: session and protocol foundation (no browser code).**
- Mode type, classification table and enforcement in `pageMessages.ts`, exhaustive test.
- Boot-context mode, host-to-page mode message, flush before a mode change, instance-targeted flush.
- New protocol messages with validators: notice, confirm, picker, key hand-back, asset failure,
  flush answer. Page-side handling, hidden-control set, absent Edit button.
- Stored edit mode skipped in limited and readonly; VS Code host always readwrite.
- Block range recorded at `handleEditOpen` (risk 3).
- Boundaries (`HOSTS`, the new host-web rule, the `@studio/embed-page-assets` decision, risk 5),
  `CONTRIBUTING.md` row, glossary.

**Round 2: `src/host-web/`.**
- Web document store with undo and redo, files adapter and `findFiles`, localStorage store, `HostUi`
  answers, iframe panel and `AssetResolver` (CSP origins, `url()` retry), shared worker lifecycle,
  `createWebHost`, `createStudio` (`setText` diff, conflict, Reload, `setMode`, `refresh`, `dispose`,
  `onOpen`, keys, clipboard, `userName`), thin `index.ts`.
- `test/host-web/*` unit tests, listed in the `test:unit` glob.

**Round 3: build, Chromium acceptance, requirements.**
- `scripts/web-host-bundle.mjs`, `bundle:web-host`, browser-build check extended, `package.json` and
  `visual-scope-paths.txt` edits.
- Chromium tests S1 to S4 and the extras, listed in `test:breakout`.
- StRS (`proposed`), SwRS, markers, bench exception (three places), `just requirements-update`,
  log entry.
- VSIX file-list comparison, `just preflight`.

If round 2 proves too large, move the `createStudio` surface (`setText` diff, conflict, keys,
clipboard) to the start of round 3 and the bundle script to the end of round 2; the order of the
three stays.
