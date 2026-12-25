# Read footnotes, labels and brackets of a long line in linear time

Short name: `long-line-scans`. Destination: running batch batch-16.

## Goal

One very long line, or thousands of `(label)=` lines in a row, no longer delays the preview because of the four scans below. Their time becomes proportional to the text. Every document renders to the same HTML, byte for byte, and is cut into chunks at the same places.

The gain differs by scan. The directive line becomes instant. The footnote and bracket lines render about twice as fast, and still take seconds at 50 KB, because two other scans read the same line (see "Out of scope").

## The four scans today

All are in `src/core/render/`. The code was read at `main` `ac9561e8`, where both files are the same as at `ab2b3c5a`.

1. **Footnotes**: `FOOTNOTE_SYNTAX` in `incrementalRender.ts`, run by `splitIntoRenderChunks` on the whole text. Each `[^` reads to the end of the run of characters that holds no space and no `]`.
2. **Directive names**: `DIRECTIVE_NAME_OR_LABEL` in the same file, run by `readLabelsAndReferences` on each line that has a `:`. At each space of a long run, it reads the rest of the run again.
3. **Bracket texts**: `BRACKET_TEXT` in the same file, run by `chunkContexts` on each chunk. Each `[` reads up to the next `]` or blank line. It runs only when the document is cut into chunks and has at least one link definition (`[x]: url`).
4. **Consecutive labels**: `normalizeAnchors` in `mystInlineTransforms.ts`. For each label it:
   - walks over the labels after it;
   - copies the children of the next paragraph or heading;
   - reads the whole text of the next heading;
   - or inserts a row in the middle of the list of blocks.

The first three run before any cache, on every render of a document of at least 16,384 characters. The second and third also need at least 120 lines.

### Measures

Whole render (`renderMyst`) of a 260-line document that holds the line or the labels, on 2026-12-25, Node 24.22.2, Windows, one run each. "Prototype" is today's code with the replacements described below. Times varied by up to a factor of two between runs.

| Input | Whole render today | The scan in it | Whole render, prototype | The scan in it |
| --- | --- | --- | --- | --- |
| `[^` repeated, 50 KB | 6.4 s | 2.0 s | 3.5 s | 2 ms |
| `[^` repeated, 100 KB | 18.2 s | 6.5 s | not run | not run |
| `:name: a`, spaces, `b`, 50 KB | 2.9 s | 2.8 s | 25 ms | 2 ms |
| the same, 100 KB | 11.5 s | 11.2 s | not run | not run |
| `[` repeated, with a link definition, 50 KB | 10.9 s | 5.5 s | 5.6 s | 2 ms |
| the same, 100 KB | 51.1 s | 25.0 s | not run | not run |
| 8,000 labels before a paragraph | 8.1 s | 3.3 s | not run | 13 ms (function alone) |
| 8,000 labels before a heading | 13.0 s | 7.1 s | not run | 9 ms (function alone) |

For the first three inputs, "the scan" is the whole of `splitIntoRenderChunks`.

Two figures of the request are corrected:

- `BRACKET_TEXT` does finish: alone, 7 s at 50 KB and 26 s at 100 KB.
- `normalizeAnchors` is not the mildest: the 458 ms was the function alone, and it takes 3 to 7 s in a render.

In the renders with 8,000 labels, `resolveAnchorIds` takes another 3 to 4 s. `linear-scans` (CR-686) fixes that one.

### What the writer sees today

The preview comes late, and always comes in the end. This was run with the real build queue (`buildQueue.ts`) and a real render worker (`renderWorker.ts`), without a VS Code window, by adding a 50 KB line to an open document and going on typing:

| Line | An edit every | First new preview | Worker stopped and started again |
| --- | --- | --- | --- |
| `[` repeated | 300 ms | after 37 s | once |
| `[` repeated | 1.2 s | after 39 s | twice |
| `:name:` and spaces | 300 ms | after 23 s | once |
| `:name:` and spaces | 1.2 s | after 10 s | once |

- Until then the page keeps its old content. The text editor stays responsive, since the render runs in the worker.
- The worker is stopped when a newer edit is due and the render has run longer than the larger of 1 s and twice the last render. That limit grows with each stop, so a render ends up finishing.
- When a document that already holds the line is opened, the first render is never stopped: the preview comes after the whole render time.

