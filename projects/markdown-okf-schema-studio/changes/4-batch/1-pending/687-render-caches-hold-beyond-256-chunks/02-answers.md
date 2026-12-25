# Answers

Short name: `cache-cliff`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended (this item is one of them): "ok pour 2 , a griller tout de suite et mettre dans le batch"

1. cache-cliff-Q1: **What bounds the memory.** The owner (2026-12-25) chose "A. Le document ouvert garde tout": the document being rendered keeps all its chunks; the fixed bound applies only to the entries of other documents. Example the owner was given: a 45 000-line document keeps its HTML in the cache while it is shown, then its entries can be evicted again. Options not taken: higher fixed bounds (the same collapse comes back further), and a ceiling with a message.

Routine points (Griller):

1. The three caches follow the rule: render chunks, sanitized chunks, highlighted code. An entry the current render used is never evicted by that render.
2. The memory of a long session stays bounded: entries of a document that is no longer previewed, and entries the last render of a document did not use, are evicted first and within a fixed bound. The specification says what "no longer previewed" means for each cache (the render and highlight caches live in the render worker, the sanitize cache on the host).
3. One code fence larger than the highlight cost limit (a 20 000-line fence is tokenized again on every render, about 1 s) is in if the same rule covers it at no extra risk; else it is named in the pull request as not done.
4. Same HTML as today on every document.
5. A test per cache that fails on the old code and does not depend on the clock: a second render of an unchanged document larger than today's bound renders, sanitizes and highlights nothing again.
6. A document over today's bound (more than 256 chunks) joins the performance campaign or the KPIs only if the campaign still ends in 45 minutes (CR-662); else the pull request gives the one-time measure and says so. Measures before and after at 400 chunks, in the pull request.
7. Out, named in the pull request: the render worker stopped after 5 idle minutes loses its cache; the whole document sent from the worker to the host on each keystroke.

Spec critic: due (three caches in two processes, and a memory rule that replaces a fixed bound).

Griller (2026-12-25), on the specification's second question, a routine point, corrected after the critic (finding 2): a render that ends the worker empties its caches. That is out of this change, and the pull request names it as the third out-of-scope point, with the idle stop and the whole document sent on each keystroke. The wording must be exact (`src/core/render/buildQueue.ts`): a render is stopped only when a newer request waits and it ran longer than max(1000 ms, twice the last build); the first build always finishes. The real case is a cold render after a warm one, for example the first render after the worker's 5-minute idle stop. The specification's own "Questions" section loses this question.

Owner's answers (2026-12-25), after the critic:

2. cache-cliff-Q2: **Two large previews open side by side.** The owner chose "A. Seul le dernier rendu": only the document rendered last keeps all its chunks. The first keystroke after going from one large document to the other renders the evicted part again; the next ones are fast. No new message between the host and the worker. The same holds for the side-by-side view with the HEAD text of the same document, which uses the same cache. Option not taken: every open preview kept whole.
3. cache-cliff-Q3: **Memory after a very large preview is closed.** The owner chose "A. Jusqu'au rendu d'un autre grand document": its entries stay until another document cut into chunks is rendered, as specified. That is about one document more than today's bound; the pull request gives the number of characters held. No signal of the close from the host. Options not taken: eviction when the preview closes; eviction at the close or after a time with no render.
4. cache-cliff-Q4: **One CR or two.** The owner chose "A. Deux CR": this CR ships the cache rule with its tests and measures (C1 to C9, C11, C12 of the first specification); the document of about 400 chunks in the performance campaign (C10) is a second CR, after this one merges. Filed as `perf-campaign-document-over-the-cache-bound`. Routine point 6 above now reads: the pull request of this CR gives the one-time measure at 400 chunks, before and after; the campaign document is the other CR's.

Spec critic (2026-12-25): 7 points, 5 fixes applied without the owner, 2 questions (Q3 and Q4 above; Q2 was the specification's own question). The fixes, for the writer's next run:

- Finding 1: the out-of-scope list holds three points, as C12 says; the second question leaves the "Questions" section.
- Finding 2: the stopped render is worded as above.
- Finding 4: "no longer previewed" is defined by the fact: another render uses that cache (another document, or the HEAD text of the same one). The side-by-side baseline case (`baselineDiff.ts`, `incomingChanges.ts`) is named in the pull request with the answer to Q2.
- Finding 5: the specification says where the `@implements_req` marker of the new `WORK-015` scenario goes (`incrementalSanitize.ts` carries only `TRUST-022` today, `boundedCache.ts` none), or puts the sanitize half in `TRUST-022`.
- Finding 6: the specification names the two changes that touch the same files: CR-684 (`csharp-hostile-line…`, in the running batch) and `renderer-labels-and-long-tag-line-linear` (`highlight.ts`, `incrementalRender.ts`, `SwRS-MDOKFSTUDIO-GFM-007.md`, `requirements/tiers/log.md`, `CHANGELOG.md`).

The critic does not run again: the three answers keep the behaviour the first specification had.

Griller (2026-12-25), on the second specification:

- Reviewed against the answers above: the five fixes and the three owner's answers are applied, nothing dropped. No question left.
- Added by the writer and kept, a routine point that makes the definition of finding 4 exact: a render that reads and writes no entry of a cache evicts nothing from it (a document without code blocks does not evict the highlighted code of a large one). Its evidence is in C5.
- The path of the build queue was wrong in this file (`src/session/…`); corrected above to `src/core/render/buildQueue.ts`, as the specification cites it.
- The specification is final: the critic ran once and does not run again.

