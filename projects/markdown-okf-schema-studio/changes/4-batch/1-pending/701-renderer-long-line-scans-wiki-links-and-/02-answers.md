# Answers

Short name: `wiki-citation-scans`

Destination: running batch batch-16.
The owner (2026-12-25, asked by the Chief of Staff whether the two scans that `long-line-scans` (CR-693) leaves out become a change request: "On en fait une CR ?"), verbatim: "Dans ce batch". The Chief of Staff passed the item to this Griller session ("revue perf et sécurité") to file, grill and have specified; the answer was read in the Chief of Staff's thread.

No question to the owner: nothing here changes what the user sees, except a preview that comes sooner.

Routine points (Griller):

1. Same HTML on every document, byte for byte: the change is in the cost of the two scans only.
2. Two scans are in: the `[[target]]` expression of `expandWikiLinks` in `src/core/render/mystInlineTransforms.ts`, and the citations rule of `markdown-it-myst` (`isUrlContext` in `dist/citations.js`, and any other part of that rule that reads the line again at each position, which the specification finds by measure).
3. The citations rule is in a dependency. It is corrected by one more in-memory patch in `scripts/myst-patches.mjs`, as the existing performance patch of `markdown-it-myst` 1.1.0 (`patchTightness`) is: pinned to the reviewed version and content, failing loudly on any other, with its reason in the file and in "Dependency overrides" of `CONTRIBUTING.md`, and when to remove it. No package version changes. Both parser paths get the same patch (the esbuild bundle and Node-run code).
4. If one of the two cannot be made linear with the same output, it is left out and named in the pull request with its measure.
5. The specification confirms each measure on the whole render, on the code after `long-line-scans`, and says what remains slow after this change on a 50 and a 100 KB line of `[^` and of `[`. If another scan still holds such a line at seconds, it is reported, not fixed.
6. One test per scan that fails on the old code and reads no clock: it counts what is read at a size and at twice that size (the model: the cost tests of `long-line-scans`). For the patched rule, the test runs the patched package, as the bundle does.
7. A seeded random comparison with today's code for each scan, as `long-line-scans` does; for the citations rule, the unpatched package is the reference, and the inputs include `@`, `[`, `]`, `;`, braces, addresses and e-mail-like words.
8. The pull request gives the times before and after for 50 and 100 KB lines of `[^` and of `[`, whole render and scan alone.
9. It starts after `long-line-scans` (CR-693) is merged (`depends.json`): both change `mystInlineTransforms.ts` and `test/core/render/scanEquivalence.test.ts`, and the measures of this change are read on top of that one. The specification names the other changes of the batch that touch the same files (`linear-scans` CR-686, `cache-cliff` CR-687).
10. Out, named in the pull request: the two smaller scans of `prepareDollarAmounts` (`closingFence`, and the search for `>` in `protectedRegionEnd`).
11. The changelog line gives the figures measured and claims no more than them.

Spec critic: not due (two scans, same output, tests that fail on the old code, the same shape as `long-line-scans`; the dependency patch follows an existing one of the same package).

Griller (2026-12-25), on the specification: reviewed against the eleven points, nothing dropped, no question. Kept from the writer: a third scan of the same citations rule is in, under point 2 (the citation expression on a long key followed by a line break: 14.4 s at 50 KB today), with its own cost test, whose counting method was not tried; `parseLinkLabel` stays called exactly as today; `SwRS-MDOKFSTUDIO-PREVIEW-011` gets a wider title and statement, since it speaks of directives only. Measured on the prototype of CR-693 applied in memory, one run each, with times that varied by up to a factor of three: a 50 KB line of `[` goes from 5.3 s to 0.1 to 0.3 s; the pull request measures again on the merged code. No other scan then holds such a line at seconds. The specification is final.
