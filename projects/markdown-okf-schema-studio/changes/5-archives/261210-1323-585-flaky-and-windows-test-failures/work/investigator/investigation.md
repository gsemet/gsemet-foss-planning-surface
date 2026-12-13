# CR-585 investigation

Read at 9e20055e (= origin/main, clean). Nothing was built or run: `just dev` has not run in the
worktree. Causes come from the code and from recorded logs. Paths are repo-relative.

## Summary

| # | Failure | Cause | Proposed |
|---|---------|-------|----------|
| 1 | open-at-line, tab not ready | unknown | reproduce, else record |
| 2a | video gallery "the picture moves" | proven: fixed 500 ms wait | fix the test |
| 2b | requirements home, 30 s | unknown (load) | reproduce, else record |
| 3 | integrationRunEnd, two tests | real process list; fixed by 970f3d09 (CR-568) | record only |
| 4a | one search per wikilink name | proven by the log: test timing | fix the test |
| 4b | missing source comes back | proven by the log: fixed turn budget | fix the test |
| 5a | outside-root link, real-input first block | fixed by 970f3d09 (CR-568) | record only |
| 5b | stepLinkTooltips, webview wait | unknown | reproduce, else record |
| 6a | `just check` under 64 busy processes | oversubscribed machine | question 2 |
| 6b | review-comments EBUSY | holder of the file unknown | reproduce, name the holder |

## Smallest change

Test files only, no product code, no SwRS text, markers stay on their tests:

1. `test/site/videoGallery.browser.test.ts` (2a).
2. `test/session/toolbarReq.requirements.test.ts` (4a).
3. `test/host/lifeReq.requirements.test.ts` (4b).
4. `test/integration/reviewComments.test.ts` (6b), only once the holder of the file is known.

Everything else gets a written record. `just requirements-update` after the edits (AGENTS.md).

## 1. open-at-line: active Studio tab not ready

Paths: `test/integration/openAtLine.test.ts`, `openAtLineHelpers.ts` (`pageMarks`, `withAssociation`);
`src/host-vscode/testHooks.ts` (`activePreview`, `webviewReady`); `src/session/previewManager.ts`
(`active`, `matchesCurrent`); `src/session/pageMessages.ts` (`handlePageState`);
`src/session/features/rendering.ts` (`showPreview`, `onReady`). The two test files are unchanged
since 0577cef.

Evidence (run 47771371770, attempt 1, job 146468499278): STEP start 07:24:31.976, failed
07:25:04.331 after 32391 ms, stack `openAtLine.test.js:74:26`. That line is the first `pageMarks`
call, the plain opening of `plain.md` ("a plain opening has no marker"). The Studio tab existed;
the host did not reach `phase === "ready" && webviewReady` within 30 s. The artifact holds no
screenshot and no state, so which half was false is not known.

Candidates, none proven: the webview never loaded or never reported; its ready report was dropped
by the `handlePageState` gate. `showPreview` sets `preview.stage` before it assigns the HTML, so
that order is not a race.

Reproduce: compile and bundle, then in the compiled `out/test/shared/trustedParts.js` only, cut
part 1 after `open-at-line` (or list that step several times), and run
`node out/test/integration/run-tests.js --part 1` about 20 times, one window at a time. If it
fails, print `phase`, `webviewReady`, `requestId` in the compiled helper. Otherwise record and
change nothing.

## 2a. Video gallery: "the picture moves"

`test/site/videoGallery.browser.test.ts`: `clickPicture` is `click(); waitForTimeout(500)`, line
148 then reads `currentTime > 0`. The assertion before it (`paused: false`, events `play`) had
passed, so playback was requested and no frame had advanced 500 ms later.

Force: delay the `.webm` response in `serve()` by 1 s or more. Expect line 147 to pass and line 148
to fail.

Fix: before line 148, wait for the condition (`page.waitForFunction` on `currentTime > 0`); keep
the assertion. No longer fixed sleep.

