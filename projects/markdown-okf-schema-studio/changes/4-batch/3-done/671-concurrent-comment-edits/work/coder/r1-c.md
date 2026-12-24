# CR-671 r1, package C (host)

Result: done, C1 to C6.
Gate: `npm run -s check-types`, `check:limits`, `check:boundaries`, `check:exports`, `check:browser`: pass.
Gate: `npm run -s check:markers`: fails on 6 lines of package E only (`canvasClient.ts`, `applyAgain.ts`, `copilotCanvas/document.ts`: `@implements_req` with `#S<n>`).
Gate: session and host-web unit tests on a private outDir: 938 of 944 pass; the 6 failures come from that outDir (missing fixtures and script paths).
open: none

## Checklist

- C1 done: the box keeps the text of its render (32 boxes, 4 shown texts), the passage is followed, the planners run on the new lines, code positions are counted again; today's rule without an old text and as second chance.
- C2 done: `editDocument` plans 3 times at most for create, reply, resolve, reopen, delete; retarget and chips reply plan once.
- C3 done: a content refusal of a new comment answers `conflict` with its alert.
- C4 done: locate answer with place, conflict, outcome or pending; reply to a removed thread; answers addressed to the document.
- C5 done: "Could not <action>: <reason>", errors of the comments file marked, raw error in the log only, moved-thread warning.
- C6 done: `concurrentComments`, `commentBoxes`, `commentFailureMessages` tests in `test/session/`, one `setText` test in `test/host-web/webStudio.test.ts`.

## Proof on the previous code

The new session files and `webStudio.test.ts`, run on the `src/` of HEAD (plus the two new pure modules they import): every new test fails but two, the reason table (it tests a new module copied in) and "a target moved on a document that changed meanwhile" (behaviour kept on purpose).

## Changed existing assertions

- `documentComments.requirements.test.ts`: refused new comments expect the "can no longer be found" alert, not "The document changed meanwhile" (content refusal is now a conflict); warnings start with "Could not save the comment:" or "Could not send the reply:"; a reply to a removed thread expects its own alert.
- `codeTargetComments.test.ts`, `imageComments.test.ts`: same alert change on refused creates; the image retarget keeps today's message.
- `reviewReqComments.requirements.test.ts`: new warning prefix.
- `commentHarness.ts`: records `logger.error`; `failWrite` may return an `Error`.

## Behaviour to know

- A picture that may not be read (denied or in use) now says "a file could not be read"; before, it was "the document changed" (spec part 6 table). Change in `imageComments.ts`.
- The boxes are carried over when the session of a preview is replaced (`previewManager.ts`).
- Still accepted, as today's rule accepts it: a picture whose alt text alone changed. A table-cell comment still marks the whole table.
- From package B's rule: a removed passage whose words stand once elsewhere in the same window between unique lines is followed.
- New modules: `core/comments/commentFailures.ts`, `session/features/commentPassage.ts`, `commentAnswers.ts`.

## For package F

- `REVIEW-048` S5 still states "The comment was not saved: {reason}" and lacks the new alerts; the failure message markers point to it (`#S5`).
- When `REVIEW-084` and `085` get `scenarios:`, also add `#S<n>` in the three new session test files and `webStudio.test.ts`.
- Not run: the Chromium tests of `test/host-web/` (shared `out/` folders), the whole `just check`.
