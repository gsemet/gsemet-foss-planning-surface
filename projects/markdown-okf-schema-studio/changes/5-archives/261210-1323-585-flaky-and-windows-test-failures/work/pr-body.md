## Summary

Several tests failed once, or only on Windows, with no product fault shown. This pull request fixes the three whose cause is proven to be the test's own timing, and records what is known about the others, which it leaves unchanged: no timeout is raised and no automatic retry is added.

## Deliverables

All local runs used Windows 11 with 16 logical processors. "Forced" means a delay or fault added to compiled test output only, never to the committed code.

| Failure | Cause | Outcome |
|---|---|---|
| Video gallery browser test, "the picture moves" | Proven: test timing | Fixed |
| "one search per wikilink name runs at a time" (`3 !== 2`) | Proven: test timing | Fixed |
| "a missing source that comes back renders again by itself" | Proven: test timing | Fixed |
| Two tests of the integration run end | Machine process list outlasting the fake launch (inferred) | Already fixed on main (970f3d09) |
| Outside-root link, Windows | Drive-letter case | Already fixed on main (970f3d09) |
| Real-input first block, Windows | A new empty file takes CRLF; the test expected LF | Already fixed on main (970f3d09) |
| `just check` with 64 added busy processes | Four busy processes per processor | No change |
| One of two concurrent `just check` runs, speed budget | Two checks sharing the machine | No change |
| `open-at-line`: "Timed out waiting for the active Studio tab to be ready" | Unknown | Not reproduced |
| Requirements home page load, 30 s | Unknown | Not reproduced |
| "Timed out waiting for the rendered Studio webview", preview editing | Unknown | Reproduced once |
| Review comments step, `EBUSY` after saving | A short lock by an unnamed process | Reproduced, not fixed |

**The three fixes.** Each test fails with the reported message when the delay is forced, passes with it after the fix, and then passed 20 of 20 unforced runs.

- Video gallery: the test read the playback position 500 ms after the click that requests the video file. It now waits for the position to move. Forced: the video response delayed by 1.5 s.
- Wikilink search: the test released the search 30 ms after the first request started it, so a slower second request started its own. It now releases it once both requests have asked. Forced: the second request's first disk read delayed by 100 ms.
- Missing source: the test allowed a fixed number of event-loop turns for the new render. It now waits for the page. Forced: the render delayed by 2 s.

**Already handled, no change.**

- The two integration run end tests read the machine's process list, which could take longer than the 20 s fake launch. 970f3d09 gives them an empty list. The failure was seen on a commit without it and its output was not kept, so the link is an inference. A forced 25 s process list fails both tests; the committed file passed 20 of 20.
- The outside-root link check (drive-letter case) and the real-input first block were fixed by 970f3d09, which was verified on Windows when it landed. They were not rerun here.
- `just check` with 64 added busy processes on 16 processors had been reproduced before; the limits are unchanged and the load run was not redone.
- Speed budget: of two `just check` runs started at once, one passed and the other failed one test, an aborted render that settled in 60 ms against a budget of 50 ms (`test/node-services/renderWorker.test.ts`). The budget is unchanged and the two runs were not redone.

**Not explained.**

- `open-at-line` (seen once on Linux CI): the `open-at-line` step passed in 37 of 37 launches, with part 1 cut to `setup`, `preview-smoke`, `open-at-line` and `review-comments`, no added load. Not tried: Linux, the full order of part 1, added load.
- Requirements home: the test file passed 8 of 8 whole runs, 5 with 32 and 3 with 64 added busy processes.
- Rendered Studio webview: 1 failure in 20 launches of part 2 without `real-input`. At the 5 s deadline the host reported the render ready and the webview not ready, and the webview frame was visible with no content frame: the page had not loaded or reported. Why is unknown. It is not shown that this is the same step as the one first seen, or the same fault as `open-at-line`.
- Review comments `EBUSY`: 9 of 37 launches, always on the first write after the save. The file opened again 0 to 28 ms after the failure. Neither Windows Restart Manager nor a watch of open handles named the holder; both do name a process that holds the file on purpose. Process Monitor and ETW, which need administrator rights, were not tried. **This step still fails on this machine.**

## Changes

- `test/site/videoGallery.browser.test.ts`: wait for the playback position to move.
- `test/session/toolbarReq.requirements.test.ts`: hold the search until both requests have asked for it.
- `test/host/lifeReq.requirements.test.ts`: wait for the page of the returned source.

## Impacts

No visual change: only tests change. Developers should see three fewer intermittent failures.

## Blast radius

Test files only; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] Changed tests: each fails on the previous test code under the forced delay and passes after
- [x] Requirements: no behaviour change
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` pass, `just ci-viewer-graph` pass (25 tests, 0 skipped), `just preflight` pass on Windows (static and security stages)
- [x] Review at 200aedf
- [x] CI green at 200aedf: the Windows static job was run again once, after its runner stopped partway with no log

## Autonomous decisions

- A failure whose cause is not proven got no change at all, not even extra diagnostics in its timeout message.
- The two `just check` failures that need an overloaded machine are left as they are, with limits unchanged.

## Known gaps

- Four failures above, including the review comments one, are still unexplained, and that step still fails on the Windows machine used here.
- `just check` can still fail with 64 added busy processes, or when two runs share the machine.
- Seen once in 20 launches while reproducing, not investigated: "1 fixture folder(s) not removed: EPERM" after a passing preview editing step.
- Found while reading, not changed: one case of `test/build/integrationRunEnd.test.ts` passes a made-up process id (4242) to a function that really kills it, so it could kill an unrelated process.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
