# CR-671 round 1, package F (integration, real window, documents)

Result: done; package F complete, nothing committed.
Gate: the 18 steps of `just check`, run through `scripts/run-steps.sh` (not as one `just check` command), `unit` in folder chunks: pass.
Gate: `fnm exec -- npm run test:embed`: pass (26 passed, 1 skipped, WebKit not installed).
open: none

## Checklist

- F1 done: all static steps, `contracts`, `security` and `release-tests` pass; canvas and embed Chromium tests pass on the final code. `unit` ran in chunks, other sessions holding the CPU: one failure was real (`e2eGroups` row count, fixed, rerun 4/4); two were load timeouts that passed when run again (`test/host/studioLine`, `test/page/codeBlockRightMargin`); the other chunks passed (the 24 `todo` cases of `editEqualityInChromium` are the known CR 614 ones). `check-requirement-ids` passes, and no other branch has REVIEW-084 or 085.
- F2 done: `mergeEdit` refuses two insertions made at one point (`points`, `samePoint` in `src/core/comments/mergeEdit.ts`); test "two additions at one point are the same place, however a repeated line lets them be read" with E's reproduction. The "both replies" path is unchanged and its canvas tests pass.
- F3 done: new `test/integration/commentDraftWindow.ts` (scenario `comment-draft`, trusted suite, parts, group `review-annotations`), passed in a real window on Windows. Run: outside write then Save; conflict then Select again; Refresh with a comment then a reply typed (forced full page load); thread gone; delete on a read-only comments file (folder read-only too on Linux, restored). The existing `comment-write` step, whose assertions changed, passed in a real window too, run alone through a temporary branch of `trusted-suite.ts` that was then removed.
- F4 done: the three screenshots compared with variant A of both mocks; one difference fixed (a separator line left over the text area of the popover without its thread). Kept in `evidence/`: `refused-box.png`, `box-again.png`, `thread-gone.png` (preview only).
- F5 done: figures below.
- F6 done: documents, glossary, changelog, StRS REVIEW-002 and DELIV-006, SwRS (REVIEW-084 and 085 scenarios; DELIV-045 S1 names the save applied again), `log.md`; `just requirements-update` and `just requirements-lint` pass.
- F7 done: every part of the specification has its code, tests and documents; left gaps below.

## Real window: what VS Code reports for a reload

One small change per write, `reason` none, document not dirty:

- write elsewhere: `{"from":[2,0],"to":[3,0],"replaced":21,"inserted":44}`
- write on the commented passage: `{"from":[12,0],"to":[13,0],"replaced":21,"inserted":28}`

Not one large change, as the specification assumed it could be. Nothing relies on either.

## Speed

Host time of one Save, 2 MB document, 400 threads in the Markdown (`scratch/perf/save-time.js`, `figures.txt`). Median of 15 (min to max). Base figures were partly taken on a loaded machine.

| Case | origin/main | this change |
| --- | --- | --- |
| Document unchanged | 1091 ms (984-1556) | 988 ms (814-1322) |
| Paragraph appended meanwhile | 131900 ms (59766-198618), saved | 1075 ms (931-1595), saved |
| Paragraph added above meanwhile | 1325 ms (871-1637), refused | 1086 ms (725-1495), saved |

The base takes over a minute when the change leaves the passage in place: `onlyPassage` scans every line. Head follows the passage first.

SwRS-MDOKFSTUDIO-REVIEW-051: no wording change. Its budgets (text selection 40 ms, comment creation 1170 ms) are medians of the CI `perf` job on the `perf-547` document; they were not measured in a real window here (other sessions held the CPU at 100%), so the heavy CI run is what checks them. The host figures above show no regression.

## Changed existing assertions

- `documentComments.requirements.test.ts`: refused new comments expect the "can no longer be found" alert (a content refusal is now a conflict, spec part 2); warnings start with "Could not save the comment:" or "Could not send the reply:" (part 6); a reply to a removed thread expects its own alert (part 3).
- `codeTargetComments.test.ts`, `imageComments.test.ts`: same alert change on refused creates; moving a picture's target keeps today's message.
- `reviewReqComments.requirements.test.ts`: new warning prefix (part 6).
- `commentThreads.test.ts`, "T43 r2: a reply draft survives the threads being posted again while the thread exists", and `commentThreadsUpdate.test.ts`, "an open popover keeps its draft and its Delete question when the threads are posted again": a gone thread closed the popover; the text now stays with the "thread was removed" alert (part 3).
- `commentWrite.test.ts` (real window): a reply to an unknown thread now answers "This thread was removed. Your reply was not sent."; a stale selection whose passage is gone now answers a conflict with "can no longer be found" (parts 3 and 2).
- `commentStyles.test.ts`: pinned length (35407 to 36029) and digest, for the new box and popover rules.
- `trustedParts.test.ts` (60 to 61 parts, one new step) and `e2eGroups.test.ts` (45 to 46 rows): the new real-window test.
- Harness only: `commentHarness.ts` records `logger.error` and `failWrite` may return an `Error`; `commentCompose.test.ts` and `commentEditorBehaviour.test.ts` set the new box messages apart.

## Proof on the previous code

- Fail on `origin/main`'s code: the new session and `webStudio` tests (but the reason table, which tests a new module, and "a target moved on a document that changed meanwhile", kept behaviour), the new canvas tests (but the one on resource refreshes).
- Not run on the previous code: the new page tests (import a module absent there) and `commentDraftWindow.ts`.

## Known gaps, for the pull request

- A picture whose alt text alone changed is still accepted, as by today's rule; a table-cell comment still marks the whole table.
- A removed passage whose words stand once elsewhere, in the same window between unique lines, is followed (the specification's rule).
- The canvas merge refuses when Copilot added lines at the writer's insertion point, even where a reader would see the order.
- The canvas patches its page in place on a resource refresh: the reopening after a replaced page is not exercised there, and that canvas test passes on the previous code too.
- File error codes other than `EACCES` and "not found" are not proved to reach the session (as the specification says).
- A picture that may not be read now says "a file could not be read", where it said "the document changed" (part 6 table).
- Page behaviour the specification is silent on: a locate unanswered for 15 s opens the editor where it was; a reload with no thread list waits 1 s before saying a thread was removed.
- Not run here: the WebKit canvas test (not installed), the real VS Code CI jobs (`gh workflow run ci.yml --ref <branch> -f heavy=true`), `just preflight`.

## Approved requirements changed

StRS-MDOKFSTUDIO-REVIEW-002: the sentence on a document that changed meanwhile is replaced and one is added after it, word for word as part 7.
