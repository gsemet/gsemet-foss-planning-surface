# Save faster when comment threads are stored in the Markdown

## Goal

A reviewer who keeps the comment threads in the Markdown file itself, in a large document with many threads, waits several seconds after pressing Save on a comment. After this change that wait is shorter. Nothing else changes: same page, same threads, same grips, same bytes written, same messages.

## The problem

CR-663 measured Save on a 2 MB document with 400 threads stored in the Markdown: the host takes 4.6 to 6.1 s, against 0.8 to 1.9 s when the same threads are in a comments file.

Reading the threads scans the whole document again for each thread:

1. `readThreadSource` calls `parseThreadSource`, then `findRetargetable` (`src/core/comments/inFileSource.ts`), which decides what the reader may move on each thread.
2. For an ordinary thread on text, one with no target, it calls `textBetween` (same file).
3. `textBetween` calls `scanSource` on the whole source, then `resolveStart` (`src/core/comments/inFileStart.ts`), which calls `findThreadComments` on the whole source.

So 400 threads cost 400 scans and 400 comment listings of the same text. This is also the `textBetween` repeat that CR-665's specification names and leaves out: same cause, one fix.

Measured for this specification on the current comments code, called directly in Node (generated document of about 2 MB, plain paragraphs, one machine, two runs):

| Threads | `readThreadSource` | `textBetween` over all threads |
| --- | --- | --- |
| 1 | 49 to 54 ms | 2 to 3 ms |
| 100 | 371 to 422 ms | 283 to 297 ms |
| 400 | 1667 to 1675 ms | 1452 ms |

A Save reads the document's threads more than once, on different texts (before and after the new comment), so it pays this cost more than once.

## What changes

### `src/core/comments/inFileSource.ts`

- `findRetargetable` uses one scan of the source and one list of its thread comments for all the threads it handles. The list is the one `parseThreadSource` already holds (`candidates`). The scan is made when the first thread needs it, so a document where no thread needs it does not pay for one.
- `textBetween` can receive that scan and that list. Called without them, it works as today: `planTextMove` (`src/core/comments/inFileTextMove.ts`) keeps its result.

### `src/core/comments/inFileStart.ts`

- `resolveStart` can receive the comments already found, beside the scan it already accepts. Called without them, it works as today.
- The lookup by position that it builds from the list (`new Map(...)`) is also built once for all the threads, not once per thread.

### `src/core/comments/inFileRepair.ts`

`planMarkerRepair` runs when the source file is saved and puts start markers back in their place. It already shares one scan between the threads, but `repairThread` still lists the comments of the whole source once per thread, through `resolveStart`. Measured on the 400-thread document above, with nothing to repair: 489 to 496 ms, against 2 to 3 ms with one thread.

- `planMarkerRepair` lists the comments of the source once and passes that list, with the scan, to `repairThread` for every thread.
- The edits it returns are identical.
- A thread that does need a repair is still checked on its own edited text, as today: that text differs from the source, so the shared list is never used for it.

### Rules for the change

- The scan, the list and the source passed together always come from the same text.
- The order of the steps in `parseThreadSource` and of the tests in `findRetargetable` stays as it is: the result depends on it.
- No new cache that outlives the read. The existing cache of recent reads is unchanged.

### Requirements and changelog

- No existing scenario changes. `SwRS-MDOKFSTUDIO-REVIEW-045` (how threads are read from the source) gains one scenario, at the next free number: the number of whole-document scans and comment listings made by one read does not grow with the number of threads. The new cost test carries its marker. Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md`, under `## Unreleased`: one `perf:` line, in the user's terms, with the figures measured before and after.

## Decisions

From `02-answers.md` and the request:

- Fixed in the running batch, batch-16.
- Identical output, no visible change.
- No specification critic: a narrow fix, behaviour settled.
- `planMarkerRepair` is covered too, with identical output.

## Out of scope

- The other costs of a Save: the two full parses of the document, the placement check of the new comment, the page's own work.
- The hostile threads and SVG styles of CR-665, and the change CR-666 makes in `inFileSource.ts`.
- Any change of the stored format, the messages, the settings or the page.

## Evidence

1. **Cost test, red on the base.** In `test/core/comments/`: read a document with a few threads and one with many, and count the whole-document scans and comment listings. The two counts are equal. It counts work, not time, so it does not depend on the machine. It fails on the code before the change, and the pull request shows that failure.
   **The marker repair has a cost test of its own**, also red on the base: `planMarkerRepair` on a document with a few threads and on one with many, all markers already in place, makes the same number of whole-document scans and comment listings. Its marker names `SwRS-MDOKFSTUDIO-REVIEW-055`, the requirement `planMarkerRepair` implements. The edits it returns stay checked by `inFileRepair.test.ts`, unmodified.
2. **Same results.** A test compares, for each thread, `textBetween` with the shared scan and list against `textBetween` without them, and checks the thread's `retarget` against its expected value. Its documents cover:
   - LF, CRLF and CR line endings, and a front matter;
   - threads in a paragraph, a heading, a list item, a table cell, a footnote and a titled container;
   - a thread on a whole block, on a code block and on a picture;
   - invalid threads, and threads that overlap.
3. **Existing tests pass unmodified**, in particular `inFileStart`, `inFileThreads`, `inFileTextMove`, `inFileTextMoveStart`, `inFileRepair`, `retargetPlan`, `placementMatrix` and `consecutiveThreads` in `test/core/comments/`, and `textRetargetComments` in `test/session/`.
4. **Save, before and after**, on the same machine: the 2 MB document with 400 threads in the Markdown, three Saves on each side, with CR-663's replica: `node --import ./scripts/register-myst-patches.mjs <CR-663's folder>/work/debugger/save-split.js <worktree> --saves 3 --markdown-threads`, run in a worktree set up with `just dev` and compiled. The pull request gives every figure and says that the replica runs the page in headless Chromium with a store in memory, not a real VS Code window. `just perf-campaign` keeps its threads in a comments file, so it does not show this gain.
5. `just preflight` passes.

No time target was set. CR-663 estimated about 3 s less per read under its profiler, without trying the fix. That is not a figure to promise: the pull request and the changelog state only what is measured.

## Working with the other changes of the batch

CR-665 and CR-666 also edit `inFileSource.ts`, in other functions, and CR-665 edits `findThreadComments`. A rebase may conflict in the text; both intents are kept, and evidence 1 to 3 run again on the rebased head.

## Questions for the Chief of Staff

None open.
