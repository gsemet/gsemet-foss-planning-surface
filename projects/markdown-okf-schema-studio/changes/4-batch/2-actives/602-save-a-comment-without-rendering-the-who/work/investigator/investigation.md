# CR-602 investigation: save a comment without rendering the whole document again

Read-only investigation of the worktree `batch-14-CR-602` (base: the branch of CR-601). Nothing was
run, built or changed there. File and function names come from reading the code; no line numbers are
promised after CR-600/CR-601 land more changes.

## 1. Files and entry points

### Host: where a comment action meets the document change

| What | Where | Role for this CR |
|---|---|---|
| `changeDocument` and the handlers `handleCreate`, `handleReply`, `handleResolve`, `handleDelete`, `handleRetarget`, `moveToDocument` | `src/session/features/comments.ts` (725 lines, ratchet 800) | The seam. Each handler plans edits, calls `editDocument`; the thread list goes out through `post` / `tell` (`previewComments`, addressed with `documentId`, `revisionOfStage(stage)`, `requestId`). New code goes to a new module, not here. |
| `editDocument(documents, preview, plan)`, `postedDocumentThreads`, `placedTargetBlock`, `planCodeRetarget` | `src/session/features/documentComments.ts` (156) | Runs the plan, checks the revision, then `applyWrittenEdits(documents, current, edits, { ownUndoStep: true })`. The classifier is called from here, with the text before, the edits and the thread id. |
| `applyWrittenEdits`, `revisionOfStage`, `currentPreviewDocument` | `src/session/sessionDocuments.ts` | Applies edits as one undo step; revision of the stage. |
| `onDocumentChanged(event)` -> `refreshPreview` | `src/session/hostEvents.ts` (565) | Runs `noteOutsideChange`, `clearLineMarkersOf`, `scroll.shiftAnchorsForEdits`, `comments.shiftForEdits`, then queues the render. A thread-only claim must make `refreshPreview` skip `rendering.refreshPreviewDocument` for a matching preview only; the other steps stay. |
| `DocumentStore.applyEdits` / `isApplying` / `onDidChange` | `src/host-api/documentStore.ts`, `src/host-memory/memoryDocumentStore.ts`, `src/host-vscode/documents.ts`, `src/host-web/webDocumentStore.ts` (not read) | Event order differs: the memory store advances the revision, sets `applying` and fires the change event synchronously inside `applyEdits`, then resolves; VS Code wraps the edit in `track(id, ...)`. The claim must be registered before `applyEdits` is called and consumed by the event, not by the promise. |
| `showPreview`, `pageHasStage`, `refreshPreviewDocument`, `onReady`, `handleQueueState` | `src/session/features/rendering.ts` (636) | Preconditions "page loaded and ready for the stage it shows" and "no render pending" come from here and from the page state. |
| `assignWebviewHtml`, `postContentPatch`, `reloadFullDocument`, `armContentPatchFallback`, `noteContentPatchReport` | `src/session/features/pageDocument.ts` (406) | The 2 s wait to reuse; the places that assign the record as a full page. |
| `CONTENT_PATCH_ACK_TIMEOUT_MS`, page state (`assignedRequestId`, `readyRequestId`, `patchedRequestId`, `insidePatchRequestId`, `recordKeepsLoadedNonce`) | `src/session/features/pageLoadState.ts` (135) | A thread update in flight must be a state of its own (see risk 5). |
| `PreviewSession`, `SessionProbe` (`renderedStages`, `contentPatches`, `htmlAssignments`), `stage`, `webview`, `postToPage` | `src/session/previewSession.ts` | The record of the shown page (`preview.webview`: html, description, nonce, diagnostics) and `RenderStage` (`sourceText`, `activeDocumentRevision`, `diagnostics`, `dependencies`, `sourceOrigins`, `requestId`). |
| `PAGE_MESSAGE_GATES`, `PageMessageDispatcher` (`handlePageState`, `reportsReloadedDocument`) | `src/session/pageMessages.ts` (379) | Two new entries, gate `own-id`. |
| `MODE_CLASS` table | `src/session/modeGate.ts` | Typed by the protocol union: a new page message does not compile until classified. Both new messages are `read` (this is the "no write" of the web host: modes are enforced in the session, shared by both hosts). |
| `matchesCurrent` | `src/session/previewManager.ts` | Document, revision, request id check. |
| `publish` (Problems entries from `diagnostic.line`) | `src/session/features/diagnostics.ts` | Reads diagnostic lines (risk 4). |

