## Summary

The `integration (1)` job failed on `main` twice in a row, on two different steps. Both are races in the tests themselves, not a defect of the product or of the latest edit-action change (#937).

## Deliverables

```mermaid
sequenceDiagram
    participant T as stock-coexistence step
    participant S as side preview
    participant R as shared renders
    participant N as Open With preview
    T->>S: show preview-other.md in an editor
    S->>R: render, no delay
    T->>N: set a 2 s delay, Open With the same document
    N->>R: join the finished render (250 ms window)
    R-->>N: ready at once, the delay is never applied
```

The delayed preview now opens `preview-delayed.md`, a document no other preview renders, so it cannot join another render.

In `tall-block-scroll`, the webview replaced a frame between finding it and reading it, which failed the step with `locator.getAttribute: Frame was detached`. The test now waits for the page of the current render of the opened document, and its waits treat a replaced frame as "not yet", within the same deadlines.

## Changes

- `test/integration/stockCoexistence.test.ts` and the new fixture `preview-delayed.md`.
- `test/shared/replacedFrame.ts`: the replaced-frame tolerant wait, moved out of `findInPreview.test.ts` and now used by `tallBlockScroll.test.ts` too. Any other error still throws; no timeout or retry changes.
- `test/build/replacedFrame.test.ts`: unit test of that helper.

## Impacts

No user-facing change; tests only.

## Blast radius

Grade: 1. Integration tests only; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests: unit tests of the helper pass; both fixed steps pass in all-integration-parts heavy CI at 49dd731
- [x] Requirements: no behaviour change
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` passed at 49dd731
- [x] Review: approved, committed as 49dd731
- [x] CI green: pull request checks at 49dd731

## Known gaps

- **UNVERIFIED:** neither race was reproduced; the cause comes from the failed job logs and the code.
- **UNVERIFIED:** the `integration (1)` job on `main`'s push CI, which only exists after the merge.
- One nested wait in `tall-block-scroll` can last about twice as long, only while frames keep being replaced.
- **UNVERIFIED:** which webview frame was replaced in `tall-block-scroll`.
- The later reads of `tall-block-scroll` still use the frame held after the preview opened; a replacement at that point would still fail the step.

## Internal references

CR-766. Failed runs: 53152590336 (attempts 1 and 2, at e4756f3cd), 53135000943 (the same `stock-coexistence` message at 8ac1a7054, before #937). Green: 53146622444 (25884c7ae), and a heavy run at e4756f3cd, 53155451137, all integration parts (the failures are intermittent). Heavy run at 49dd731: 53158666546 (integration (1), (2), (3) passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
