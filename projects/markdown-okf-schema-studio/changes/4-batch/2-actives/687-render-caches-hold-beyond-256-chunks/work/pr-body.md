## Summary

The preview renders a large document in parts ("chunks") and keeps the result of each part, so that typing only redoes the part that changed. Past 256 chunks, those caches evicted each chunk just before it was read again, so every keystroke rendered and sanitized the whole document again (about 2 s at 400 chunks, 44,800 lines); past 400 code blocks, it also highlighted them all again. The caches now keep everything of the document rendered last.

## Deliverables

At 400 chunks, a one-word edit in the middle now costs about what it costs at 200. Medians in Node, on one machine, before and after:

| Case | Before | After |
| --- | --- | --- |
| 200 chunks, one-word edit: render / sanitize | 27.5 / 14.7 ms | 40.8 / 12.4 ms |
| 400 chunks, one-word edit: render / sanitize | 2,049.7 / 440.9 ms | 44.9 / 22.9 ms |
| Second render of 1,600 code blocks | 135.8 ms, 1,600 grammar runs | 43.3 ms, 0 grammar runs |

The 200-chunk render samples are noisy (24 to 52 ms before, 21 to 100 ms after). A 200-chunk document is under every bound, so the change evicts nothing differently there.

Characters each cache holds after rendering the 400-chunk document, which is what stays once its preview is closed:

| Cache | Before | After |
| --- | --- | --- |
| Rendered chunks | 2,196,488 (256 entries) | 3,415,278 (400 entries) |
| Sanitized chunks | 5,049,293 (256 entries) | 7,857,829 (400 entries) |
| Highlighted code | 121,560 (400 entries) | 121,560 (400 entries) |

The rule, the same for the three caches:

```mermaid
flowchart TD
  start["a render starts"] --> run["get and set: nothing is evicted"]
  run --> finish["the last running render ends, or fails"]
  finish --> used["entries this render used: all stay"]
  finish --> others["other entries: evicted, least recently used first, down to today's bounds"]
```

## Changes

- `boundedCache.ts`: `startRender()` returns the function that ends the render. Eviction waits until no render runs, then spares what the renders read or wrote. A render that used nothing evicts nothing.
- `incrementalRender.ts`, `incrementalSanitize.ts`: the chunked render and each sanitize pass mark their start and end.
- `mystRenderer.ts`, `highlight.ts`: one whole render of a document is one render of the highlight cache, including a document rendered in a single pass.
- The bounds keep their values and now count only the entries the last render did not use. Cache keys, staleness checks and the HTML are unchanged.

On the code before this change, the new tests of the second render and of the one-word edit all fail: 270 chunks rendered and sanitized again where 0 were expected (1 for the edit), 420 grammar runs again where 0 were expected, and a very large fence tokenized twice.

## Impacts

No visual change: the page is the same HTML, produced faster.

- Memory: each cache can now hold the whole document rendered last, about one document more than before.
- With two previews open, both over the bound, the first keystroke after going from one to the other renders the evicted part again. The next ones are fast. The same holds for the side-by-side view of changed blocks, which renders the last committed text (HEAD) with the same caches; the chunks both texts have stay.
- In a document rendered in chunks, only the chunks rendered again read their highlighted code. Past 400 code blocks, the first edit in another chunk can highlight that chunk's blocks again.

## Blast radius

- **2**: several features or shared code; revert is possible but needs checks or follow-ups.

Grade: 2. The cache class and the three render paths are shared by the preview, the side-by-side view and comment placement. A mistake would show as memory that grows or as slow typing, not as a different page. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- When the highlighter is already loaded, a render counts for the highlight cache from its start, not from its first code block, so that another render ending first cannot evict blocks it is about to read. When the highlighter loads does not change: a document with no code, inline or in a block, does not load it.

## Known gaps

- The preview's render worker stops after 5 idle minutes and loses its caches: the next render is a full one.
- The whole document is still sent from the worker to the extension host at each keystroke.
- A render that is stopped ends the worker, which empties its caches. A newer request stops a running render only when that render has run longer than the larger of 1 s and twice the last build, and the first build always finishes; for example the first render after the idle stop.
- A document larger than the caches is not part of the performance campaign or the performance indicators; a separate change adds it.
- Typing latency and memory growth were not measured in a real VS Code window: the figures above are Node measurements of the render and sanitize steps.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates, before the restack: `just check` passed at `ae90f3a`
- [x] Review: approved, committed as `ae90f3a`; the restack approved at `fe4af87`
- [x] CI green at `fe4af87`

## Internal references

CR-687 `cache-cliff`, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
