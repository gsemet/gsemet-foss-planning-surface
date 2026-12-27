# A keystroke moves changed chunks, not the whole document

Each keystroke moves whole-document payloads on a path that is otherwise incremental. The cost grows with the document size.

Source: the performance and security review of 2026-12-25 (Griller session). The owner, 2026-12-27: filed in P1, not grilled yet. Every anchor below was read at the review and its code was still present on `main` `9bdf633c` (2026-12-27); the line numbers date from the review, so the grill rechecks them first.

## What the review read

- Worker to host: each render result carries the document HTML twice, as `html` and as every `htmlChunks[].html`, all deserialised on the host thread even when one chunk changed (`src/core/render/renderPipeline.ts` near line 261, `src/node-services/renderWorker.ts`).
- Resource scan: `likelyResourceRequests` then runs two global regular-expression scans over the whole joined HTML (`src/session/webview.ts`).
- Host to page: every ready report, patched pages included, posts the whole source text to the page (`src/session/features/viewState.ts`, `src/session/features/rendering.ts`).
- At 2 MB of Markdown this is on the order of 16 MB of strings plus 2 MB of text per keystroke. The review linked it to the host garbage-collection time of the 2026-12-11 profile; that link is a hypothesis.

## What is not known

- The time this costs per keystroke. Nothing was timed. The performance campaign now times a keystroke in a very large document (`chunks`, CR-694), which gives a first figure to start from.

## Wanted

1. First a profile of one keystroke in a large document that separates the transfer and deserialisation, the resource scan and the post of the source text.
2. Then the change the profile supports. The review proposed: send chunks only, and only those whose key changed; scan resources per chunk next to the sanitise cache; post the source text as a delta or on a copy request. This changes the protocol between the worker, the host and the page.
