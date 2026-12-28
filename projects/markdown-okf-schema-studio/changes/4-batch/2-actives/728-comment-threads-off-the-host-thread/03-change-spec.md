# Comment threads: whole-document parses leave the host thread

**Status: written on the recommended answer to Q1 (last section). The owner has not answered it yet.**

## Goal

In a large document with comment threads, Studio stops blocking VS Code while it lists the threads or works out where a new comment goes. The other extensions keep running and the person can keep typing. Threads, text written to the file, messages and refusals stay the same.

The gain is a free editor. A shorter wait after Save is not promised, except that the first comment of a session should gain, because the worker has already rendered the document.

## The problem, measured

The intake asked for a measure first. These figures are enough to choose the design; the pull request adds a profile before and after (C8).

**Direct calls in Node**, on `main` `1b846272`: the performance campaign's generated documents, 400 threads stored in the Markdown for 2 MB and 100 for 500 kB, three rounds, one machine whose load was not recorded. Every call below runs on the host thread today.

| Call | 500 kB mix | 2 MB mix | 2 MB comments |
| --- | --- | --- | --- |
| List the threads of a changed text | 148 to 379 ms | 772 to 976 ms | 1247 to 1616 ms |
| List them again, same text | 1 to 3 ms | 4 ms | 4 to 5 ms |
| Plan a new comment, nothing rendered yet on the host | 639 to 1975 ms | 2971 to 4476 ms | 4624 to 5045 ms |

With no thread in the file, listing the 2 MB documents takes 0 to 2 ms: they are not parsed.

**One comment saved**, from CR-668's log after its fix (`work/save-split-r2-after-2.log`: 2 MB, 400 threads in the Markdown, the page in headless Chromium, no real VS Code window):

| Part, on the host | 1st Save | 2nd | 3rd |
| --- | --- | --- | --- |
| `planNewThread`, whole | 2958 ms | 1480 ms | 1488 ms |
| - `readThreadSource` | 903 ms | 861 ms | 862 ms |
| - `topLevelBlocks` | 456 ms | 303 ms | 312 ms |
| - `renderMyst`, before and after | 1312 ms | 96 ms | 94 ms |
| `classifyCreate` | 127 ms | 119 ms | 114 ms |
| Whole Save | 3350 ms | 1894 ms | 1859 ms |

What this says:

- The intake's suspicion holds for this case: planning is about 80 % of a later Save, and the whole-document reads (`readThreadSource` and `topLevelBlocks`, mostly parsing) are about 80 % of planning.
- Checking only the touched chunks would act on `renderMyst`. That is about 95 ms of a later Save. The reads would stay on the host, and so would the listing after each edit. **The measure therefore supports the worker.**
- The 2.0 to 2.2 s of the 2026-12-20 report are for threads kept in the separate comments file. CR-663 found that much of that first action is a page redraw, which this change does not touch.

## What changes

### 1. The render worker takes comment work

- `src/host-api/previewRenderer.ts`: the port gains two jobs beside `render`: read the threads of a text, and plan a comment on a text. Both take and return plain data.
- `src/node-services/renderWorker.ts` (VS Code) and `src/core/render/renderWorkerProtocol.ts` with `src/host-memory/endpointRenderer.ts` (web): the messages for these jobs. In the web worker, file reads go back to the host as they do for a render. `src/host-web/webWorker.ts`, which shares one worker between instances, carries them too.
- It is the same worker, not a second one: it already holds the engine and the rendered chunks of the shown page.

### 2. A plan is one job

- Planning a comment runs several reads and renders. They run together in the worker, with one message in and one out.
- The planners now in `src/session/features/` (`commentPassage.ts`, and the planning parts of `documentComments.ts`, `imageComments.ts` and `textComments.ts`) cannot be imported by the worker, because layers import downward only. Those the job needs move to `src/core/comments/`, with their requirement markers. No dependency exception is added.
- The placement check produces two whole rendered pages, which `classifyCreate` compares. The comparison runs in the job, so the pages are not copied back to the host.

### 3. The session asks the worker

These stop parsing on the host when a worker runs:

- the listing after a render, a ready report or a thread change (`collect` in `src/session/features/comments.ts`);
- creating a comment, and the thread count checked before it;
- placing the comment box (`locatePassage` in `commentBoxes.ts`), which plans as Save does;
- reply, resolve, reopen, delete, moving a comment to another passage, and moving a thread from the comments file into the document (`planJsonMove`).

The host keeps the last four thread reads by exact text, as `readThreadSource` does today, and fills them from the worker's answers.

**Marker repair on file save** (`onDocumentWillSave` in `src/session/hostEvents.ts`) stays on the host: a file save must not wait behind a render. It uses the reads the host keeps, so it does not start parsing a text it finds in the cache today.

### 4. Order, cancellation and failure

- The worker does one job at a time. An action of the person goes before a waiting render, and a waiting render goes before a waiting listing.
- A waiting listing whose text is no longer current is dropped. A running listing finishes, because stopping it would throw away the warm worker.
- Aborting a render stops the worker, as today. Comment jobs still waiting then run on the new worker; none is lost.
- If the worker dies during a comment job, the action fails through today's failure message and nothing is written. After a failed listing the page keeps the threads it shows, and the next render asks again.
- If no worker can run, the same work runs on the host, as today, with the same result.
- When the preview closes, its waiting jobs end with no message.
- Edits are applied on the host only, after today's check that the document has not changed. The three attempts and their messages stay.

