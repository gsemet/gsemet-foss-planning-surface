# Render thousands of labels and one long tag line in linear time

## Goal

A writer whose document holds thousands of `(label)=` lines, or one very long line of tags that are never closed, no longer waits seconds for the preview after each keystroke because of the two scans below. Their time becomes proportional to the text. Every document renders to the same HTML, byte for byte.

This covers these two scans only. Other scans of the renderer stay slow on some inputs (see "Out of scope").

## The two scans today

Both are in `src/core/render/`, read at `main` `ab2b3c5a`.

1. **Label ids**: `resolveAnchorIds` in `mystInlineTransforms.ts`. For each label it searches the whole HTML with `html.includes(' id="<label>"')`.
2. **Tags of a line**: `HTML_OPEN_OR_CLOSE`, run by `splitIntoRenderChunks` in `incrementalRender.ts`. For each `<word ` with no `>` after it, `[^>]*?` reads to the end of the line. This runs before any cache.

Measured on 2026-12-25 on the function alone, Node 24.22.2, Windows, one run each. "Prototype" is today's code with the replacements described below.

| Input | Today | Prototype |
| --- | --- | --- |
| 2,000 labels (1.1 MB of HTML) | 816 ms | 3 ms |
| 4,000 labels (2.2 MB) | 3,163 ms | 4 ms |
| 8,000 labels (4.4 MB) | 12,747 ms | 8 ms |
| one line of `<a `, 50 KB | 479 ms | 2 ms |
| one line of `<a `, 100 KB | 1,764 ms | 1 ms |
| one line of `<a `, 200 KB | 7,367 ms | 13 ms |

## What changes

The coder may write either replacement differently, provided the output stays the same and the evidence below holds.

### Label ids: `resolveAnchorIds`

Read the ids of the HTML once into a set, then look each label up in it:

- Collect them from the HTML the function receives, before any replacement, with ` id="([A-Za-z0-9_.:-]+)"`.
- Use these characters, the ones `LABEL_NAME` (`src/core/mapping/labelRename.ts`) allows, and not `[^"]*`. With `[^"]*`, the text ` id=" id="a"` hides the id `a`, which today's search finds.
- Keep the rest: the early return when there is no placeholder, and the `labels.has(label)` test.

### Tags of a line: `splitIntoRenderChunks`

Give the expression only the part of the line up to its last `>`, after the HTML comments are removed as today. A line with no `>` has no tag to count.

Every match ends with a `>`, so nothing after the last one can match. Before it, each `<word ` finds its `>`, and the search goes on after that. `HTML_OPEN_OR_CLOSE` itself does not change, nor do the depth count and the places where the document is cut.

### Checked on the prototype

Random inputs, today's code against the prototype, gave no difference:

- 400,000 texts through `resolveAnchorIds`, 318,528 of which it changed;
- 20,000 documents through `splitIntoRenderChunks`, 7,554 of which were cut into chunks.

## Tests

1. **Cost, one test per scan, with no clock.** Each test counts the characters read at a size and at twice that size, and asserts that the count per character of input does not grow with the size. It must fail on today's code. Small sizes are enough (100 and 200 labels, 200 and 400 tags).
   - Follow `test/core/comments/inFileReadCost.test.ts` (CR-668), which counts calls. Do not follow `test/core/render/linearScans.test.ts`, whose limits are in milliseconds. Put these tests in a file of their own.
   - *Labels*: replace `String.prototype.includes` and `indexOf`, and `RegExp.prototype.exec`, during the call. Add up what each call reads: up to the match, or to the end when there is none. On the prototype this gives 2 reads per character at both sizes; on today's code, 101 then 201.
   - *Tags*: one call of the expression hides the whole cost, so counting calls is not enough. For each `exec` on the long line, run a sticky copy of the same expression at each start position on the line followed by `>`; the length of its match is what that attempt reads. On the prototype this gives 8 reads per character at both sizes, all from the other expressions; on today's code, 109 then 209. Leave out calls on the whole document: `split` calls `exec` at every position and swamps the count.
   - The labels test uses labels whose id the HTML does not carry elsewhere. The tags test uses a document that `splitIntoRenderChunks` really scans, over its minimum length and line count.
   - Each test also asserts the result, and that something was counted. It restores what it replaced even when it fails.
