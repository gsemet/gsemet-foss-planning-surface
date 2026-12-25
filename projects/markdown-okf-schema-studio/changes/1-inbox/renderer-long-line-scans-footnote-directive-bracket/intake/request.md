# Long lines: footnote, directive and bracket scans in linear time

Found by the spec-writer of `renderer-labels-and-long-tag-line-linear` (short name `linear-scans`) on 2026-12-25, at `main` `ab2b3c5a`. That change fixes two other scans and reports these in its pull request as not done.

## Request

One long line of a document must not make the preview wait seconds or minutes because of these scans. Their time becomes proportional to the text, with the same HTML as today on every document.

## The scans, as measured by the writer

Node 24.22.2, Windows, one run each, the expression alone (not the whole render).

| Place | Input | Today |
| --- | --- | --- |
| `FOOTNOTE_SYNTAX` in `src/core/render/incrementalRender.ts` | `[^` repeated on one line | 50 KB: 2.4 s; 100 KB: 10.1 s |
| `DIRECTIVE_NAME_OR_LABEL` in the same file | `:name: a`, many spaces, `b` | 50 KB: 3.1 s; 100 KB: 12.9 s |
| `BRACKET_TEXT` in the same file | `[` repeated on one line | 50 KB and 100 KB: not finished after several minutes |
| `normalizeAnchors` in `src/core/render/mystInlineTransforms.ts` | consecutive `(label)=` lines with no block between them | 8,000 labels: 458 ms; each label walks over the labels after it |

The three expressions of `incrementalRender.ts` run when the document is cut into chunks, before any cache, on every render.

## To settle at the grill

- Confirm each measure on the whole render, and whether the render worker is stopped and started again on such a line (what the writer sees: a late preview, or none).
- Which of the four are in: `BRACKET_TEXT` is the worst; `normalizeAnchors` is the mildest.
- A test per scan that fails on the old code and reads no clock, as `linear-scans` does (model: `test/core/comments/inFileReadCost.test.ts`).
- Changes that touch the same file: `linear-scans`, `render-caches-hold-beyond-256-chunks`, and CR-684 in the running batch.
