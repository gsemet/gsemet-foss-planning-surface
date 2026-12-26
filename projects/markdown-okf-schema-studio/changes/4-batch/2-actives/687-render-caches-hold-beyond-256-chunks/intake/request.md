# Keep typing fast in a document larger than the render caches

Source: performance and security review of 2026-12-23, checked again on `main` at `ab2b3c5a` (2026-12-25).

The incremental render stops working once a document has more chunks than the cache holds: each keystroke then renders the whole document.

- The chunk cache (`src/core/render/incrementalRender.ts:71-78`) holds 256 entries or 8 000 000 characters, least recently used first out (`src/core/render/boundedCache.ts`). A render reads the chunks in document order, so with more than 256 chunks each `set` evicts the chunk the same render reads next: every chunk misses, on every render.
- Measured, one-word edit in the middle, warm cache: 14 to 27 ms from 100 to 200 chunks (11 200 to 22 400 lines); 2.2 to 4.0 s at 400 chunks (44 800 lines, 1.7 MB), as slow as the cold render.
- The same bound and the same access order are in the sanitize cache (`src/core/security/incrementalSanitize.ts:94-101`, 256 entries, 12 000 000 characters) and in the highlight cache (`src/core/render/highlight.ts:199`, 400 entries, 4 000 000 characters): 390 code blocks 4 ms on the second render, 450 blocks 243 ms, 1 600 blocks about 1 s.
- The bounds are shared by all the previewed documents.
- The performance campaign does not see it: its 2 MB documents are 146 to 160 chunks.

Wanted: an edit in a document larger than today's bounds costs what it costs in a smaller one (only the changed chunks are rendered, sanitized and highlighted again). The memory of a long session stays bounded. A test that fails on the old code, independent of the clock. A document over today's bound in the performance campaign or the KPIs, so a regression shows.

Open, for the grill: what bounds the memory once a document may keep all its chunks.