2. **Same result.** In `test/core/render/scanEquivalence.test.ts`, one seeded random comparison per scan, with today's code kept as the reference. Each asserts that a good share of its inputs is changed (labels) or cut into chunks (tags).
   - Label pieces include ids present and absent, placeholders of unknown labels, and ` id=" id="a"`.
   - Tag pieces include open, closed, self-closed (`<div/>`, `<div />`) and void tags, tags never closed before and after a `>`, and HTML comments.
3. No existing assertion changes.

## Requirements

Both requirements are `proposed`, so no owner approval is needed. Each gets one boundary scenario, with the next free number at the time of the change, and a line in its verification notes:

- `SwRS-MDOKFSTUDIO-MYST-010`: a document with thousands of labels; the work to give the icons their ids grows in proportion to the document, and no id is duplicated. Add `@implements_req` for it on `resolveAnchorIds`, which has no marker today.
- `SwRS-MDOKFSTUDIO-WORK-015`: a large document with one long line of tags never closed; the work to read the tags of the line grows in proportion to its length, and the document is cut at the same places. `splitIntoRenderChunks` already has the marker.

The cost tests carry `@tests_req` for these scenarios. Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Commit, changelog, documentation

- Commit type `perf`, with no scope: scopes are for `fix` and `feat` only.
- One `perf:` line in `CHANGELOG.md` under `## Unreleased`, with a before and an after figure for each scan, and the CR reference with the short name `linear-scans`. It names the two inputs and does not claim that every long line is fast.
- No syntax, setting, command, message or style changes, so the writing skill, `docs/cfm/` and the user documentation stay as they are.

## Out of scope

The pull request names the first three as not done:

- the upstream scans of `markdown-it-myst` (citations and roles) on one long line;
- the footnote tail;
- the stack overflow on thousands of unclosed tags.

A neighbouring scan of the same kind is reported in the pull request, not fixed. These were found while writing this specification:

| Place | Input | Measured today |
| --- | --- | --- |
| `FOOTNOTE_SYNTAX` in `incrementalRender.ts` | `[^` repeated | expression alone: 50 KB 2.4 s, 100 KB 10.1 s |
| `DIRECTIVE_NAME_OR_LABEL` in the same file | `:name: a`, many spaces, `b` | expression alone: 50 KB 3.1 s, 100 KB 12.9 s |
| `BRACKET_TEXT` in the same file | `[` repeated | expression alone: 50 KB and 100 KB did not finish in several minutes |
| `normalizeAnchors` in `mystInlineTransforms.ts` | consecutive labels with no block between them | read in the code: each label walks over the labels after it; 8,000 labels took 458 ms |

## Evidence

- **C1**: The cost test of the label ids is red on the code before this change and green at the head. The output of both runs shows the counts at the two sizes.
- **C2**: The same for the cost test of the tags of a line.
- **C3**: Neither cost test reads a clock or sets a time limit, as reading their code shows.
- **C4**: The two comparison tests are green, with the number of inputs and of inputs changed or cut.
- **C5**: The Markdown documents of `docs/` and of the test fixtures, rendered with the base and with the head, give the same HTML byte for byte. The number of documents compared is given.
- **C6**: The pull request gives the times before and after, on one machine, for 2,000, 4,000 and 8,000 labels and for one line of 50, 100 and 200 KB, and says what was timed. These figures are a report; no test depends on them.
- **C7**: The pull request names the three points not done and the neighbouring scans found.
- **C8**: The two requirements hold their new scenario, linked to its test, and `just requirements-lint` passes.
- **C9**: `just check` passes on the rebased head before the push, and the CI of the pull request is green at the pushed head.

## Questions for the Chief of Staff

None blocks the work. One point to know: `02-answers.md` says that CR-666 counted steps, but the tests it shipped (`linearScans.test.ts`) have time limits. This specification keeps the decision, a test with no clock, and takes CR-668 as the model.
