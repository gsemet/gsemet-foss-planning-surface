# Keep typing fast in a document larger than the render caches

Short name: `cache-cliff`. Destination: running batch batch-16.

## Goal

Typing in a very large document costs what it costs in a smaller one: only the changed part is
rendered, sanitized and highlighted again. Today, past 256 chunks, each keystroke renders the whole
document (2 to 4 s at 400 chunks, 44 800 lines).

The owner's rule (2026-12-25): **the document being rendered keeps all its chunks; the fixed bound
applies only to the entries of other documents.** Higher fixed bounds, and a ceiling with a message,
were not chosen.

## State on 2026-12-25 (`main` at `ab2b3c5a`)

Three caches use `BoundedCache` (`src/core/render/boundedCache.ts`): least recently used first out,
evicted inside each `set`.

| Cache | Where | Bound | Process |
| --- | --- | --- | --- |
| Render chunks | `chunkCache`, `src/core/render/incrementalRender.ts` | 256 entries, 8 000 000 characters | the render worker; also the host, for the renders below |
| Highlighted code | `highlightCache`, `src/core/render/highlight.ts` | 400 entries, 4 000 000 characters | the same as render chunks |
| Sanitized chunks | `sanitizeCache`, `src/core/security/incrementalSanitize.ts` | 256 entries, 12 000 000 characters | the host |

- A render reads the chunks in document order. Once they exceed the bound, each `set` evicts the
  chunk that the same render reads next, so every chunk misses on every render.
- `set` also refuses an entry larger than the whole cost bound, so a very large fence is tokenized
  again each time it is highlighted.
- Measured for the request, one-word edit in the middle, warm cache: 14 to 27 ms from 100 to 200
  chunks, 2.2 to 4.0 s at 400. Second render of code blocks: 4 ms for 390, 243 ms for 450, about
  1 s for 1 600.
- The host renders in its own process when a comment is placed
  (`src/core/comments/inFilePlacement.ts`, `src/session/features/documentComments.ts`) and when no
  worker can run. Such renders are asynchronous and can overlap.

## What changes

### One rule for the three caches

1. **Nothing is evicted while a render that uses the cache is running.** Protecting only the entries
   the render has already used is not enough: after an edit near the top, the chunks further down are
   still unread, and they are the ones evicted.
2. **When the render ends**, every entry it used stays, whatever their number or size. This includes
   an entry larger than the whole cost bound.
3. **All the other entries** (other documents, and entries this render did not use) are then evicted,
   least recently used first, until they fit the fixed bound of the cache. The bounds keep today's
   values and now count only these other entries.
4. **Overlapping renders** in one process count as one: eviction waits until none is running, and
   what any of them used stays.
5. **A render that fails or falls back** to the whole-document render also ends. A cache never stays
   without eviction because of an error.

For the sanitize cache, a "render" is one call of `rewriteSphinxHtmlChunks`, which is synchronous.
For the highlight cache, it is one whole `renderMyst` call, by chunks or not: a document with a
footnote is never cut in chunks and depends on this cache alone.

### What "no longer previewed" means

The same definition holds for each cache, in its own process: a document stops being kept whole
**when a render of another document uses that cache**. Until then its last render stays, even if its
preview is closed. No message about open or closed previews is added between the host and the worker.

So each cache holds at most the entries of the last render that used it, plus its fixed bound. While
a render runs, it can also hold what that render adds. The render worker still frees its two caches
when it stops.

Consequence, to state in the pull request: with two previews open, both over the bound, the first
edit after switching from one to the other can cost a full render. The next ones are fast.

### Code

- `boundedCache.ts` gets the start and end of a render, and the eviction at the end. Outside a
  render, `get` and `set` behave as today, so the formula cache (`mathRenderer.ts`) and the heading
  cache (`mystGridToctree.ts`) do not change. The header comment states the rule.
- `incrementalRender.ts`, `highlight.ts` with `mystRenderer.ts`, and `incrementalSanitize.ts` mark the
  start and end of their renders. The names and the form are the coder's choice.
- The highlighter stays lazy: a document without a code block must not load Shiki
  (`loadHighlighter`, `src/core/render/lazyModules.ts`).
- The cache keys, and the checks that make a cached chunk stale (includes, diagram files, resources,
  navigation), do not change. The HTML is the same as today on every document.
- The comments that state a bound ("Bounded: 400 blocks…") are corrected.

### The very large fence

A fence over the highlight cost bound (about 20 000 lines, 1 s per tokenization) is in: rule 2 covers
it with no code of its own. If the implementation shows a risk specific to it, it is left out and
named in the pull request as not done.

### Requirements and changelog

- `SwRS-MDOKFSTUDIO-WORK-015`: a new scenario, a one-word edit in a document of more than 256 chunks
  renders and sanitizes again only the changed chunk; and the memory rule in its verification notes.