### Core

- New pure module `src/core/comments/threadOnlyChange.ts` (name free), beside `inFileThreads.ts` (452),
  `inFilePlacement.ts` (566), `inFileMove.ts` (101), `inFileFormat.ts`, `inFileSource.ts`.
- `src/core/protocol/hostToPage.ts` (724): add `PreviewThreadChangeMessage` with the `rules` entry
  (addressed to the shown render: `render` addressing, `revision` and `requestId` of the shown render,
  `newRevision` apart) and the `accepts` check. Near the 800 ratchet: a second file for the payload
  types is probably needed.
- `src/core/protocol/pageToHost.ts` (498) and `pageToHostMessages.ts`: validators and types of
  `previewThreadChangeApplied` and `previewThreadChangeRefused` (the list at `pageToHostMessages.ts:246`
  and `PAGE_TO_HOST_VALIDATORS`). `test/session/previewManager.test.ts` pins the count of page message
  types (59 now): it becomes 61.
- Seeds to reuse, not to copy blindly: `comparable` in `inFilePlacement.ts` (the equality the spec says
  is not enough), `REMOVED_ATTRIBUTES` and its prefixes in `src/core/export/exportContent.ts` (a list
  of source-line attributes written by hand), `convertThreadMarkers` in
  `src/core/render/commentMarkers.ts` (marker element: `span` or `div`, `hidden`,
  `data-okf-comment-<kind>`, `noSourceLine`).

### Page

- `src/page/features/hostHandlers.ts` (124): `hostMessages.on("previewThreadChange", ...)` next to
  `previewContentPatch` and `previewComments`.
- `src/page/features/contentPatch.ts`: `applyAcceptedPatch` is the model for the steps after applying
  (context `revision`, `data-sphinx-preview-document-version`, `data-sphinx-preview-request-id`,
  confirmation, scroll map and edit-mode refresh). The thread update is a smaller sibling, not a patch.
- `src/page/modules/commentThreads.ts`, `commentPlacements.ts` (`setThreads`, REVIEW-224 diffing):
  places the threads; reused as is.
- `src/page/features/mappedBlocks.ts` (stateless), `scrollCore.ts` (`parseMappings`, `measure`,
  `layout`, `anchorMap`, `state.anchor`), `src/page/modules/lineTops.ts` (`measureLineTops`): what
  holds source lines after a patch.

### The smallest change that meets the spec

1. A classifier (core, pure) from `(textBefore, edits, kind, threadId, placement info)` to
   `"not thread-only"` or `{ lineMap, removeMarkers, addMarkers, whitespace, blankRuns }`.
2. `editDocument` registers a one-shot claim on the session before `applyEdits`; `onDocumentChanged`
   consumes it for each preview that qualifies (spec section 2, definition), updates the stage text and
   revision, posts `previewThreadChange` plus the thread list, and arms the existing 2 s wait. Other
   previews and every failed precondition render as today.
3. The page handler renumbers, adds and removes markers, sets the revision, calls `setThreads`, remaps
   its line state and confirms (or refuses with no change).
4. Two page messages, one host message, their gates and mode entries.
5. Requirements, tests E1 to E8, changelog.

Cheapest design for the page record (the one place the spec leaves open): keep `preview.webview`'s
page description true for the shell and mark its content as stale-by-one-update, rather than
renumbering 8.5 MB of HTML on the host. See risk 1.

## 2. Risks

Each risk names what to search for and what to do.

