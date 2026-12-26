# CR-687 investigation (base f819ef29)

Smallest change: give `BoundedCache` a render start/end (eviction at end only) and mark it in three places:
`renderChunkedDocument`, `rewriteSphinxHtmlChunks`, `renderMyst` (highlight). No key, chunk cut or HTML changes.
Questions for the user: none.
- R1 The highlighter is a second bundle with its own `BoundedCache` (the one trap unit tests do not see)
- R2 Marking the highlight render must not load Shiki
- R3 In a chunked document, only re-rendered chunks keep their code blocks beyond 400
- R4 A render that stops half-way shrinks the cache to what it used
- R5 The extension host now holds a large document's entries too
- R6 Shared files with CR-684, not in this base

## Files and entry points

Paths are relative to the worktree.

- `src/core/render/boundedCache.ts` (53 lines). Add to the instance a depth counter and a `used` set of keys, with `startRender()` and `endRender()` (or `startRender()` returning the end function).
  - `get` hit while a render runs: add the key to `used`.
  - `set` while a render runs: accept any cost, add to `used`, evict nothing. Outside a render, unchanged (refuse cost > `maxCost`, evict LRU).
  - End, when the depth reaches 0 and `used` is not empty: evict unused entries, LRU first, until their count and their cost (unused entries only) fit the bounds; then empty `used`. Empty `used`: do nothing (rule 6).
  - An unused entry whose own cost exceeds `maxCost` can never fit: drop those first, or plain LRU throws out every older small entry before it.
  - `clear()` also empties `used` and `totalCost`.