Latent, not reported: the fixture clip lasts 2 s and three clicks wait 500 ms each, so a very slow
machine could reach the end of the clip before the pause click.

## 2b. Requirements home: 30 s

`test/site/siteLayout.browser.test.ts`, "the requirements home shows ten cards in two rows of five"
(line 296), `page.goto(..., { waitUntil: "networkidle" })` in `withSite`. b888082f (2026-12-08
13:04+01:00) already aborts every request to another origin; whether the observation was made with
or without it is not known. Nothing else in the code points to a cause.

Reproduce: run that file alone, repeatedly, with the CPU saturated (CR-568
`work/scratch/load-check.ps1` and `load-targeted.ps1`, not read here; stop its processes by pid).
Record and change nothing unless the failure names a cause.

## 3. integrationRunEnd: two CR-550 tests

`test/build/integrationRunEnd.test.ts` (`watched`), `test/shared/launchWatchdog.ts`,
`test/shared/hangDump.ts`. Exactly two tests use `watched`. Before 970f3d09 it read the machine's
process list, whose Windows limit (60 s) is above the 20 s the fake launch lasts: when the dump
takes longer, the launch resolves first and the "lost" and "timeout" assertions fail. CR-564 saw
the failure at 63e54cb, in the night of 2026-12-08, before 970f3d09 (authored 12:10, on main
16:20+01:00), which passes `listProcesses: async () => []`. The original failure output was not
kept.

Already covered. Check once: in the compiled test, make `listProcesses` take 25 s and expect both
tests to fail; as committed, repeat the file and expect it to pass. Change nothing.

## 4a. One search per wikilink name

`test/session/toolbarReq.requirements.test.ts` (line 609), `src/session/features/links.ts`
(`discoveries` map), `src/session/previewNavigator.ts` (`resolvePreviewNavigation`: real
`realpath` calls before `discover`).

Evidence: CR-566 `work/preflight-bc4ec7e.log`: "a request after the search ended runs a new one",
`3 !== 2`. The earlier assertion (1 search) had passed. A third search is only possible if the
second request reached `discover` after the first search was released and removed from the map: its
disk calls ran more than the 30 ms of `settle()` behind the first request's. The product kept its
contract; the test assumed the timing.

Force: delay the second request's first `realpath` by 100 ms (the navigator holds `host.files`);
expect the same `3 !== 2`.

Fix: wrap `f.manager.navigator.resolvePreviewNavigation` in the test so that its `discover`
callback counts calls, and release the gate only once both requests have called it. No sleep left
before the "one search" assertion.

## 4b. Missing source that comes back

`test/host/lifeReq.requirements.test.ts` (line 130), `test/host/lifeReqHarness.ts` (`advance`,
`until`), `src/session/sessionFactory.ts` (`onDidCreate`), `src/session/hostEvents.ts`
(`recoverMissingSource`).

Evidence: CR-566 `work/preflight2-bc4ec7e.log`: the HTML at the assertion was the "Preview pending"
status page. The recovery render had started and had not finished. `advance(300)` is a fixed budget
(30 steps of 20 event-loop turns plus 200 turns, each one `stat`), not a wait for the render.

Force: delay the render's file reads (or `host.previewRenderer`) by about 2 s; expect the pending
page and the same message.

Fix: keep `advance(300)` (it fires the timers), then `await studio.until(...)` on `/Returned
text\./` before the two assertions. `renderDone` already waits this way, and `followTo` in the same
file (4ff1faab) does too. `until` has its own 30 s limit; no limit is raised.

## 5. Local Windows failures seen by CR-567 (its `work/coder/r1.md`)

- preview-editing "outside-root document-relative link", 4 of 4: drive-letter case, fixed by
  970f3d09 (CR-568 `work/verify.md` C1, C3).
