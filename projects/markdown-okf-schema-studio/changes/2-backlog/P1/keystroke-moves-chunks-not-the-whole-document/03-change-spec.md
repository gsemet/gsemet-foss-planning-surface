# A keystroke moves the changed chunks, not the whole document

## Goal

Someone who types in a large document sees the preview follow sooner, because Studio stops handling the whole document for a one-word edit. Nothing else changes for them: same page, same blocked or allowed images, same copy as Markdown.

Source: `intake/request.md` and the owner's word that the item joins batch-16 before release 1.19.0. There is no `02-answers.md`. The points that are not settled are in "Open questions", at the end.

## Today, at `1b846272`

A document of 16,384 characters or more is rendered in chunks. A keystroke re-renders and re-sanitizes only the changed chunks, and the page receives only the changed range. Four steps still cover the whole document:

| Step | Where | What it handles |
|---|---|---|
| Transfer from the renderer | `src/core/render/renderPipeline.ts` (`renderPreviewSource`), `src/core/render/incrementalRender.ts` (`renderEachChunk`) | the page HTML twice: `html` and `htmlChunks[].html` |
| Resource scan | `src/session/webview.ts`, `likelyResourceRequests` | regular expressions over the whole HTML, to guess the files to look up |
| Document-level tag check | `src/core/security/incrementalSanitize.ts`, `DOCUMENT_LEVEL_TAG` | every chunk again; the intake does not name this one |
| Source text post | `src/session/features/viewState.ts`, `postSourceText` | the whole Markdown text, at each ready report |

### Preliminary timings

The Spec-writer timed these outside VS Code: Node 24.22.2, bundle built at `89d5c90c` (slightly before the current `main`), one-word edit, medians of 25, two runs, on a machine not known to be idle. They show the order of the costs; they do not replace the profile of step 1.

| Milliseconds per keystroke | `chunks` (1.97 M characters) | `2m` (1.85 M characters) |
|---|---|---|
| Resource scan, on the host | 10.3 to 12.5 | 12.1 to 12.8 |
| Document-level tag check, on the host | 1.9 to 2.0 | 3.4 |
| Host receives the render output today | 1.4 | 1.6 to 2.1 |
| Same, without the second copy of the HTML | 0.6 to 0.7 | 0.9 |
| Same, changed chunks only | 0.2 | 0.1 |
| Worker sends the render output today | 1.9 to 2.2 | 3.5 to 6.0 |
| Source text turned into JSON (only a part of the cost of the post) | 2.2 to 2.3 | 2.2 to 2.7 |

- The scan is the largest of these costs on the host, and it can go without a change of message format.
- For comparison, the campaign of CR-694 measured a median of 131.2 ms from keystroke to preview on `chunks`. The limit is 100 ms.
- Not measured: the source text post inside VS Code, and garbage collection. The link with the host garbage collection seen on 2026-12-11 remains a hypothesis.

## What changes

### 1. The profile, first

Before any change to `src/`, record a baseline in real VS Code windows on Windows, with the performance campaign:

- `just perf-campaign --document chunks,2m --journey live`, then the same with `--profile`;
- from it, or from temporary timers that are not committed, the time per keystroke of each of the four steps above and of garbage collection, on the host thread, and on the worker for the transfer.

The figures and the commit go in the change request's `work/` folder and in the pull request. If the profile contradicts the order above (part 2 or part 3 brings nothing measurable), stop and report to the Chief of Staff before writing that part.

### 2. The host scans only the chunks that changed

- For a document rendered in chunks, `likelyResourceRequests` runs on each chunk whose HTML is new, and its answer is kept for that chunk's key. The requests given to `policy.prime` are the union of the chunks' answers.
- The answer of the document-level tag check is kept in the same way.
- What is kept is the list of requests, never the decision: whether a file exists or is allowed is still checked at each render, so an image added, removed or blocked on disk shows as it does today.
- The kept answers follow the same bound as the existing chunk caches (256 entries, plus those the last render used).
- The base directory and any other input of the scan that can change its answer is part of the key.
- A document without chunks is scanned whole, as today.
- A request the scan missed is still found by the extra passes (`MAX_PRIMING_PASSES`).

### 3. The renderer sends the page HTML once

- When the output has chunks, it no longer carries the joined `html` as well. The host joins the chunks only where the whole text is needed: the PlantUML JAR path (`renderPlantUmlDiagrams`) and the fallback when the chunked sanitizing gives up (`rewriteSphinxHtml`). The joined text is identical to today's `html`, `blankRunsHtml` included.
- When there are no chunks, `html` is sent as today.
- Both renderer paths change together: the Node worker (`src/node-services/renderWorker.ts`) with its in-process fallback, and the web worker of the embeddable Studio (`src/core/render/renderWorkerProtocol.ts`, `src/host-memory/endpointRenderer.ts`, `src/host-memory/browserRenderWorker.ts`, `src/host-web/webWorker.ts`).
- Baseline renders (`src/session/features/baselineDiff.ts`) use the same output and keep their result.

### 4. Only on the answer to question 1: changed chunks, and the source text as a change

