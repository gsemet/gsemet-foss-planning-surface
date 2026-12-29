## Summary

In a large document with comment threads, Studio blocked VS Code's shared extension thread while it listed the threads or worked out where a new comment goes, so every extension waited. That work now runs in the render worker. Threads, the text written to the file, messages and refusals stay the same.

The gain is a free editor. A shorter wait after Save is not claimed.

## Deliverables

One Save of a comment, before and after:

```mermaid
sequenceDiagram
  participant P as Page
  participant H as Extension host
  participant W as Render worker
  Note over H: before: the host parses and renders, everything waits
  P->>H: create comment
  H->>H: read threads, plan, check placement
  H->>P: thread change
  Note over H,W: after
  P->>H: create comment
  H->>W: one comment job
  Note over H: host is free
  W-->>H: planned edit and page update
  H->>H: check the document is unchanged, apply
  H->>P: thread change
```

Measured before the last rebase, on one shared, loaded machine (medians of 3), a 2 MB document with 400 threads stored in the Markdown, host calls in Node (no real VS Code window):

| | Wall time before / after | Longest host block before / after |
| --- | --- | --- |
| Listing the threads | 3179 / 1647 ms | 3179 / 23 ms |
| Creating a comment | 4449 / 3059 ms | 4449 / 31 ms |

A new test on the previous code shows the host blocked for 2164 of the 2164 ms of a listing; with the worker it was blocked for 31 of 438 ms.

In a replica of one Save with the page in headless Chromium (the run after the change used the worker: 3 jobs, no fallback), the longest host block was 3115 to 6943 ms before and 250 to 825 ms after; the remaining blocks come from the measuring script's own polling loop. The total time of a Save varied widely with load, and the first comment was slower in that replica.

In a real VS Code window (`just perf-campaign --document 2m`, comment and thread journeys, threads in the comments file, at 95ea213 on a loaded machine where every launch was noisy), no median was more than 5 % above the base: Save to highlight 3469 ms before and 3622 ms after, first thread action to reply shown 4559 ms before and 3727 ms after.

## Changes

- The preview renderer port gains two jobs beside rendering: read the threads of a text, and plan a comment on it. The VS Code worker, the web worker and the shared web worker carry them.
- The comment planners moved from `src/session/features/` to `src/core/comments/`, so the worker can run them. Planning is one job, including the check of the placement.
- The host keeps the last four thread reads by exact text. Edits are still applied on the host, after the check that the document has not changed.
- A person's action runs before a waiting render, and a render before a waiting listing. A listing whose text is out of date is dropped.
- When no worker can run, the same work runs on the host, with the same result. Marker repair on file save stays on the host.
- Fixed in passing: a quadratic scan that hung on a 2 MB document while placing a passage comment. It was never released.

Existing tests changed only for moved imports or new arguments, with no assertion changed:

- `test/session/threadChangeFixture.ts`: a new `previewRenderer` option.
- `test/session/hiddenComments.test.ts`: builds the placement input with the new function.
- `test/page/imageFramesInChromium.test.ts` and `test/page/threadCreateInChromium.test.ts`: planners imported from `src/core/comments/`.
- `test/node-services/renderWorker.test.ts`: the stub worker also answers comment jobs.

## Impacts

No visual change: the same threads, comment boxes and messages; only the thread that does the work changes.

- A Save can now wait for a render already running in the worker.
- The person can type while a comment is planned. Each edit plans again, up to three attempts, then the existing "document changed" message appears.
- If the worker dies during a comment job, in VS Code or in the web Studio, the action fails with its message, as a render does, and that job is not retried on another thread. After three such deaths in a row, VS Code does the work on its shared extension thread.

## Blast radius

Grade: 2. All comment actions and the worker protocols change; no file format or setting changes. A revert restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at 95ea213 (55bce02 only extends one existing test): every step passed except one unit test (9067 passed, 1 failed, 94 skipped): the test-runner time limit test, which this change does not touch, failed on the loaded machine and passed alone (6 of 6)
- [x] Review: approved; the last test-only change, committed as 55bce02, was reviewed too
- [x] CI green at 55bce02, with the real VS Code jobs of run 52431991511 (one toolbar scenario timed out once and passed when rerun)

## Autonomous decisions

- The web Studio keeps no fallback on the page's thread when its worker fails, to behave as rendering does.

## Human decisions

- Moving the work to the render worker is enough; shortening the wait after Save is not part of this change.

## Known gaps

- With two web Studio instances sharing one worker, a listing already sent to the worker is not overtaken by that instance's later action or render, which then waits longer. Nothing is lost.

## Internal references

CR-728 comment-threads-off-the-host-thread.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
