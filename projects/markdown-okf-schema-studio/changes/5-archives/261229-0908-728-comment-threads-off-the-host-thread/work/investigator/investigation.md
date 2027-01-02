# CR-728 investigation
Smallest change: move the comment planners to `src/core/comments/` behind two plain-data jobs (read threads, plan a comment), carry them in the `PreviewRenderer` port, both worker protocols and the shared web queue, and make the session ask the worker and keep the last four reads.
Questions for the user: open: none (Q1 is accepted in `02-answers.md`; the header of `03-change-spec.md` still says it is not).
Risks:
- R1 Cancelling a comment job must never stop the worker
- R2 A cancelled job must end with no message
- R3 Error codes are lost across the worker, which changes the failure message
- R4 The shared web worker queues only `render` messages
- R5 The web renderer has no in-process fallback
- R6 An action or a file save before the listing must not parse on the host
- R7 C1 must drive the session, or it cannot fail on the old code
- R8 C8 "before" figures come before any edit; `save-split.js` as written measures the fallback
- R9 `comments.ts` is near its limit; the worker bundle grows
- R10 The listing that follows a thread change belongs to the person's action

Paths are relative to the worktree (head `c055fb2f`, clean). Read only: no test, build or `just dev` was run.

## Files and entry points

### Host-thread parses that must move

| Action | Entry point | Parses today | Job |
| --- | --- | --- | --- |
| Listing (render, ready, thread change) | `session/features/comments.ts` `post` -> `collect` l.215-248; `threadsFor` l.255, from `threadChanges.ts` `send` | `postedDocumentThreads` l.237 -> `readThreadSource` | read |
| Create | `comments.ts` `handleCreate` l.643-670 | thread count l.651; `planPassage`; then `classifyCreate` in `documentComments.ts` `editDocument` | plan |
| Comment box | `commentBoxes.ts` `locatePassage` l.95-116 | `planPassage` (dummy thread id) | plan |
| Reply, resolve, reopen, delete | `comments.ts` `inDocument` l.538, `changeThread` l.546 | `readThreadSource` twice; `planReply`/`planResolve`/`planDelete` are then cheap and stay | read |
| Move to another passage | `comments.ts` `handleRetarget` l.739-750 | `planImageRetarget`, `planTextRetarget`, `planDiagramRetarget`, `planCodeRetarget`; `classifyMove` in `editDocument` | plan |
| Comments-file thread into the document | `comments.ts` `moveToDocument` l.597-626 | `planJsonMove`, `classifyCreate` | plan |
| Marker repair on file save (stays on host) | `session/hostEvents.ts` l.383-404 | `planMarkerRepair`, served by the kept reads | none |

`classifyThreadChange`, `findThreadComments` and `scanSource` (`placeOf`) are scans, not MyST parses: they stay.

### Planners to move to `src/core/comments/`

- `session/features/commentPassage.ts` (281 lines): all of it (`planPassage`, `placeOf`, `follow*`, `planElementThread`, `planAt`).
- `session/features/imageComments.ts` (224): all of it. Its `FileSystem` import becomes `core/files/fileSystem`.
- `session/features/textComments.ts` (36): all of it.
- `session/features/documentComments.ts` (294): `DOCUMENT_CHANGED`, `PlannedComment`, `ThreadChange`, `placedTargetBlock`, `standsOnElement`, `placedDiagramRank`, `planDiagramRetarget`, `planCodeRetarget`. `editDocument`, `commentDocument` and the claim stay.
- `postedDocumentThreads` can stay in session with the same signature plus an optional reader, so the tests that import it keep their import. `planImageThread` and `planCodeRetarget` are imported by tests from session: re-export, or list each changed import (C7).
- `editDocument` must accept a ready `ThreadChangeUpdate`: the job runs `classifyCreate`/`classifyMove` and returns the update, not the two rendered pages.
- Job input is plain data: text, the fields of `SourceRenderInput` without `text` (worker rebuilds the context with `createMystRenderContext`; absent when there is no stage), for images `documentPath` and `preview.webview.resources` (a `Map`, which structured clone carries), and the per-action arguments (new ids are made on the host; `planJsonMove` makes one only for an invalid id). `context` and `addresses` functions of `PlanEnvironment` cannot cross.

### Worker protocols