## What changes

The coder may write a replacement differently, provided the output stays the same and the evidence holds. If one scan cannot be made linear with the same output, it is left out and the pull request names it with its measure. The prototype shows no such case.

### Footnotes and bracket texts

Remove the final `\]` from the expression and make it global. After each match, test in code whether the next character is `]`:

- it is: this is the match of today. For brackets, the search goes on after the `]`;
- it is not: the search goes on from the end of what was read. Any other start inside that text would stop at the same place and fail too.

The first match and its captured text stay the same: in `[a [b]`, the text is still `a [b`.

### Directive names

Capture up to the end of the line: `/^[ \t]*:(?:name|label):[ \t]*(\S.*)$/u`. The spaces and tabs at the end need no expression, because `normalizeLabel`, the only reader of the result, already trims them. Keep the `.`: a line that holds U+2028 or U+2029 does not match today, and must not.

### Consecutive labels

Handle each run of consecutive `mystTarget` nodes once: find the block after the run once, read the heading text once, collect the icons, then write the new lists once. The following stays as today:

- The icons in the paragraph or heading are in reverse order: the last label comes first.
- Before any other block, or at the end, each row comes just before its own label.
- A label that `LABEL_NAME` refuses gets no icon and does not break the run.
- The heading text given to a bare `{ref}` does not include the icons.
- Labels inside other blocks are handled too, at every depth.

### Checked on the prototype

Random inputs, today's code against the prototype, gave no difference:

- 300,000 texts for each of the three expressions, of which 10,872 (footnotes), 76,926 (directives) and 91,060 (brackets) matched;
- 60,000 trees through `normalizeAnchors`, of which 54,220 had labels.

## Tests

1. **Cost: one test per scan, with no clock.** Each counts what is read at a size and at twice that size, and asserts that the count per character (or per label) does not grow. Each fails on today's code, asserts the result, checks that something was counted, and restores what it replaced even when it fails. The models are `test/core/comments/inFileReadCost.test.ts` and the cost tests of `linear-scans`. Do not follow `test/core/render/linearScans.test.ts`, whose limits are in milliseconds.
   - *The three expressions*: one call hides the whole cost, so counting calls is not enough. The method of `linear-scans` (the length read from each start position) does not see the directive scan, which reads again from a single start. This was tried and works for all three: replace `RegExp.prototype.exec` during the call, and run each expression that reads the long line through a small backtracking matcher that counts the characters tried. Leave out the `split` into lines. Results, in steps per character:

     | Line | Today, 200 then 400 characters | Prototype |
     | --- | --- | --- |
     | `[^` repeated | 255, then 505 | 4.1, then 4.1 |
     | `:name: a`, spaces, `b` | 105, then 205 | 3.3, then 3.1 |
     | `[` repeated | 305, then 605 | 5.1, then 5.1 |

   - The document of these tests must really be scanned: over 16,384 characters and 120 lines, and with a link definition for the brackets.
   - *Labels*: count the reads of the nodes and of the children lists, before a paragraph, before a heading, and before a list. The walk, the copy of the children, the heading text and the insertion must each be visible to the count. This counting was not tried.
2. **Same result**: one seeded random comparison per scan in `test/core/render/scanEquivalence.test.ts`, with today's code kept as the reference. Each asserts that a good share of its inputs match, or have labels.
   - Text pieces include `[`, `[^`, `]`, line breaks, blank lines, tabs, no-break spaces, U+2028, quotes, emoji and lone surrogates.
   - Trees include refused and missing labels, nested blocks, every kind of next block, no next block, and `{ref}` with and without text.
   - The places where documents are cut, and the link definitions each chunk receives, are compared too.
3. No existing assertion changes.

## Requirements

Both requirements are `proposed`, so no owner approval is needed. Each gets one boundary scenario, with the next free number at the time of the change (`linear-scans` adds one to each too, and `cache-cliff` one to `WORK-015`), and a line in its verification notes:

