## Summary

One real-window test, the replay of "the link hint ignores the document folder", writes a link target file and opens the preview right away. The extension learns of the new file only through its file watcher, and nothing renders the preview again when that event arrives, so a late event would leave the link unresolved until the test times out. No such failure has been seen; this closes the risk before it turns into a flaky CI job.

## Deliverables

The test now refreshes the preview, at most once a second, while the link is still unresolved.

```mermaid
sequenceDiagram
    participant T as Test
    participant P as Preview
    participant W as File watcher
    T->>T: write the link target file
    T->>P: open the preview
    P-->>T: link unresolved (index is stale)
    W->>P: late create event (index invalidated, no render)
    Note over T,P: before: the test waits until it times out
    T->>P: after: refresh preview (at most once a second)
    P-->>T: link resolved
```

## Changes

- `test/integration/realInput/qa210Replays.ts`: while the `related` link is missing, the wait runs the extension's "refresh preview" command, at most once a second. The wait's message says why, and a comment states the race.
- No product code changes.

## Impacts

No visual change: only a test changes.

## Blast radius

One real-window test; a plain `git revert` restores it.

Grade: 1

## Test plan

- [x] New or changed tests (they fail on the previous code). Proof with a temporary, uncommitted patch that delays the watcher's index invalidation by 3 s, and that first fills the index without the target (wait 5 s, open the preview, wait for the `related` row, close it). The run is `STUDIO_REAL_INPUT_SCENARIO=qa210-replays npm run test:integration -- --trusted-only`:
  - delay patch, previous test at a6209bf: `failed: real-input/qa210-replays: Timed out waiting for the table to resolve the related target.` (exit 1)
  - delay patch, new test at 2b2fa2a: `passed: real-input/qa210-replays (81523 ms)` (exit 0)
  - no patch, new test at 2b2fa2a: `passed: real-input/qa210-replays (19128 ms)` (exit 0)
  - same preparation without the delay, previous test at a6209bf: passes, so the delay alone causes the failure.
- [x] Requirements: no behaviour change; `just requirements-update` changes no file at 2b2fa2a.
- [x] Changelog: no user-facing change at 2b2fa2a.
- [x] Local gates: `just preflight` passes on Windows at 2b2fa2a (its static and security stages; security scan with 0 blocking findings, 43 plugin manifest tests passed).
- [x] Review: passed at 2b2fa2a.
- [x] CI green at 2b2fa2a: `static`, `static-windows`, `security`, `viewer-graph`, `visual-scope` and `checks` pass. The visual and real VS Code jobs are skipped on this pull request, so they prove nothing about it.

## Autonomous decisions

- The wait refreshes the preview instead of waiting for the file-watcher event: a test-side watcher cannot tell that the extension's listener has run.
- The 3 s delay used as proof is a temporary patch, not a committed test hook, so no product code changes.
- A preview that does not update when a link target is created outside the editor is left as it is; it is product behaviour, outside this test fix.

## Known gaps

- The pull request checks do not run the real VS Code jobs, so the full replay sequence that contains this test runs on the push to `main`. Locally only the group `qa210-replays` ran.
- A simpler priming of the index (open the preview, wait for the first render, close it) did not make the previous test fail under the delay; the longer preparation above was needed.
- The one-second spacing counts from the start of a refresh, so after a refresh slower than that, the next one can follow at once.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
