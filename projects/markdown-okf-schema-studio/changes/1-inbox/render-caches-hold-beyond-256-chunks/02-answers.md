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

Griller (2026-12-25), on the specification's second question, a routine point: a render stopped by a newer edit ends the worker and empties its caches. Out of this change; the pull request names it with the two other out-of-scope points (it is the same family as the idle stop of the worker). The first question (two large previews side by side) waits for the critic and goes to the owner with its findings.