1. **The record the next content patch is planned from.** `planContentPatch(previous, next)` takes
   `string | PageDescription`. When both are descriptions it compares keys only and never reads the
   previous content, so the host can keep the old description for the content blocks that did not
   change. After a thread-only update the true page differs from the record in markers, line
   attributes and ids. A next patch computed from the stale record would then diff against a page that
   no longer matches, and the page-side morph would be told to keep blocks whose attributes are stale.
   Choices: (a) renumber the record's HTML on the host (8.5 MB at 2 MB of Markdown, in the path the CR
   removes, so it must be cheaper than the render it replaces and is probably not); (b) keep the record
   and a "stale, line map pending" marker: the next render renders first and plans against the real
   page by treating every line-bearing key as changed, or forces a full page. The spec's test is "gives
   what a full render of the new text gives" (E3). Recommend (b) with a rule that any full-page
   assignment (`reloadFullDocument`, `setPanelHtml`, `setStatus`, `reportsReloadedDocument`) renders the
   current text first. Decide with a test where a typed edit follows a thread-only update and the page
   equals a fresh render (E3 already asks for it).
2. **`reportsReloadedDocument` does not see a recreated webview.** The update keeps the request id, so
   a page that was recreated (reload, VS Code restore) after an update reports the same request id.
   Search `reportsReloadedDocument` and `assignedRequestId` users. A reload during the wait must end in
   today's fallback; the thread update needs its own pending state with the new revision.
3. **The runtime context carries the old revision.** The page's context script holds `revision`;
   `PageDescription.key` ignores the runtime-script text, so editing it is allowed, but the page must
   set `context.revision` and the two `data-sphinx-preview-*` attributes (as `applyAcceptedPatch`) or a
   later `previewComment` is refused as an older render (spec section 2, last bullet).
4. **Diagnostics and their lines.** `publish` (`features/diagnostics.ts`) builds Problems entries from
   `diagnostic.line`, and `formatStatusDiagnostic` prints `file:line:col`. A thread block shifts every
   line below it, so the stage's diagnostics are stale after a thread-only update. Either shift them by
   the line map (and republish) or say "not thread-only" when the stage has a line-bearing diagnostic
   below the first edit. Recommend: shift by the line map, with one test against a render; fall back to
   "not thread-only" for a diagnostic that sits inside the edited range.
5. **Included files.** `stage.dependencies` and `stage.sourceOrigins` map page lines to other files for
   an `{include}`. A shifted line map must apply only to blocks of the document itself
   (`data-sphinx-source-file` equal to the active file), not to included blocks. Simplest safe rule:
   `stage.dependencies` non-empty (or any origin not the document) is "not thread-only". Say which in
   the spec of the SwRS. Also check that a thread inside an included file cannot be created (it should
   not be).
6. **Line-bearing attributes the spec's pattern misses.** Searching the source for the writers of
   line-valued attributes gives this set, which is larger than `data-…-line`:
   `data-line`, `data-end-line`, `data-okf-line`, `data-okf-end-line`, `data-okf-marker-line`,
   `data-okf-marker-end-line`, `data-okf-footnote-line`, `data-okf-definition-line`,
   `data-okf-label-line`, `data-okf-picture-line`, `data-okf-picture-end-line`,
   `data-okf-frontmatter-end-line`, `data-myst-checkbox-line`, `data-myst-radio-line`,
   `data-sphinx-source-line`, `data-sphinx-source-end-line`. **And two that a regex on `-line"` does
   not catch: `data-okf-blank-runs` (the `line-endLine` pairs of `blankRunsMarker(text)`, appended to
   the content by `renderPreviewSource`, `src/core/render/renderPipeline.ts`) and
   `data-okf-blank-lines`.** The blank-run marker is a function of the new text, not a shift: a thread
   block adds or removes blank lines, so its runs can change without any `data-line` changing. It is
   the last element of the content, cheap to recompute from the new text (`shownBlankLines`), and the
   update must carry it. Not source lines, to leave alone: `data-myst-line-start`,
   `data-myst-emphasize-lines`, `data-myst-line-numbers`, `data-myst-line-digits`,
   `data-okf-code-line-numbers`, `data-line-number` (line inside a code block), `data-single-line`.
   Do not use a regex; make the classifier's attribute list a named table, and add a test that fails
   when the renderer writes a new attribute that changes with the line map and is not in the table
   (E2 on the real pipeline does this: it compares every attribute).
