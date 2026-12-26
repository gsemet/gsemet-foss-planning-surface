# Keep typing fast in a document larger than the render caches

Short name: `cache-cliff`. Destination: running batch batch-16.

## Goal

Typing in a very large document costs what it costs in a smaller one: only the changed part is
rendered, sanitized and highlighted again. Today, past 256 chunks, each keystroke renders the whole
document (2 to 4 s at 400 chunks, 44 800 lines).

The owner's decisions (2026-12-25):

- **The document being rendered keeps all its chunks; the fixed bound applies only to the other
  entries.** Not chosen: higher fixed bounds, and a ceiling with a message.
- **Only the document rendered last is kept whole**, even with two large previews open side by side,
  or with the HEAD text of the same document beside it. Not chosen: every open preview kept whole.
- **After a large preview is closed, its entries stay** until another document cut into chunks is
  rendered. The host sends no signal of the close. Not chosen: eviction when the preview closes, or
  after a time with no render.
- **The performance campaign is another change**, `perf-campaign-document-over-the-cache-bound`,
  after this one merges.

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
6. **A render that reads and writes no entry of a cache does not count for that cache**: it evicts
   nothing there, and the last render that used the cache stays whole.

For the sanitize cache, a "render" is one call of `rewriteSphinxHtmlChunks`, which is synchronous.
For the highlight cache, it is one whole `renderMyst` call, by chunks or not: a document with a
footnote is never cut in chunks and depends on this cache alone.

### What "no longer previewed" means

It is defined by a fact each cache can see in its own process: a text stops being kept whole **when
another render uses that cache**, for another document or for the HEAD text of the same one.

| Cache | The render that ends the protection |
| --- | --- |
| Render chunks | the next render of a document cut in chunks, in the same process |
| Highlighted code | the next render of a document with a highlighted code block, in the same process |
| Sanitized chunks | the next page sanitized by chunks, in the host |

Until then the last render stays, even if its preview is closed. No message about open or closed
previews is added between the host and the worker.

So each cache holds at most the entries of the last render that used it (or of the last overlapping
ones), plus its fixed bound. While a render runs, it can also hold what that render adds. That is
about one document more than today. The render worker still frees its two caches when it stops.

The pull request states two consequences:

- With two previews open, both over the bound, the first keystroke after going from one to the other
  renders the evicted part again. The next ones are fast.
- The same holds for the side-by-side view of changed blocks. `src/session/features/incomingChanges.ts`
  has the HEAD text rendered through `src/session/features/baselineDiff.ts`, with the same caches.
  The chunks that both texts have are used by both renders and stay.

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

- `SwRS-MDOKFSTUDIO-WORK-015`: a new scenario, with the next free number at the time of the change.
  A one-word edit in a document of more than 256 chunks renders and sanitizes again only the changed
  chunk. The memory rule goes in its verification notes.
- `SwRS-MDOKFSTUDIO-GFM-007`: its "Internal (cache)" note says "400 blocks, about 4 million
  characters"; it takes the new rule.
- `@implements_req` markers:

| Code | Markers today | Marker to add |
| --- | --- | --- |
| `renderChunkedDocument`, `incrementalRender.ts` | none (`WORK-015` is on `splitIntoRenderChunks`) | `SwRS-MDOKFSTUDIO-WORK-015` |
| `rewriteSphinxHtmlChunks`, `incrementalSanitize.ts` | `TRUST-022` | `SwRS-MDOKFSTUDIO-WORK-015`, beside it |
| the eviction at the end of a render, `boundedCache.ts` | none | `SwRS-MDOKFSTUDIO-WORK-015` and `SwRS-MDOKFSTUDIO-GFM-007` |

- `SwRS-MDOKFSTUDIO-TRUST-022` does not change: it states that the page is the same, not what is
  sanitized again.
- `@tests_req` markers on the new tests, `just requirements-update`, and a dated entry in
  `requirements/tiers/log.md`.
- One `perf:` line under `## Unreleased` in `CHANGELOG.md`, with the figures before and after.
- No rendered syntax changes, so the writing skill and `docs/cfm/` stay as they are.

### Changes that touch the same files

Both are in batch-16. Whichever merges later is rebased and keeps the intent of the others.

| Change | Shared files |
| --- | --- |
| CR-684 `csharp-hostile-line-colouring-takes-a-mi` | `highlight.ts` (language list, comment of `MAX_COLOURED_LINE_LENGTH`), `SwRS-MDOKFSTUDIO-GFM-007.md` (new scenario, C# known issue removed), `requirements/tiers/log.md`, `CHANGELOG.md` |
| CR-686 `renderer-labels-and-long-tag-line-linear` | `incrementalRender.ts` (`splitIntoRenderChunks`), `SwRS-MDOKFSTUDIO-WORK-015.md` (it also adds a scenario: the numbers must differ), `requirements/tiers/log.md`, `CHANGELOG.md` |

## Out of scope

Named in the pull request:

1. The render worker stops after 5 idle minutes and loses its caches: the next render is a full one.
2. The whole document is sent from the worker to the host on each keystroke.
3. A render that is stopped ends the worker, which empties its caches
   (`src/node-services/renderWorker.ts`). By `src/core/render/buildQueue.ts`, a newer request stops a
   running render only when that render has run longer than max(1000 ms, twice the last build). The
   first build always finishes. The real case is a cold render after a warm one, for example the
   first render after the 5-minute idle stop.

Also out: a document over the bound in the performance campaign or the KPIs (the other change named
in "Goal"). This pull request gives the one-time measure at 400 chunks instead.

Unchanged: the formula and heading caches, where chunks are cut, and which constructs send a document
to the whole-document render.

## Evidence

Tests C1 to C7 do not depend on the clock: they count calls or entries. C1 to C4 fail on the old
code; the pull request shows that failure.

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
  it was evicted. A render that uses no entry of the cache evicts nothing from it.
- **C6**: a render that throws, one that falls back to the whole-document render, and two overlapping
  renders leave the cache evicting normally afterwards; neither overlapping render loses an entry it
  used.
- **C7**: same HTML. For a document of more than 256 chunks, the page after an edit with warm caches,
  and after the edit is undone, equals a render with empty caches, rendered and sanitized. The
  existing equality tests pass with no assertion changed: `chunkedRenderEqualsWhole`,
  `referenceChunks`, `incrementalSanitizeCorpus`, `incrementalSanitizeAttacks`,
  `incrementalSanitizeKey` and `editEqualityInChromium`.
- **C8**: the existing tests of `test/core/render/contentCaches.test.ts` pass unchanged, and a
  document without a code block still does not load the highlighter.
- **C9**: measures in the pull request, before and after on the same machine, at 200 and 400 chunks:
  one-word edit in the middle with a warm cache, for the render and for the sanitize pass; and the
  second render of 1 600 code blocks. The pull request also gives the number of characters each cache
  holds after the render of the 400-chunk document, which is what stays once its preview is closed.
- **C11**: `just check` passes on the rebased head, with the two requirements, their markers, the log
  and the changelog line updated, and the pull request CI is green at that head.
- **C12**: the pull request names the three out-of-scope points, the two-preview consequence with the
  side-by-side view of the HEAD text, and the campaign document left to the other change.

C10 (the campaign document) went to the other change; its number is not used again.

## Questions for the Chief of Staff

None.
