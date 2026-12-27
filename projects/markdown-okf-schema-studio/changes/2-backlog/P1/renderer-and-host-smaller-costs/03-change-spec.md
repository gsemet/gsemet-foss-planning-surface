# Remove six smaller costs of the renderer and the host

Short name: `smaller-costs`. Destination: batch-16, before release 1.19.0.

## Goal

- A long line with a `$` no longer holds the preview for seconds.
- In the Auto width mode, a page with many tables opens, resizes and zooms without a wait of seconds.
- A render no longer starts a Git process to read the author's name.
- The first edit after a pause is as quick as the others while the preview is visible.
- A document with thousands of footnotes renders in a time proportional to their number.
- A document with thousands of nested tags shows a page cut at a visible marker, not an error.

Except for that last point, pages, widths and author names stay the same.

## Status of the decisions

This item was not grilled, so no answer backs the solutions below.

- **From the intake**: the directions of points 3, 4 and 6 (cache the name; keep the worker while a preview is visible; cap the depth before the tree passes).
- **From an existing requirement**: what the user sees in point 6. Scenario S7 of `SwRS-MDOKFSTUDIO-TRUST-009` asks for no error, a visible marker below 256 levels and the diagnostic `truncated-depth`.
- **Proposed by this specification**: everything else. The Chief of Staff confirms it by accepting the specification.

## The costs today

Read and measured at `main` `1b846272` on 2026-12-27: Windows, Node 24.22.2, one run each, in Node or in Chromium, not in a real VS Code window. "Prototype" is a change made in memory, outside the repository.

### 1. Dollar amounts

`prepareDollarAmounts` in `src/core/render/mystInlineTransforms.ts`, timed alone:

| Input repeated on one line | 50 KB | 100 KB | 200 KB |
| --- | --- | --- | --- |
| a backtick, a space, `$`, a space | 194 ms | 679 ms | 2944 ms |
| `$`, a backtick, a space | 176 ms | 720 ms | 2642 ms |
| `<a $` | 17 ms | 62 ms | 226 ms |
| `<a`, after one `$` | 27 ms | 95 ms | 354 ms |

- `closingFence` goes back to the start of the line and copies the text up to there at each backtick.
- A `<` followed by a letter, with no `>` after it, searches to the end of the text each time.

### 2. Auto width mode

`src/page/modules/widthMode.ts` and `widthVerdicts.ts`, in Chromium, with tables of 30 cells and without the shipped style sheet:

| Tables | First measure today | First measure, prototype | Pass with no change, today |
| --- | --- | --- | --- |
| 250 | 280 ms | 104 ms | 54 ms |
| 500 | 882 ms | 144 ms | 106 ms |
| 1000 | 3198 ms | 292 ms | 208 ms |
| 2000 | 12562 ms | 608 ms | 422 ms |

- **The largest cost is not in the intake.** For each table in turn, `tableMinimum` adds a probe element, reads its width and removes it, so the browser computes the layout again for each table. The prototype adds all the probes, reads them all, then removes them all. On 60 mixed tables it gave the same widths and marks as today.
- Each subtree is serialised twice per pass, by `keep` and by `remember`, as the intake says.
- The quadratic part of `eligibleWrappers` costs 1 ms at most at 2000 tables.
- The Margin mode, the default, does none of this work.

### 3. The author's name

With an empty `comments.authorName`, `refreshThreadAuthor` reaches `repository.getConfig("user.name")` (`src/host-vscode/headBaseline.ts`) at each render.

- In the source of VS Code's Git extension, this call runs `git config --get --local user.name`. So each call starts a process, which took about 26 ms here.
- **It reads the repository's own configuration only.** A name set with `git config --global` is not found, and the comment is signed with the operating system's user name. The setting's description promises "your Git `user.name`". See question 1.

### 4. The render worker

`DEFAULT_IDLE_MS` in `src/node-services/renderWorker.ts` is 300 000 ms. Timed in a worker thread:

| Document | First render | One-word edit | Same edit after a stop |
| --- | --- | --- | --- |
| 0.10 MB | 1017 ms | 87 ms | 992 ms |
| 0.61 MB | 4374 ms | 98 ms | 4666 ms |
| 2.03 MB | 6235 ms | 153 ms | 6050 ms |