7. **Ids and references that hold a source line.** `src/core/render/mystGridToctree.ts`
   (`myst-tab-${setLine}-${index}`, `myst-tabpanel-${setLine}-${index}`, `aria-controls`,
   `aria-labelledby`) and `src/core/render/radioGroups.ts` (`myst-radio-${line}`,
   `myst-radio-group-${line}`, `${radioId}-label`, `data-myst-radio-line`). Renumbering the ids without
   the `aria-*` and `for` references breaks the accessibility tree and the tab and radio widgets. The
   page must renumber the ids and every attribute that names one (`aria-controls`, `aria-labelledby`,
   `for`, `href="#..."`). Search the old values in `src/page` and `src/core/render` by the id prefixes.
8. **Page state that holds source lines.** `scrollCore` `layout`, `anchorMap`, `state.anchor`,
   `parseMappings` results and the edit mode's handles, insert points and table row handles. After the
   update they must equal what a patch of the new page gives. Remap by the line map and re-measure
   only when REVIEW-224 S4 says so (study finding 4: `measure()` reads layout for every block; a
   re-measure at 2 MB is the cost this CR must not add back). Search `data-line` consumers in
   `src/page` (find, structural navigation, sticky headings).
9. **Event ordering.** A claim registered before `applyEdits` could be consumed by an event of another
   source (a typed edit arriving first, an undo). Bind the claim to the revision the edit produces and
   to `isApplying`; anything else renders as today. A second change during the wait is not thread-only
   (spec). Check the web host store's event order too: it was not read.
10. **Whitespace between tags.** `comparable` strips `>\s+<` and collapses blank lines, so the
    placement check cannot show the equality the spec needs. For a create the update must either carry
    the whitespace difference or say "not thread-only"; the second is always safe. First implementation:
    classify "thread-only" only when the render of the new text, minus markers, equals the shown text
    byte for byte except for line attributes and ids, which the placement check cannot show today.
    That needs the pipeline's own page, not `renderMyst`.
11. **The placement check dominates the host cost of a create, and the study's 500 ms is at risk.**
    `planNewThread` calls `renderMyst(source)` once ("before", `comparable`) and `renderMyst(after)` for
    each attempt, plus `readThreadSource` twice, `topLevelBlocks`, and a markdown-it render of the plain
    page twice. `documentComments.ts` renders again for a code retarget (`codesBeforeMarker`). These
    run at the host in the "Save to highlight" journey even when the final render is gone, and they
    explain part of the study's "unist visit 508 ms" and "comment anchoring 201 ms". At 500 kB the
    target may not be met by removing the page render alone. The spec allows a cheaper check "only if
    the target is not met without it": measure first (section 4 below), then reuse the "before" render
    (a memo keyed by the shown text, held on the stage) without removing any part of the check. The
    "before" render here is `renderMyst(source)` without options, not the pipeline's render with
    includes, so it cannot be taken from the preview's last render as is.
12. **Equivalence must be proved on the pipeline.** `renderPreviewSource` adds options the placement
    check lacks (`sourcePath`, includes, diagram files, toctree globs, enabled extensions) and the blank
    runs marker, and the pipeline does more after (`renderPreviewDocument`: sanitising, source mapping
    attributes, frontmatter table with `data-okf-line`). The E2 harness must use `renderPreviewDocument`
    on the memory host and compare after a real content patch, as the spec says.
