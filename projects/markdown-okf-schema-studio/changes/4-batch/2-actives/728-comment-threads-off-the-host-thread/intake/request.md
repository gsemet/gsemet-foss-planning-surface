# Comment threads: whole-document parses leave the host thread

Comment threads are read and placed on the extension host thread, with whole-document parses. The cost grows with the document and blocks every extension of the host while it runs.

Source: the performance and security review of 2026-12-25 (Griller session). The owner, 2026-12-27: filed in P1, not grilled yet. Every anchor below was read at the review and its code was still present on `main` `9bdf633c` (2026-12-27); the line numbers date from the review, so the grill rechecks them first.

## What the review read

- Listing threads: after every render and every ready report of a document that holds in-file threads, `postedDocumentThreads` runs one full `mystParse` of the document on the host thread (`src/core/comments/inFileSource.ts`, `engine.mystParse` near line 355). A 4-entry cache keyed by the exact text does not help while typing.
- Creating a comment: `planNewThread` runs `topLevelBlocks` (a full parse), `readThreadSource` before and after (two full parses), `shownUrls` when an address is involved, two or three markdown-it renders of the whole text, then `renderMyst` on the text before and after (`src/core/comments/inFilePlacement.ts`, `src/session/features/comments.ts`, `src/session/features/documentComments.ts`).
- Cold host cache: the host has its own chunk cache, separate from the render worker's, so the first comment renders the whole document on the host thread.

## What is not known

- The share of these calls in the measured times. The 2026-12-20 performance report gives 2.0 to 2.2 s for the first thread action and 1.7 s for Save at 2 MB, with no profile. That these calls are the cause is likely, not proven.

## Wanted

1. First a measure: a profile of a thread listing and of a comment creation in a large document with threads, that says where the time goes.
2. Then the change the measure supports. The review proposed to run thread reading and the placement check in the render worker, which already holds the engine and a warm chunk cache, or to check only the chunks the markers touch. Moving this work to the worker is a design change.

## Related

- Backlog P3 `overlapping-thread-comments-repeated-work`: repeated work on overlapping threads in a malformed file.
- The in-file read cost test `test/core/comments/inFileReadCost.test.ts` is the existing model of a cost test for this code.
