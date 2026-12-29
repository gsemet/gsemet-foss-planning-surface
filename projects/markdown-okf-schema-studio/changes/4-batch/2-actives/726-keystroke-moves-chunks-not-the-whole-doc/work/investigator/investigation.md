# CR-726 investigation (worktree at 55bce022, read only, nothing run)
Smallest change: (2) scan and tag answers cached by chunk key; (3) renderPreviewSource omits `html` when it has chunks, RenderResult.html joins lazily.
Part 4: spec figures give about 3 ms at most on the host, under the owner's 5 ms; expect not built, the profile decides.
Questions for the user: open: none.
Risk 1: `html` has many readers, and one object spread would join it on every keystroke.
Risk 2: 400 chunks against a 256-entry cache: the new caches need startRender.
Risk 3: the tag answer cannot ride on the sanitize cache.
Risk 4: `--profile` alone cannot give the time of each step.
Risk 5: C7 against the type of two transport tests.
Risk 6: a fifth whole-content pass exists (diagram markers), outside the spec.

## Files and entry points

Part 2, resource scan
- `src/session/webview.ts`: `likelyResourceRequests` (204-220), called once on the whole text at 350. Move it (with `decodeHtmlAttribute` if it has no other user) to a core module, so it can be counted and unit-tested. Keep request strings per chunk in a `BoundedCache` keyed `baseDirectory\0chunk.key`; with `renderedChunks`, `prime` gets the union (deduplicated); without, the whole scan as today. `prime` still evaluates and stats every request per render, so C4 holds.

Part 2, tag check
- `src/core/security/incrementalSanitize.ts`: `DOCUMENT_LEVEL_TAG` (110), loop (164-167). Add a `BoundedCache<boolean>` by `chunk.key`, inside the same start/end of render, cleared by `clearIncrementalSanitizeCache()`. `blankRunsHtml` stays checked each time.
- C2 probe: a character counter like `src/core/preview/pageParseCounter.ts`, around both reads. The fixture must use single blank lines, so the blank-runs tail does not grow with the document.
- `chunk.key` is a digest of the unshifted chunk HTML (`incrementalRender.ts` 583). Line shifting does not touch tags or `src`/`srcset`/`poster`/`data`/`href`.

Part 3, no second copy
- `src/core/render/renderPipeline.ts`: `renderPreviewSource` (253-281) omits `html` when `rendered.htmlChunks` exists. `SourceRenderOutput.html` becomes optional. The joined text is `joinChunkedContent(chunks, blankRunsHtml)` (`incrementalSanitize.ts` 65), equal to today's.
- Same file, `renderPreviewDocument` (354, 365, 407-416): keep `RenderResult.html: string` as a getter that joins on first read. The PlantUML JAR closure reads it there.
- `src/session/features/rendering.ts` 285 and `baselineDiff.ts` 58: pass `result.htmlChunks ? undefined : result.html`. `buildPreviewWebviewHtml` then takes `string | undefined` and joins only for the `rewriteSphinxHtml` fallback (339).
- `renderWorker.ts`, `renderWorkerProtocol.ts`, `endpointRenderer.ts` pass the output through unchanged. The in-process fallback and the web worker both go through `renderPreviewSource`, so one change covers the three paths.

Part 4, only if >= 5 ms: `src/session/features/viewState.ts` 165-175 (`postSourceText`, also called from `threadChanges.ts`), `src/page/features/rawCopy.ts` (`previewSourceText`), `hostToPage.ts`, the render worker protocol.

Part 5: SwRS WORK-015 and TRUST-022 (EDIT-054 only with a source delta) and their markers, `just requirements-update`, `requirements/tiers/log.md`, a line in `CHANGELOG.md`.

## Risks

### Risk 1: `html` has many readers
- `src/session/sharedRenders.ts` 108 does `{ ...base, stage }`, and every preview build goes through it (`sessionFactory.ts` 127). A spread calls the getter, so the join would come back on each keystroke, unseen. Copy the descriptors instead, and test that the text is not built on the chunked path.
- Do not make `RenderResult.html` optional: many tests read it from `renderPreviewDocument`, and type checking would fail across them. Some build a page from the `html` of a chunked render with no chunks (`baselineDiff.test.ts` 110, probably `contentPatch.test.ts` 417); the getter keeps them unchanged.
- With the JAR engine, `resolvePlantUml` joins and parses the whole page on each render, as today. The spec accepts that path.

### Risk 2: cache smaller than the document
`chunks` has 400 render chunks and the caches hold 256 entries. `BoundedCache` keeps what the last render used only between `startRender()` and its end call. Without that, the scan cache would miss on every chunk.

### Risk 3: tag answer and the sanitize cache
The sanitize cache does not keep chunks with blocked or unprimed resources, stylesheets or diagnostics, and the tag loop runs before any lookup. A separate cache is needed.