Keeping the worker keeps its memory. The process grew by about 40 MB with the 0.61 MB document and 210 MB with the 2.03 MB one (rough figures).

### 5. Footnotes

Whole render:

| Notes | Today | Prototype |
| --- | --- | --- |
| 2 000 | 368 ms | 264 ms |
| 4 000 | 1117 ms | 490 ms |
| 8 000 | 2661 ms | 967 ms |
| 16 000 | 9955 ms | 1942 ms |

`footnote_tail` of `markdown-it-footnote` 4.0.0 copies the whole token list for each note (`state.tokens = state.tokens.concat(tokens)`). The prototype appends to the list instead, and the HTML was identical at the four sizes. `footnoteLabelLines` is then the largest function left: 129 ms at 8 000 notes.

### 6. Deep nesting

The render throws "Maximum call stack size exceeded" in the project's tree passes, not in the parser, for the cases traced.

| Input, one per line | Main thread | Worker thread, as in VS Code |
| --- | --- | --- |
| `<div>` | passes at 2 000, throws at 4 000 | passes at 12 000, throws at 16 000 |
| `<span>` | passes at 2 000, throws at 4 000 | passes at 8 000, throws at 16 000 |
| `<p>` | passes at 2 000, throws at 4 000 | passes at 16 000 |
| `<details>` | passes at 2 000, throws at 4 000 | passes at 16 000, throws at 32 000 |
| `:::{note}` | passes at 500, throws at 1 000 | passes at 2 000 (5.7 s), throws at 4 000 |

The main thread is what the web and embedded Studio and the in-process fallback use.

A prototype cut the tree at 600 levels of nodes before the passes, on the main thread. Nothing threw any more: 32 000 `<span>` took 198 ms and 2 000 `:::{note}` took 1.7 s. The HTML was unchanged at 300 levels of `<div>`, `<span>` and `<details>`, and at 200 levels of `:::{note}`.

## What changes

The coder may write a solution differently if the output stays the same and the evidence holds. A point that cannot meet its evidence is left out, and the pull request names it with its measure.

1. **Dollar amounts** (`src/core/render/mystInlineTransforms.ts`): both scans become linear. What `closingFence` needs from the start of a line is read once per line, and a failed search for `>` is not repeated. The returned text is identical.
2. **Auto width mode** (`src/page/modules/widthMode.ts`, `widthVerdicts.ts`): the probes of all the tables to measure are added together, read together, then removed. `remember` reuses the text `keep` has just computed for the same element. `eligibleWrappers` uses a set, with no gain claimed. Widths and marks are identical.
3. **Author's name** (`src/host-vscode/headBaseline.ts`): the name is kept per repository. It is read again when the Git extension reports a state change, when the settings change and when a preview opens. A failed read is not kept. Known limit: a name changed by `git config` during a session may be seen only at the next of these events.
4. **Render worker** (`src/node-services/renderWorker.ts`, its port `src/host-api/previewRenderer.ts` and the code that knows which previews are visible): the worker does not stop while a preview is visible. The 5 minutes start when the last visible preview is hidden or closed. Closing the extension still stops it at once.
5. **Footnotes** (`scripts/myst-patches.mjs`): a reviewed patch of `markdown-it-footnote` 4.0.0 appends the tokens instead of copying the list. Like the other patches, it refuses another version or another content, and it applies to the bundles and to the tests; the file filter of `mystPatchPlugin` must include the package. `footnoteLabelLines` (`src/core/render/mystFootnotes.ts`) becomes linear if its result stays the same.
6. **Deep nesting** (`src/core/render/mystRenderer.ts`): a cap cuts the tree before the first tree pass, and again after a pass that turns raw HTML into nodes. The cap itself does not recurse. It is high enough that the sanitizer still makes the visible cut at 256 levels, with its marker and its diagnostic, and low enough that no pass overflows on the main thread. The prototype's 600 is a starting value. A document the sanitizer does not cut today keeps its HTML.

## Tests