- real-input "first block to reach the buffer": fixed by 970f3d09 (C4).
- preview-editing, once, `stepLinkTooltips`: "Timed out waiting for the rendered Studio webview."
  Not covered by CR-568. The message is `previewFrame` (`test/integration/previewEditingHelpers.ts`),
  a 5 s deadline for a frame whose nonce, document id, version and request id all match the host's.
  Which one did not match is unknown. The step passed in CR-568's later part 2 runs.

Reproduce 5b: `--part 2` repeated, `real-input` left out of the compiled list. On failure, print the
frames' attributes against the host values in the compiled helper. Else record, change nothing.

## 6a. `just check` under load

CR-568 `work/verify.md` (claim C10 not met, accepted by the Chief of Staff, not by the owner): with
64 busy processes on 16 CPUs, six `test_check_runner.py` tests exceed 600 s, three
`test_visual_scope.py` tests 120 s, one watchdog test, three speed budgets, and requirements-lint
exits -1073741502 (a Windows process could not initialise). Every single whole check without added
load passed. Making this pass needs larger limits or a lighter run (question 2). Already reproduced
by CR-568; no need to spend the two hours again unless the owner wants it.

## 6b. review-comments EBUSY

`test/integration/reviewComments.test.ts`, step `review-comments` (part 1). CR-568
`work/verifier/integration-part1-dc066d7.log`: `fs.writeFileSync` EBUSY on `review.md`, compiled
line 132, which maps (by offset) to the write at line 113, right after `document.save()`. Seen in
2 of 4 runs; not run on the base; Linux CI passes.

Likely, not proven: another process still holds the just-saved file without sharing writes (virus
scanner, indexer or VS Code itself).

Reproduce: `--part 1` repeated (compiled list cut after `review-comments`). In the compiled test, on
EBUSY, list the holders of the file (Windows Restart Manager, `RmGetList`, needs no administrator)
before rethrowing. With a named holder, the fix is a write that retries on EBUSY only, with that
proof. Without it, record and change nothing.

## Risks

- No size or value that other code derives from changes: the 500 ms and `advance(300)` stay.
- 4a's wrapper depends on `discover` being the fourth argument; the compiler checks it.
- Integration runs open real windows on this machine, need an unlocked screen, and share it with
  the other worktrees' runs.
- `just preflight` on Windows skips viewer-graph and integration: 2a needs `just ci-viewer-graph`;
  a change for 6b needs the heavy CI run (pushed branch).
- Outside this CR, worth filing: the "timeout" case of `integrationRunEnd.test.ts` passes the made-up
  root pid 4242 to `killProcessTree`, which really calls `process.kill(4242, "SIGKILL")`. It can
  kill an unrelated process of the machine that runs the tests.

## Questions for the user

1. For a failure that does not reproduce (1, 2b, 5b), may the change add only diagnostics to the
   timeout message (for example `phase` and `webviewReady`), so the next occurrence names its cause?
   Default, as tests-Q2 reads: no, record only.
2. 6a: is "cause: four busy processes per CPU; limits unchanged" an accepted written record?
   Default: yes, change nothing.

## Evidence plan

- Kind: test-only reliability fix. No product behaviour and nothing visual: no screenshot.
- Setup: `just dev` first. Every forcing edit goes in compiled `out/` files only; `just compile`
  restores them.
- For 2a, 4a, 4b: on the unchanged test, the forced delay above gives the reported message (before);
  the fixed test passes with the same delay (after); then unforced repeats of each file (20).
  Commands: `node scripts/node-test.mjs <label> out/test/<file>.test.js`.
- For 3: forced 25 s process list fails both tests; the committed file passes repeats.
- For 5a: cite CR-568's logs; one part 2 run here if it is run for 5b anyway.
- For 1, 2b, 5b, 6b: command, number of runs, load, result. For 6b the holder list.
- Gates: `just preflight` log, `just ci-viewer-graph` log, heavy CI run if an integration file
  changes.
- Cannot be shown: that the original once-only failures happened exactly as forced (4a and 4b have
  the log's state, 2a the assertion order), nor that an unreproduced failure is gone.
