# Answers

Short name: `long-line-scans`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the items filed during the specification of the lot (the two splits and the two findings of the writers): "Tu mets les nouvelles CR dans le batch"

No question to the owner: nothing here changes what the user sees, except a preview that comes.

Routine points (Griller):

1. Same HTML on every document, byte for byte: the change is in the cost of the scans only, and in where the document is cut into chunks, which stays the same.
2. The four scans are in: `FOOTNOTE_SYNTAX`, `DIRECTIVE_NAME_OR_LABEL` and `BRACKET_TEXT` in `incrementalRender.ts`, and `normalizeAnchors` in `mystInlineTransforms.ts`. If one cannot be made linear with the same output, it is left out and named in the pull request with its measure.
3. The specification confirms each measure on the whole render, not the expression alone, and says what the writer sees today on such a line (a late preview, or none while the render worker is stopped and started again).
4. One test per scan that fails on the old code and reads no clock: it counts what is read at a size and at twice that size (the model: `test/core/comments/inFileReadCost.test.ts`, and the cost tests of `linear-scans`).
5. A seeded random comparison with today's code for each scan, as `linear-scans` does.
6. The pull request gives the times before and after for 50 and 100 KB lines and for 8,000 consecutive labels.
7. The specification names the changes of the batch that touch the same files (`linear-scans`, `cache-cliff`, CR-684) and looks once for other scans of the same shape in the two files: found ones are reported, not fixed.

Spec critic: not due (four scans, same output, tests that fail on the old code; the same shape as `linear-scans`, which had none).

Griller (2026-12-25), on the specification: reviewed against the seven points, nothing dropped, no question. The four scans are in, each with a prototype that gives the same output on random inputs. Corrected by the writer's measures: `BRACKET_TEXT` does finish (26 s alone at 100 KB), and `normalizeAnchors` takes 3 to 7 s of a render with 8,000 labels. The gain is uneven: the footnote and bracket lines stay at seconds because of two scans out of this change (`expandWikiLinks`, and the citations rule of `markdown-it-myst`); the changelog must not claim more. Those two, and the two smaller ones of `prepareDollarAmounts`, are reported to the owner and not filed (point 7). The specification is final.