- `SwRS-MDOKFSTUDIO-GFM-007`: its "Internal (cache)" note says "400 blocks, about 4 million
  characters"; it takes the new rule.
- `@tests_req` markers on the new tests, `just requirements-update`, and a dated entry in
  `requirements/tiers/log.md`.
- One `perf:` line under `## Unreleased` in `CHANGELOG.md`, with the figures before and after.

### Performance campaign

- `test/probe/perfComplexDocument.ts` gets one more document, about 400 chunks, that the renderer
  does cut in chunks (no footnote, no table of contents marker). The existing documents keep their
  bytes, which `test/build/perfComplexDocument.test.ts` pins by SHA-256.
- The default run of `just perf-campaign` measures it after the 2 MB launches, with the source-editor
  keystroke journey (`live`). Its figures go in the detailed tables. It is not a KPI: that would need
  a limit and a repeat margin.
- It stays only if `just perf-campaign` and `just perf-kpi` together still end in 45 minutes,
  measured. The last recorded default runs took about 25 minutes of their 38. If it does not fit, the
  document and its launch are not added, and the pull request gives the one-time measure and says so.
- If it stays, "Performance campaign" in `CONTRIBUTING.md` describes it.

## Out of scope

Named in the pull request:

- The render worker stops after 5 idle minutes and loses its caches: the next render is a full one.
- The whole document is sent from the worker to the host on each keystroke.

Also unchanged: the formula and heading caches, where chunks are cut, and which constructs send a
document to the whole-document render.

## Evidence

Tests C1 to C7 do not depend on the clock: they count calls. C1 to C4 fail on the old code; the pull
request shows that failure.

- **C1**: render chunks. A document of more than 256 chunks (the test asserts the count) is rendered
  twice: the second render renders no chunk.
- **C2**: sanitized chunks. The same for `rewriteSphinxHtmlChunks`: the second pass sanitizes no
  chunk.
- **C3**: highlighted code. A document of more than 400 different code blocks, with a footnote so
  that it is rendered whole, runs no grammar on its second render. The same holds for a document with
  one fence over the 4 000 000 cost bound, unless that case is left out as described above.
- **C4**: in a document of more than 256 chunks, a one-word edit in the first, a middle and the last
  chunk renders and sanitizes exactly one chunk each time.
- **C5**: memory. For each of the three caches: after a document over the bound, then another
  document that uses the cache, the entries kept beyond those of the last render fit the fixed bound,
  in count and in cost. Rendering the first document again recomputes part of it, which proves that
  it was evicted.
- **C6**: a render that throws, and two overlapping renders, leave the cache evicting normally
  afterwards; neither overlapping render loses an entry it used.
- **C7**: same HTML. For a document of more than 256 chunks, the page after an edit with warm caches,
  and after the edit is undone, equals a render with empty caches, rendered and sanitized. The
  existing equality tests pass with no assertion changed: `chunkedRenderEqualsWhole`,
  `referenceChunks`, `incrementalSanitizeCorpus`, `incrementalSanitizeAttacks`,
  `incrementalSanitizeKey` and `editEqualityInChromium`.
- **C8**: the existing tests of `test/core/render/contentCaches.test.ts` pass unchanged, and a
  document without a code block still does not load the highlighter.
- **C9**: measures in the pull request, before and after on the same machine, at 200 and 400 chunks:
  one-word edit in the middle with a warm cache, for the render and for the sanitize pass; and the
  second render of 1 600 code blocks. The pull request also gives the characters each cache holds at
  400 chunks.
- **C10**: campaign. Either the total times of `just perf-campaign` and `just perf-kpi` at the head,
  45 minutes at most together, with the figure of the new document, and a test that the generated
  document has more than 256 chunks; or the statement that it was not added, with the one-time
  measure. The run needs an unlocked, idle Windows screen.
- **C11**: `just check` passes on the rebased head, with the two requirements, the log and the
  changelog line updated, and the pull request CI is green at that head.
- **C12**: the pull request names the two out-of-scope points and the two-preview consequence.

## Questions for the Chief of Staff

1. **Two large previews open side by side.** The specification keeps only the last rendered document
   whole, which follows "the document being rendered keeps all its chunks". The example given to the
   owner said "while it is shown", which could mean every open preview. Keeping them all needs the
   host to tell the worker which previews are open, and memory then grows with their number.
   Recommended: keep the specification as written.
2. **A render stopped by a newer edit.** An edit that arrives while a render runs stops the worker
   (`src/node-services/renderWorker.ts`), which empties its caches, so the next render is a full one.
   With this change, renders of a large document become short and this becomes rare, but typing during
   the first render of a 400-chunk document can still restart it. The answers do not mention it.
   Recommended: out of scope, named in the pull request with the other two points.