13. **File size.** `comments.ts` (725), `inFilePlacement.ts` (566), `hostToPage.ts` (724),
    `rendering.ts` (636): new code in new modules. `src/core` boundary rules: the classifier has no host
    API.
14. **Message count and typed tables.** `PAGE_MESSAGE_GATES`, `MODE_CLASS` and
    `test/session/previewManager.test.ts` (59 types) all break on purpose when a type is added; the
    count in the test needs a comment line as the others have ("CR 602 added ... (59 -> 61)"). The
    router refuses a second handler for a type, so the host registers the two answers exactly once.
15. **Undo, redo and the page's own selection.** Spec decision 7 keeps them on today's path. One guard
    needed: an undo of a thread-only action arrives as an ordinary change (not through `editDocument`),
    so it renders; the stage must hold the new text and revision or the undo's render is planned from a
    wrong base. Test it (E3).
16. **The comment journey's own measure.** `test/probe/perf547Measure.ts` measures "Save to highlight"
    as click on Save to the frame after the highlight, and counts the host's second post of the threads
    as part of it (`CREATION_TAIL_MS`). On the update path the host must post the thread list once, in
    the update; two posts would double the page's `setThreads` work and the tail would show it.

## 3. Questions only the user can answer

None. The spec and its grill settle the scope (decisions 1 to 8). Two choices that look like
questions are left to the coder because they are internal and reversible: the shape of the record
after an update (risk 1) and the diagnostics rule (risk 4); both are tested against a fresh render.
The one thing the user should know early: at 500 kB the target of 500 ms may need the cheaper
placement check, which the spec already allows under conditions (risk 11), and at 2 MB the target is
not promised.

## 4. Evidence plan

Kind of change: performance and behaviour of an existing flow, with no visible change (same page, sooner).

| What | Before | After | How |
|---|---|---|---|
| "Save to highlight" median, p95, sample count on the 500 kB mix, the 2 MB mix and the 2 MB comments variant, 3 launches each | Base of the pull request (the branch of CR-601) | Head of the pull request | `just perf-campaign` (CR-593) with its document and journey parameters, on Windows (the only proven platform), load under 20 % before each launch. Command output tables in the PR body, per the spec; raw reports in `work/verifier/evidence/` (project's pull request guideline) |
| Page reloads during the comment journey (`htmlAssignments`, the reload count the stop-reloading CR adds) | Reported by the campaign | 0 | Same command; the line of the report |
| Host render counts for a thread-only action | `probe.renderedStages` and `contentPatches` grow by one | Do not grow; one update message | E3, test output (`node --test` / the repo's unit step), kept as the log of the test run |
| Page equal to a render | Not applicable | Equal, comments shown and hidden | E2, test output |
| Restyled elements per save | At most 100 today (REVIEW-223 S1) | At most 100 with every line attribute below renumbered | E7 `test/page/commentRestyle.test.ts` in the `visual` job (`just ci-visual 1`), test output |
| CI KPI "comment creation" | Current figure | Within its maximum, figure reported | `just ci-perf` (`just perf-kpi` locally); command output |
| Fallbacks | Not applicable | No confirmation in 2 s and a refusal both render the current text | E3 and E4, test output |
| Web host | Not applicable | A reply in `readwrite` adds no render and shows the reply | E5, Chromium test under `test/host-web/`; test output |

Screenshots: nothing to see. The page looks the same, so no before/after screenshot is useful; if the
pull request wants one it is an after image of a saved comment, made through the project's screenshot
guideline on the test environment, with no username or home folder in it. I do not recommend it.

What cannot be shown:
- A real VS Code window on Linux or macOS: the campaign is proven on Windows only.
- The 500 ms threshold at 2 MB: the study already says the page's measure of every block (finding 4) and
  the host's placement check remain; the PR states before and after and does not promise it.
- A threshold in CI: none is added (answers).
- VS Code's real event ordering of `applyEdits` against the change event outside an integration test:
  covered by the memory host's synchronous ordering in E3 and the real-host integration job, which a
  pull request does not run unless `heavy=true` is asked.