- `SwRS-MDOKFSTUDIO-WORK-015`: a large document with one long line of `[^`, of `[`, or of spaces after `:name:`. The work to cut the document grows in proportion to its length, and it is cut at the same places.
- `SwRS-MDOKFSTUDIO-MYST-010`: thousands of consecutive labels before one block. The work to place the icons grows in proportion to their number, and the icons and their order do not change.

`splitIntoRenderChunks` and `normalizeAnchors` already have their `@implements_req` markers; they move with the code if it moves. The cost tests carry `@tests_req` for these scenarios. Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Commit, changelog, documentation

- Commit type `perf`, with no scope.
- One `perf:` line in `CHANGELOG.md` under `## Unreleased`, with a before and an after figure for each scan and the short name `long-line-scans`. It must not claim that every long line is fast: the footnote and bracket lines still take seconds.
- No syntax, setting, command, message or style changes, so the writing skill, `docs/cfm/` and the user documentation stay as they are.

## Changes of the batch that touch the same files

Whichever merges later is rebased and keeps the intent of the others.

| Change | Shared files |
| --- | --- |
| CR-686 `linear-scans` | `incrementalRender.ts` (`splitIntoRenderChunks`, the tags of a line), `mystInlineTransforms.ts` (`resolveAnchorIds`), `scanEquivalence.test.ts`, `WORK-015`, `MYST-010`, `log.md`, `CHANGELOG.md` |
| CR-687 `cache-cliff` | `incrementalRender.ts` (`chunkCache`, `renderChunkedDocument`), `WORK-015`, `log.md`, `CHANGELOG.md` |
| CR-684 (C# line colouring) | `log.md` and `CHANGELOG.md` only: it changes `highlight.ts`, not the two source files of this change |

## Out of scope

The pull request names these as not done. The first two are why the footnote and bracket lines stay slow:

| Place | Input | Measured today |
| --- | --- | --- |
| The Markdown parser, mainly `isUrlContext` in the citations rule of the `markdown-it-myst` package (already named by `linear-scans`) | `[^` or `[` repeated | about 4 to 5 s of the render at 50 KB |
| `expandWikiLinks` in `mystInlineTransforms.ts`, its `[[target]]` expression (found while writing this specification) | `[` repeated | 4 s at 50 KB, 16 s at 100 KB |
| `prepareDollarAmounts` in the same file, `closingFence` (found the same way) | a line of code spans in a text with a `$` | 0.4 s at 50 KB, 1.1 s at 100 KB |
| `prepareDollarAmounts`, the search for `>` in `protectedRegionEnd` (found the same way) | `<a ` repeated in a text with a `$` | 18 ms at 50 KB, 0.2 s at 100 KB |

These came from one look at the other scans of the two files. In `incrementalRender.ts`, reading the other expressions showed none of the same shape, apart from the tags of a line, which `linear-scans` fixes.

## Evidence

- **C1**: The cost test of the footnotes is red on the code before this change and green at the head. The output of both runs shows the counts at the two sizes.
- **C2**: The same for the directive names.
- **C3**: The same for the bracket texts.
- **C4**: The same for the consecutive labels, before a paragraph, a heading and a list.
- **C5**: No cost test reads a clock or sets a time limit, as reading their code shows.
- **C6**: The four comparison tests are green, with the number of inputs and of inputs that matched or had labels.
- **C7**: The Markdown documents of `docs/` and of the test fixtures, rendered with the base and with the head, give the same HTML byte for byte and the same chunks. The number of documents compared is given.
- **C8**: The pull request gives the times before and after, on one machine, for lines of 50 and 100 KB of each of the three kinds and for 8,000 consecutive labels, before a paragraph and before a heading. Each has the whole render and the scan alone. No test depends on these figures.
- **C9**: The pull request names the scans of "Out of scope", says that the footnote and bracket lines stay slow because of the first two, and names any of the four scans left out, with its measure.
- **C10**: The two requirements hold their new scenario, linked to its test, and `just requirements-lint` passes.
- **C11**: `just check` passes on the rebased head before the push, and the CI of the pull request is green at the pushed head.

## Questions for the Chief of Staff

None blocks the work. One for later: should `expandWikiLinks` and the citations rule become a change request? Without them, a 50 KB line of `[` still takes about 5 s after this change. `02-answers.md` says that scans found on the way are reported and not fixed, so they are out here.