- Port: `src/host-api/previewRenderer.ts` (`render`, `warm`, `dispose`). Only two implementers: `createWorkerRenderer` and `createEndpointRenderer`. Job types are defined in core.
- Node, `src/node-services/renderWorker.ts` (359 lines): `ToWorker`/`serveRenders`; host side has one `Handle.job` and FIFO `waiters`. Needs one generic submit with a priority (0 action, 1 render, 2 listing). `disable` starts every waiter, which must then run comment work in-process; a crash in a comment job counts toward the three. Keep `setRenderWorkersEnabledForTests(false)` honoured (`test/host/hostHarness.ts`, `lifeReqHarness.ts`).
- Web: `src/core/render/renderWorkerProtocol.ts` (`serveSourceRenders`, file queries answered by the host, `realpath` included) and `src/host-memory/endpointRenderer.ts` (164 lines, own queue, one job posted at a time). Comment messages carry `homeFolder` and `caseInsensitivePaths` like a render. Bundle entry `src/host-memory/browserRenderWorker.ts`.
- Shared: `src/host-web/webWorker.ts`. Answer comment jobs with the existing `done`/`failed` + `id`, or the queue is never released.
- Wiring, no change expected: `vscodeHost.ts` l.458, `activation.ts` l.238/278, `host-web/webStudio.ts` l.146-147. `copilotCanvas/` stays out.

### Boundaries and sizes

- `.dependency-cruiser.cjs`: node-services and host-memory import core and host-api only; session imports no Node and no node-services. No exception added.
- 800 lines in `src/`, empty baseline. `comments.ts` 759 by `wc -l` (the spec says 762): put the read/plan helpers and the per-preview abort in a new `session/features/commentWork.ts`. `inFilePlacement.ts` is 643: add nothing big there.
- Requirements: `SwRS-MDOKFSTUDIO-WORK-004` next scenario is S4 (S2 moved to WORK-057 S1; never reused). Markers move with the code. Also `docs/preview-lifecycle.md` (worker thread line, about l.89), `CHANGELOG.md` `perf:` line, `requirements/tiers/log.md`.

## Risks

- **R1.** Today an abort terminates the thread (`run` `onAbort`; `endpointRenderer.abort` -> `stop`). A comment job takes a signal only to drop it while waiting. If it is already posted: reject at once, keep the job on the handle or slot until its answer, discard the answer. Do not `release` a busy thread. Render aborts keep today's behaviour; waiting comment jobs survive them in both renderers (they are waiters or queue entries).
- **R2.** `answerComment` warns "Could not ...: an unexpected error occurred" for any rejection: a preview closed (or renderer disposed) needs a `silent` outcome there, in the `commentBoxes` catch (which raises `COMMENT_PASSAGE_UNSURE_ALERT`) and in `post()` for a dropped listing. Abort on preview dispose (`comments.clear`, `previewManager.ts` about l.673); `post()` aborts its previous waiting listing.
- **R3.** `failed` carries only `message`. `commentFailureReason` reads `error.code` ("a file could not be read"), and the image planner can throw such errors from `realpath`. Carry `name`, `message`, `code`, as `fileError` already does.
- **R4.** A lease's `postMessage` queues only `type === "render"`; another type is forwarded only when that lease owns the worker, else dropped. Widen `RenderMessage`.
- **R5.** `endpointRenderer` rejects on a worker error and starts another next time; it never runs in-process. "Web without a worker" is the no-port case (`webStudio.ts`), which session code serves in-process. Recommended: keep comment work like the render (a failed job fails through the message; no new fallback), since a web worker that never starts shows no page to comment on. Coder states this in the PR.
- **R6.** `inDocument`, `changeThread` and the count check must go through the same "cached read, else job" helper, never `readThreadSource` directly, or a reply made before the listing parses on the host. `core/comments/inFileSource.ts` needs an export to store a worker's answer under its exact text (`recentReads`, 4 entries, `copyData`). A text with no thread comment should be answered on the host (no parse) so it never queues behind a render. A file save before the listing arrives still parses once (cache miss): within the spec's wording.
- **R7.** A renderer-level test that calls new port methods does not compile on the old code. Write C1 (and C2) over `test/session/threadChangeFixture.ts` with `previewRenderer: createWorkerRenderer()`: drive `comments.schedule` then `previewCommentCreate`, so the same test runs on the base and fails there. For C2, spy on the host's `mystParse` and `renderMyst`: the worker has its own module instances, so only host calls are counted.
- **R8.** The fixture of `save-split.js` sets no `previewRenderer`. Copy the script into `work/`, set one on `host.manager.host` for the "after" run, and report both as what they are. Its `timeExports` sees host calls only.
- **R9.** `out/bundle/renderWorker.js` and the browser render worker gain the planners (and what they import). Derived: `just check` browser build, `esbuild.mjs` third-party notices from metafiles, `scripts/embed-page-assets.mjs` `render-worker` asset (`just ci-embed`, its eval allowlist), package checks in `test/security/`. Sizes not measured. No constant is derived from a line count of these files. `CONTENT_PATCH_APPLY_TIMEOUT_MS` (30 s, unchanged) now also covers a listing waiting behind a render.
- **R10.** `threadChanges.send` waits for a listing before the page takes the change. Give that listing (`threadsFor`) action priority and only `post()` listing priority; otherwise any waiting render delays the answer to a reply or resolve.