- Points 1 and 5: cost tests that count steps, without a clock, on the model of `test/core/render/longLineCost.test.ts`, and an equality test against the previous code on ordinary and hostile texts.
- Point 2: in `test/page/widthVerdictsInChromium.test.ts`, the number of serialised elements per pass, and probes grouped before the first read; the existing width tests pass unchanged.
- Point 3: in `test/host-vscode/headBaselineUserName.test.ts`, one read for several renders, then a new read after each of the three events.
- Point 4: in `test/node-services/renderWorker.test.ts`, no stop while a preview is visible, and a stop after the delay once none is.
- Point 5: `test/build/mystSourcePatches.test.ts` covers the new patch.
- Point 6: each input of the table at 16 000 lines (`:::{note}` at 2 000) renders on the main thread without an error, with the marker and `truncated-depth` after the sanitizer.

## Requirements

New scenarios take the next free number of their requirement, with the `@implements_req` and `@tests_req` markers.

- `MYST-025`: a long line with dollar signs is read in linear time.
- `PREVIEW-020`, `PREVIEW-022` or `PREVIEW-025`, whichever holds the measured behaviour: the Auto mode groups its measures.
- `REVIEW-016`: when the Git name is read again.
- `WORK-004`: the worker stays while a preview is visible. Its verification notes, which hold the 5-minute stop, are updated.
- `EDIT-049` and `PREVIEW-011`: the footnote patch.
- `TRUST-009`: S7 already states the result; it gains the unclosed-tag inputs.

Then `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Commit, changelog and documentation

- `CHANGELOG.md`, "Unreleased": one `perf:` line for points 1 to 5 and one `fix:` line for point 6, with the figures measured by the pull request. Point 2 and point 4 are the ones a user can notice most.
- CONTRIBUTING.md, "Dependency overrides": the patch of `markdown-it-footnote`.
- The release notes of 1.19.0 follow if this change merges before them.

## Out of scope

- Rendering a document with footnotes chunk by chunk: `WORK-015` S14 states the whole render on purpose.
- Keeping the cache when a render in progress is aborted.
- Keeping the cache outside the worker thread, the intake's other proposal for point 4.
- Serialising no element at all in a pass where nothing changed.
- Reading the global Git name, unless question 1 is answered yes.

## Evidence

- **C1**: at the head under test, `prepareDollarAmounts` on each of the four inputs of point 1 takes at most 3 times longer at 200 KB than at 100 KB, and its output equals that of `1b846272`.
- **C2**: the first Auto measure of 2000 tables in Chromium takes less than a quarter of its time at `1b846272` on the same machine, with the same widths and marks.
- **C3**: a pass of the Auto mode with no change serialises each eligible element once.
- **C4**: several renders in a row with an empty `comments.authorName` make one call to `getConfig`, and each of the three events leads to one more.
- **C5**: with a visible preview and the idle delay elapsed, the same worker answers the next render; with none visible, it stops after the delay.
- **C6**: the render of 16 000 notes takes at most 3 times longer than that of 8 000, and the HTML equals that of `1b846272`.
- **C7**: the inputs of the point 6 test render on the main thread without an error, and the sanitized page holds the marker and the diagnostic `truncated-depth`.
- **C8**: a document nested below the sanitizer's limit gives the same HTML as at `1b846272`.
- **C9**: the patch of `markdown-it-footnote` is present in the built bundles, and the build fails on another version or content of the package.
- **C10**: `just check` passes on the rebased head, and the pull request's CI is green at the same commit.

## Questions for the Chief of Staff

1. **For the owner: should the author's name also come from the global Git configuration?** Today a name set with `git config --global` is ignored, and new comments carry the operating system's user name. Recommendation: yes, the repository's name first, then the global one (`getGlobalConfig` in the Git extension, when present), with its own `fix:` line. New comments of these users would then carry their Git name; existing comments do not change. Without an answer, this stays out.
2. **For the Chief of Staff: the specification of CR-716 must be amended.** Its D2, step 4, out-of-scope list and evidence C2 say no other queued change request of batch-16 merges before 1.19.0, which contradicts this item's destination.