Neither part is written unless the answer to question 1 and the profile call for it. If written, each respects these limits.

**Changed chunks only.** The renderer sends the HTML of the chunks the host does not hold, and the key and start line of the others.
- The renderer sends every chunk when it cannot know what the host holds: new or restarted worker, stopped render, first render, other preview, baseline render.
- If the host lacks the HTML of a chunk it was told it holds, it asks for a full output. It never shows an incomplete page.

**Source text as a change.** After an edit, the host sends the replaced range and its new text instead of the whole document.
- The page applies it only to the exact text it was based on. Otherwise it gets the whole text: first load, reload, or a lost message.
- Copy as Markdown stays immediate. The text is not fetched when the user copies: the browser's `copy` event must be answered at once, so a late text would lose the copy.
- `src/core/protocol/hostToPage.ts` checks the new message as strictly as the current one, resulting length included.

### 5. Requirements, documentation, changelog

- Update the requirements whose behaviour changes, with their `@implements_req` and `@tests_req` markers. The candidates are `SwRS-MDOKFSTUDIO-WORK-015` (in-place patch of a large document) and `SwRS-MDOKFSTUDIO-TRUST-022` (chunked sanitizing). `SwRS-MDOKFSTUDIO-EDIT-054` says the whole text is posted at ready: it changes only if the source text is sent as a change.
- Run `just requirements-update` and add an entry to `requirements/tiers/log.md`.
- The changelog line is a `perf:` line with the campaign's figures before and after. If the campaign shows no gain beyond its 15 % repeat margin, the line gives no gain on the whole keystroke; the pull request says so.
- The writing skill does not change: no rendered syntax changes.

## What must not change

- The page after an edit equals the page of a full render.
- The security decisions, blocked resources and diagnostics are those of today.
- Copy as Markdown gives the same text, and a copy made while a render is running behaves as today.
- No assertion of an existing test is weakened. No dependency and no import boundary exception is added.

## Out of scope

- The render inside the worker, and sending the source text from the host to the worker (under 1 ms each way in the timings above).
- The worker's five-minute idle stop, in `renderer-and-host-smaller-costs`.
- The items `comment-threads-off-the-host-thread`, `wiki-links-and-find-bar-repeated-work` and `blank-run-placement-without-block-loops`.
- Documents under 16,384 characters, and documents rendered whole (footnotes, table of contents marker and similar).
- Bringing the keystroke under the 100 ms limit: these steps alone cannot promise it.

## Evidence

- **C1**: The baseline campaign and profile exist for `chunks` and `2m`, at a named commit before the change, with the time of each of the four steps and of garbage collection.
- **C2**: A unit test counts the characters given to the resource scan and to the document-level tag check after a one-word edit in one chunk. The count is that of the changed chunk, and is the same for a document with ten times more chunks. It fails on the previous code.
- **C3**: A unit test compares the requests found per chunk with those found on the whole HTML, on the project's chunked render fixtures: the same set.
- **C4**: A unit test changes a file's state on disk between two renders without editing its chunk (image added, then removed): the page shows the new state each time.
- **C5**: A test on each renderer path (Node worker, in-process fallback, web worker) shows that an output with chunks carries no second copy of the HTML, and that the joined chunks equal the HTML of a whole render. The first half fails on the previous code.
- **C6**: Tests cover the uses of the whole HTML with a chunked document: PlantUML JAR rendering, the fallback to whole sanitizing, and a baseline render. The page is the same as before the change.
- **C7**: The existing tests of chunked rendering, chunked sanitizing, cache bounds, in-place patches and raw copy pass with their assertions unchanged, except a test of the message format that this specification changes.
- **C8**: The same campaign and profile after the change, on the same machine, are set beside C1. The resource scan, the tag check and the receipt of the render output each take less time on `chunks` and `2m`. The median from keystroke to preview is not worse beyond the 15 % repeat margin.
- **C9**: `just requirements-lint` and `just check` pass, and the pull request's CI is green, job `embed` included.
- **C10**: Only if changed chunks are sent: tests cover a restarted worker, a stopped render, two previews, a baseline render between two edits, and a chunk the host no longer holds. The page equals a full render each time.
- **C11**: Only if the source text is sent as a change: tests cover several edits in a row, a page reload, a lost message and a comment change. The copied Markdown equals the document each time, and a malformed change is refused.

## Open questions

**Question 1, for the owner: before 1.19.0, do we also build part 4 (changed chunks only, source text as a change)?**

- Its known gain is small: about 0.5 to 0.8 ms per keystroke on the host for the chunks. For the source text, about 2 ms were seen outside VS Code, and the real cost is unknown.
- Its risk is higher: the renderer, the host and the page must then agree on what each one holds, and an error there shows a wrong page or copies a wrong text.
- Recommendation: ship parts 1 to 3 in 1.19.0. Build a half of part 4 only if the profile shows that it saves at least 5 ms per keystroke on the host thread, on `chunks` or `2m`. Otherwise drop that half and record the measure. The 5 ms value is a proposal.