## Questions for the user

None.

## Two Coder passes (proposed, one PR)

1. **Pure move, no behaviour change.** First `just dev`, the base figures of C8 and the C1 test with its failure saved. Then move the planners to core behind one `runCommentJob(job, files)` that returns plain results, called in-process by the session; `editDocument` takes the ready update. Ends with the existing comment tests green, only imports changed.
2. **The worker.** Port, both protocols, shared queue, priorities, cancellation, failure, host read cache, C1-C6 tests, requirements, docs, changelog, "after" figures.

The seam is `runCommentJob`: pass 2 does not touch planning logic.

## Evidence plan

Kind: performance and threading; nothing visible changes. PR Impacts says "No visual change" with the reason, no screenshots; the PR keeps the before/after Mermaid sequence diagram of one Save that the pull request guideline asks for. Scripts and logs go under `work/`. Memory is low: one heavy run at a time, targeted test files while coding, load noted.

| | What shows it | Where / how |
| --- | --- | --- |
| C1 | Longest 5 ms-interval gap: above half the job on base (failure kept), below half after | R7 test, `watchEventLoop` of `test/node-services/renderWorker.test.ts`; assert both sides (with and without worker) |
| C2 | Zero host parses and renders for listing, create, box, reply, resolve, reopen, delete, retarget, move from file; marker repair on a listed text: zero | `test/session/`, same fixture |
| C3 | `deepEqual` of worker and in-process threads, edits, refusals, update | `test/node-services/`; text, block, code, picture, diagram; LF/CRLF; front matter; include; `conf.py`; untrusted; invalid and overlapping threads. Fixed ids |
| C4 | Render aborted with a comment job waiting; stale listing dropped; action before waiting render; death during a plan (nothing written, message); preview closed with jobs waiting (no message) | `test/node-services/renderWorker.test.ts` and `test/host-memory/endpointRenderer.test.ts` (stub workers), session test for the messages |
| C5 | Edit during a plan: replanned on the new text, no old edit applied | `test/session/concurrentComments` model, with a held worker answer |
| C7 | Existing suites pass; list each changed import or argument | core/comments, session comment tests, node-services, host-memory, host-web |
| C9 | `just check`, then green CI at the same commit (PR runs visual and equality jobs: `src/` paths are in scope); `gh workflow run ci.yml --ref <branch> -f heavy=true` | |

C6 host matrix:

| Host case | Expected | Test |
| --- | --- | --- |
| VS Code, worker running | job in worker (`stats`, thread id) | C3 test |
| VS Code, script missing or thread failing to start | host, same result | new, beside the render cases with `scriptPath` stubs in `renderWorker.test.ts` |
| VS Code, three deaths in a row | host, same result | same file |
| Web with its worker | in worker, host answers file reads | `test/host-memory/browserRenderWorker.test.ts`; real blob worker: `test/page/renderWorkerInChromium.test.ts` |
| Web without a worker | in-process, same result | session test with `previewRenderer: undefined` (existing comment tests run this way) |
| Two web instances, one worker | each gets its own answers | `test/host-web/webWorker.test.ts` |

C8, on the same machine, base first (the worktree is still at base):

- CPU profile of the host and longest block, one listing and one creation, 2 MB with 400 threads in the Markdown: a probe in `work/` (Node `inspector` + the 5 ms watch).
- `save-split.js <worktree> --saves 3 --markdown-threads` from `changes/4-batch/3-done/663-perf-findings-after-campaign-2026-12-19/work/debugger/` (R8).
- `just perf-campaign --document 2m --journey comment` and `--journey thread`: real VS Code window, unlocked screen; no median more than 15 % above base.

Cannot be shown: the campaign's threads are in the comments file, not the Markdown; the Save replica has no real window, IPC or file write; web timing is not measured; a shorter wait after Save is not claimed.
