# Read wiki links and citations of a long line in linear time

Found while writing the specification of `renderer-long-line-scans-footnote-directive-bracket` (CR-693, short name `long-line-scans`), which names them as not done. The owner was asked by the Chief of Staff on 2026-12-25 whether they become a change request and answered "Dans ce batch".

After CR-693, one very long line of `[^` or of `[` still takes seconds to render, because two other scans read the same line in more than linear time. Measured by the writer of CR-693 on 2026-12-25 at `main` `ac9561e8` (whole render of a 260-line document, Node 24, Windows, one run each):

| Place | Input | Measured today |
| --- | --- | --- |
| The citations rule of the `markdown-it-myst` package (1.1.0), mainly `isUrlContext` in `dist/citations.js`: at each position it copies the source up to there and searches the last word | `[^` or `[` repeated | about 4 to 5 s of the render at 50 KB |
| `expandWikiLinks` in `src/core/render/mystInlineTransforms.ts`, its `[[target]]` expression: each `[[` reads to the end of the line | `[` repeated | 4 s at 50 KB, 16 s at 100 KB |

With the prototype of CR-693, the whole render of a 50 KB line goes from 6.4 s to 3.5 s (`[^` repeated) and from 10.9 s to 5.6 s (`[` repeated); the rest is these two scans.

What the writer sees: while typing goes on, the preview comes late (10 to 39 s in the runs of CR-693, with the render worker stopped and started again once or twice); the text editor stays responsive.

Wanted: both scans take a time proportional to the text, with the same HTML on every document. The first is in a dependency; the project already patches four MyST dependencies in memory through `scripts/myst-patches.mjs`, `markdown-it-myst` 1.1.0 among them.

The same look found two smaller scans in `prepareDollarAmounts` of the same file (`closingFence`: 0.4 s at 50 KB, 1.1 s at 100 KB; the search for `>` in `protectedRegionEnd`: 18 ms at 50 KB). They are not part of this request.