### Risk 4: the profile alone is not enough
See the evidence plan. Only temporary timers give a time per step.

### Risk 5: two tests and C7
With `SourceRenderOutput.html` optional, `test/node-services/renderWorker.test.ts` and `test/host-memory/browserRenderWorker.test.ts` need `!` (or equivalent) where they read it. Their fixtures that I saw are small, so the assertions stay. These are the message-format tests; no assertion gets weaker.

### Risk 6: diagram marker pass
`webview.ts` 390-392 gives all chunk pieces to `diagramScripts` (`core/render/diagramKinds.ts` 219-228), which runs `includes` per marker over them on each keystroke. It is a native substring search, probably cheap, and outside the four steps. Time it with the others; do not change it in this CR.

Other notes
- The per-chunk scan can differ from the whole scan only on malformed raw HTML whose quote runs over a chunk boundary. The extra priming passes find a missed request. C3 covers well-formed fixtures.
- The spec's figures were measured at 1b846272. CR-728 has since changed `renderWorker.ts` (the worker also runs comment jobs); the four steps are still there.
- Part 1's stop rule applies: if parts 2 or 3 bring nothing measurable, report to the Chief of Staff. The whole-keystroke median may move less than the 15% repeat margin.

## Evidence plan

Kind of change: performance, with nothing to see (no screenshot).

### Before (at 55bce022, no `src/` change), Driver
Needs an unlocked, idle screen and a quiet machine (load under 25%), after `just dev`.
1. `just perf-campaign --document chunks,2m --journey live`
2. `just perf-campaign --document chunks,2m --journey live --profile`
3. A third, separate run of command 1 with the temporary timers below. Keep them out of runs 1 and 2: the timers, and above all the deserialize benchmark, change the keystroke time.

After each run, copy `summary.md`, `report.json` and any profile from `out/reports/perf-campaign/<date>-<commit>/` to the CR `work/` folder. A later run at the same commit may reuse the folder name (not checked).

`--profile` records only documents over their threshold, only the extension host main thread (not the render worker), two keystrokes, 1 ms sampling, and reports the top 12 self times. Use it to confirm the ranking and to see `(garbage collector)`, not to time the steps.

### Temporary, uncommitted timers
Use `performance.now()`. Code in `core` and `session` pushes `{step, ms, at}` to an array on `globalThis`. `node-services/renderWorker.ts` (Node only) appends it as JSON lines with `appendFileSync` to a hard-coded absolute path under `out/reports/`.
- Scan: around the `likelyResourceRequests(...)` call only, not `prime` (`webview.ts` 350).
- Tag check: around the loop, `incrementalSanitize.ts` 164-167.
- Transfer, worker: around the `port.postMessage` of the `done` message in `serveRenders` (serialization is synchronous).
- Transfer, host: receipt happens before the message handler, so in the handler time `v8.deserialize` of `v8.serialize(message.output)`, deserialize only. After part 3 the same timer measures the smaller output. For the part 4 decision, also time it on an output holding only the changed chunk.
- Source text: around the synchronous part of `preview.postToPage` in `postSourceText`, with `JSON.stringify` of the same message as a cross-check.
- Diagram markers (risk 6): around `injectDiagramRenderers`.
- GC: a `PerformanceObserver` on `entryTypes: ["gc"]` (`node:perf_hooks`), one in the host and one in the worker; sum the durations between one keystroke's `done` and its source post, and report the total per keystroke too.

Report the median per step over the live samples, without the first full render. Remove the timers by hand afterwards and check `git diff` is empty before any commit.

Part 4 decision: host time saved per keystroke = (receipt today minus receipt of changed chunks only, after part 3's saving is taken out) + (source post today minus post of a delta) + any measured GC drop. Build it only if that is at least 5 ms.

### After, same machine, same three runs
C8: scan, tag check and receipt each lower on `chunks` and `2m`; keystroke median not worse beyond 15%. Put figures and both commits in the CR `work/` folder and the PR.

### Tests (C2-C7, C9)
- C2: characters given to the scan and tag check after a one-word edit equal the changed chunk's, the same with 10 times more chunks. Fails before.
- C3: union of per-chunk requests equals the whole-HTML requests on chunked fixtures.
- C4: an image added, then removed, between two renders with its chunk unedited.
- C5: Node worker, in-process fallback and web worker outputs carry no `html` with chunks (fails before), and the joined chunks equal the whole render. Add: a shared render does not build the joined text.
- C6: PlantUML JAR, fallback to whole sanitizing (a chunk with a document-level tag) and a baseline render, each on a chunked document.
- C7, C9: `just requirements-lint`, `just check`, CI green including `embed`.
- C10, C11: only if part 4 is built.

### Cannot be shown
A whole-keystroke gain smaller than the 15% margin; how much host GC the dropped copies caused, beyond the observer's sums; structured-clone receipt measured in place (the benchmark stands in for it).
