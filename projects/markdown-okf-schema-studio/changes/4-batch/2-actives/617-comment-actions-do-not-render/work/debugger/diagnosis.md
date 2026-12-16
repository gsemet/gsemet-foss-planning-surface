# Diagnosis: comment-write "the echo of our own write is skipped", 19 !== 18 (run 49819778422, head 8587488d)

Status: cause NOT proven. No evidence that CR-617 causes it; no proof it is flaky either. Nothing in the changed code is reachable from the window the assertion measures, by reading. One cheap decisive experiment is proposed below.

## What the assertion measures
test/integration/commentWrite.test.ts (step `comment-write`, assertion ~line 285): after two file-thread deletes (`previewCommentDelete` b1, b2 sent together; plain notes.md, sidecar threads only), it waits 1200 ms, reads `comments.posts`, waits 800 ms, and requires the same count. `posts` = `preview.probe.commentPosts`, incremented in only two places of src/session/features/comments.ts: `tell()` (only when the serialized thread list differs from `state.posted`) and `noteTold()` (unconditional, called only by the in-place thread-change path, `ThreadChangeController.send`, after a document edit claimed by `editDocument`). So the extra post in the 800 ms window is either a watcher/schedule-driven `post()` whose thread list differs, or an in-place update/render of a document edit. No document edit is made in the window.

## Reading the diff (origin/main...HEAD) against that window
- Deletes of file threads go `removeFromFile` -> store.update -> `post()`; untouched by the CR (the diff of comments.ts only adds `placementContext` to `planJsonMove`/`planNewThread`/`planImageThread`/`placedTargetBlock` calls: the create and move-to-document paths).
- `movedDiagnostics`, `shiftedDiagnostics`, `diagnostics.republish`, `stage.diagnostics = shifted`: the fixture is plain markdown with no MyST-extension diagnostic, so `shifted` is `[]`, `movedStatusLines` is `[]`, `update.moved` is false (the `.some` on an empty list), `republish` never called, no `movedDiagnostics` field posted. `republish` posts to the Problems panel sink, never to the page, and never touches `commentPosts` anyway.
- Placement context: only used when planning a create or a move-to-document (earlier in the step, the reply on t_000000a1). Its pages are compared with each other (`comparable(before) === comparable(after)`), both rendered with the same context, so the in-place/render decision for plain markdown should not change. Not proven for the fixture (not run).
- Removed `enabledMystExtensionsFor` fall-back in `ThreadChangeController.send`: only timing differs for plain markdown (one fewer async stat before `threadsFor`).
- No path of the CR calls `schedule()` or `post()` of comments, or posts `previewComments`.

## CI evidence
- Main heavy runs: 49773002561 (230f888f, the base of the stack), 49643760856, 49622676430, 49086722846: `comment-write` passes (5.3 to 6.5 s). No heavy run found, on main or on batch branches (last 60 runs), failing at `comment-write` before this one.
- Main's other recent heavy failures are other steps: 49734951707 (b11efcd) `integration (1)` `checkbox-toggle` timeout ("webviewReady": false); 49015954822 `restricted-settings` timeout; 49013357363 `preview-editing`; so integration (1) is known to flake on real-window timing, on other steps.
- In our log (ci-49819778422.log, lines 466-473): the failure is the first count comparison, step failed at 5233 ms; the preceding step `review-comments` has VS Code "File Modified Since" save errors (also seen in other runs? not checked) that show a loaded runner with late file events.
- The test itself is timing based (fixed pauses 1200 + 800 ms on a real file watcher), the assertion is of the class "a late watcher echo": a coalesced, delayed event on a loaded runner yields a `post()` after the window start. The CR's author comment in the test ("wait for the watcher, count stays") assumes the echo lands within 1200 ms.

## Hypotheses
1. Flaky: a late watcher event (the test's own `writeSidecar` for b1..b3, or the echo of the two concurrent deletes) running `post()` after the first sample, with a list that differs from `state.posted` (e.g. the first delete's post read an intermediate file). Consistent with all evidence, unproven.
2. Caused by CR-617: no code path found. The candidate with any reach into this step is the placement context on the reply (a1 -> document) earlier in the step, changing in-place versus fall-back to render; a render finishing late then posting threads that differ from the ones the in-place update told. I found no reason these differ for plain markdown, but not excluded.

## Proposed next step (decisive, cheap)
Re-run the failed job once (`gh run rerun 49819778422 --failed -R gsemet/markdown-okf-schema-studio`; the brief says CI re-runs: 1). Green: flaky, no CR change. Red again at `comment-write`: hypothesis 2 is live; then add a probe line (log `commentPosts` with the caller: `tell` vs `noteTold`, and the thread ids) in a throwaway commit, and compare with a re-run of 230f888f. If the post is `noteTold`, look at the earlier move-to-document step (placement context); if `tell`, it is the watcher.
Place to fix if it is the CR: src/session/features/threadChanges.ts `send` / src/session/features/comments.ts `moveToDocument`; if the test: the 1200/800 ms pauses in test/integration/commentWrite.test.ts (wait for quiescence, e.g. watcher events observed, instead of a fixed pause).

I changed no file in the worktree and ran no local gate (diagnosis only; the step needs a real VS Code).