- `src/core/render/incrementalRender.ts`: `chunkCache` line 74; `renderChunkedDocument` line 490-600. Start, `try`/`finally` end around the body (it returns `undefined` mid-loop on the include budget, line 563-568). Add `@implements_req SwRS-MDOKFSTUDIO-WORK-015`; it has no marker today.
- `src/core/security/incrementalSanitize.ts`: `sanitizeCache` line 97; `rewriteSphinxHtmlChunks` line 143 (marker block line 138). Same `finally`; it returns `undefined` mid-loop (lines 234, 236, 290). Its early returns before the first `get` need nothing.
- `src/core/render/highlight.ts`: `highlightCache` line 199, `highlightLines` line 214, `highlightCodeBlocks` line 312. Export the render start from here (R1).
- `src/core/render/mystRenderer.ts`: lazy wrapper line 85, HTML pass line 451, `renderSinglePass` line 467, `renderMyst` line 538-578. The scope is the whole `renderMyst` call (chunked and fallback). Smallest shape: `renderMyst` holds a handle started on its first code block, passed to `renderSinglePass` as an optional argument (default: today's wrapper), ended in `finally`.
- Callers, none to change: `renderPipeline.ts` line 247 (worker or in-process), `core/comments/inFilePlacement.ts` line 433 and `session/features/documentComments.ts` line 146 (host); `session/webview.ts` lines 260-350 calls the sanitize once per priming pass, each one a render.
- Comments that state a bound: `boundedCache.ts` header, `highlight.ts` lines 197-198, `incrementalRender.ts` header line 8, `incrementalSanitize.ts` header.
- Requirements: WORK-015 new scenario is S19 (S18 is CR-686's, already in the base) plus the memory rule in its verification notes; GFM-007 "Internal (cache)" line 161; `requirements/tiers/log.md`; `just requirements-update`.
- `CHANGELOG.md`: one `perf:` line under `## Unreleased` ending `(CR-687 cache-cliff)`.
- Tests: `test/core/render/contentCaches.test.ts` must pass unchanged (it works outside any render). `referenceChunks.test.ts` lines 100-144 has a counter of rendered characters that C1 and C4 can copy. `test/build/bundleSplit.test.ts` lines 120-163 is where R1 is proven.

## Risks

### R1 The highlighter is a second bundle with its own `BoundedCache`

`scripts/page-bundle.mjs` (lines 33-91) builds `highlight.ts` as `out/bundle/lazy/highlight.js`, apart from `extension.js` and `renderWorker.js`, so `boundedCache.ts` is copied into each. A module-wide "render running" flag set from the main bundle is invisible to the highlight cache in production, while unbundled unit tests pass. Keep the state on the cache instance and drive it through a function exported by the loaded highlighter module. Add to `bundleSplit.test.ts` a second render of more than 400 blocks that runs no grammar (spy through the split `lazy/highlight.js` `getHighlighter`).

### R2 Marking the highlight render must not load Shiki

Calling `loadHighlighter()` at the top of `renderMyst` would load Shiki for every document. Start on the first code block only. A render that has not highlighted yet is then not counted while another one ends; it has used nothing, so it loses nothing of its own.

### R3 In a chunked document, only re-rendered chunks keep their code blocks

After one edit, the only highlight entries "used" are those of the changed chunk, so the others go back to 400 blocks / 4 M characters. The chunk cache still holds their HTML. The first edit in another chunk re-highlights that chunk's blocks; a front-matter edit re-highlights nearly all, as today. This follows the specification and is no regression; say it in the PR. The same holds for a fence over 4 M characters. C3 adds a footnote so the document is rendered whole.

### R4 A render that stops half-way shrinks the cache to what it used

A sanitize fallback (a chunk that is not self-contained, table styles), the include budget or a throw ends the render with only the entries reached. The document's other entries beyond the bound are computed once again on the next success. Rule 5 asks for this. Related, unchanged: chunks with diagnostics, blocked resources or a stylesheet are never cached by the sanitize, so C2 and C4 documents must have none. A `set` outside a render still evicts down to the bound; production has no such path for these three caches.

### R5 The extension host now holds a large document's entries too

Comment placement and `documentComments` render in the host, so its chunk and highlight caches now keep a whole large document, as the sanitize cache does. The render worker sets no `resourceLimits`. The cost is about one more copy of the document's output per cache; C9 gives the characters held. The side-by-side HEAD text is rendered only when HEAD or the path changes (`incomingChanges.ts` lines 66-105), so it does not thrash per keystroke.

### R6 Shared files with CR-684

Commit d69679b2, branch `chantier/batch-16/cr-684-colour-every-c-line-in-a-fraction-of-a-s`, touches `highlight.ts`, GFM-007, `requirements/tiers/log.md` and `CHANGELOG.md`. Whichever merges later rebases; conflicts should be small.

### Values derived from the changed bounds

Searched 256, 400, 4 M, 8 M and 12 M: only the three cache constants, the `highlight.ts` comment and the GFM-007 note depend on them. The other 256s (radio options, context tag depth, SVG depth, linked watches) are unrelated. No test reads the cache constants. The dated performance analysis in `docs/` stays as it is. Formula and heading caches are unchanged.

## Questions only the user can answer

None.

## Evidence plan

Kind: a performance change with nothing to see (same HTML): no screenshot; the PR's Impacts section says "No visual change" with that reason.

- Before: write the C1-C4 tests first and run them on the base source; keep the failing output in `work/`. They count rendered chunks, sanitized chunks and grammar calls, never time.
- After: the same tests pass; C5, C6 and the C7 warm-equals-cold tests pass; the existing equality tests and `contentCaches.test.ts` pass unchanged; `bundleSplit.test.ts` covers R1; `just check`, then CI.
- Figures (C9): one script kept in `work/`, run on the same machine before the change (compile first) and after, at 200 and 400 chunks: one-word edit in the middle, warm cache, for render and for sanitize; second render of 1 600 code blocks; characters held per cache after the 400-chunk render (the script can wrap `BoundedCache.prototype.set` in the compiled output to reach the three instances, no source change). Put before/after in the PR and the CHANGELOG line.
- Cannot be shown: typing latency and memory growth in a real VS Code window (the campaign document is another change).