### 5. Requirements and documentation

- `SwRS-MDOKFSTUDIO-WORK-004` gains one scenario at its next free number: listing threads or planning a comment in a large document leaves the host free. S1 and S3 are unchanged.
- `SwRS-MDOKFSTUDIO-REVIEW-045`, `-046`, `-047`, `-048` and `-076`: the behaviour is unchanged. Markers and verification notes follow the moved code.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `docs/preview-lifecycle.md`: the line on the worker thread also names comment work.
- `CHANGELOG.md`, `## Unreleased`: one `perf:` line in the user's terms, with the measured figures and their conditions.

## Known effects

- A Save can now wait for a render already running in the worker. Today the two can overlap.
- The person can type while a comment is being planned. Each edit starts the plan again, up to the three attempts of today; after that they get today's message that the document changed. This can happen more often than now.

## Decisions

From the sources:

- **D1** (intake): measure first, then make the change the measure supports.
- **D2** (launch order): batch-16, before release 1.19.0.

The choice of the worker is the recommendation of Q1, not a decision. Sections 1 to 4 are the design proposed for it.

## Out of scope

- Fewer parses per Save, or a parse limited to the changed lines.
- The page's own work, and the redraws CR-663 found on the first action and on Delete.
- Chunk cuts that stay stable under an edit (the `todo` test of `test/core/comments/placementCheckCost.test.ts`), and `keystroke-moves-chunks-not-the-whole-document`, which edits the same worker messages: the two must not run in parallel.
- How long an idle worker is kept (`renderer-and-host-smaller-costs`).
- The Copilot canvas (`src/node-services/copilotCanvas/`), which has its own calls to the thread reader.
- Overlapping threads in a malformed file (`overlapping-thread-comments-repeated-work`).
- The stored format, the settings and the messages.

## Evidence

- **C1**: the host stays free. A test on the model of "the host thread stays free while a worker renders" (`test/node-services/renderWorker.test.ts`) lists the threads, then plans a comment, on a large document with threads in the Markdown. With the worker, the longest gap of a 5 ms interval is below half the time of the job; without it, above half. It fails on the code before the change, and the pull request shows that failure.
- **C2**: no parse on the host. With a worker running, a session test does each action of section 3 and counts the whole-document parses and MyST renders made on the host: zero. Marker repair on file save is the one exception, and makes none for a text whose threads were just listed and that needs no repair.
- **C3**: same results. For the same input, the worker and the host give deep-equal threads, edits, refusals and update of the page. The cases cover text, whole block, code, picture and diagram comments; LF and CRLF; a front matter; an included file; a `conf.py` with extensions; an untrusted workspace; invalid and overlapping threads.
- **C4**: order and failure, on both the Node and the web renderer: a render aborted while a comment job waits; a listing dropped because its text is old; an action going before a waiting render; a worker that dies during a plan (nothing written, the message shown); a preview closed with jobs waiting.
- **C5**: an edit during a plan. The plan starts again on the new text, and no edit planned on the old text is applied.
- **C6**: the host matrix, one test or named existing test per line:
  - VS Code, worker running: comment work in the worker;
  - VS Code, worker script missing or thread failing to start: on the host, same result;
  - VS Code, after three worker deaths in a row: on the host, same result;
  - web Studio with its worker: in the worker, file reads answered by the host;
  - web Studio without a worker: in-process, same result;
  - two web instances sharing one worker: each gets its own answers.
- **C7**: the existing tests of `test/core/comments/`, the comment tests of `test/session/`, and the renderer tests of `test/node-services/`, `test/host-memory/` and `test/host-web/` pass. A test changes only for a moved import or a new argument, and the pull request lists each one.
- **C8**: figures before and after, same machine, load noted:
  - a CPU profile of the host for one listing and one comment creation, 2 MB, 400 threads in the Markdown;
  - the longest time the host is blocked during each;
  - Save with CR-663's `work/debugger/save-split.js <worktree> --saves 3 --markdown-threads`. The pull request says whether the replica used the worker; if it did not, it measured the fallback;
  - `just perf-campaign --document 2m --journey comment` and `--journey thread`, in a real VS Code window. Its threads are in the comments file, and the pull request says so. No median is more than 15 % above the base.
- **C9**: `just check` passes, including the import boundaries, the file sizes (`comments.ts` has 762 of its 800 lines) and the browser build. Then `just preflight` passes, or the pull request CI is green at the same commit. The real VS Code jobs run on the branch with `-f heavy=true`, because a pull request does not run them.

## Questions for the Chief of Staff

- **Q1, for the owner**: is a free editor enough for this change, with the work moved to the render worker, even if the wait after Save stays about the same?
  - **Recommended: yes.** It removes a block of about 0.8 to 1.6 s after each edit rendered in the 2 MB documents measured, and one of about 1.5 to 3 s per Save. The cost is a change to the worker's messages shortly before a release, and the two known effects above.
  - The other choice is to shorten Save itself by parsing less. That is a different change, not yet measured, and it would leave part of the block in place.
