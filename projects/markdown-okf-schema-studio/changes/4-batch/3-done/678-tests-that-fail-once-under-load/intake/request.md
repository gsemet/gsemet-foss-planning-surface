# Tests that fail once under load

Reported by the Foreman of batch-16 (CR-675 hand-back, 2026-12-24). On the Windows machine, with other
full runs going on, local `just preflight` of CR-675 never passed: unit tests failed one at a time out
of 8252, and each passes alone. The pull request was handed back on a green CI instead.

Each of these failed once under load and passed alone:

- `editLineEndings`: autosave, then final save
- `renderWorker`: abort
- `lifeReq`: rename of a dependency
- highlight: registered grammar
- `browserRenderWorker`: in process
- `webStudio`: `setText`
- `commentInContainerInChromium`: image alone in a list item

Also seen:

- On CI (run 51473419657, attempt 2, head cc2e3a2b, visual job), the breakout test "a file name does
  not widen its code block" timed out in `page.waitForFunction`; CR-669 does not edit it.

- gitleaks reported missing once in a first `just preflight` run, and passed in the second.
- `out/test/build/checkMarkers.test.js` failed once on CI (run 51446332533 on 7d73b50, job `static`,
  "test failed", no inner assertion) and passed on rerun.

Nothing was diagnosed: the cause (load, timing bound, or a real race) is not known.
