## Summary

The real-window integration step that clicks a checkbox in the preview failed now and then on CI,
and a rerun passed. It waited for the extension host to finish its render, which says nothing about
whether the preview page had loaded and shown it. The step now waits for the page itself.

## Deliverables

```mermaid
sequenceDiagram
    participant T as Integration step
    participant H as Extension host
    participant P as Preview page
    H-->>T: before: render ready
    T->>P: before: look for the frame (10 s)
    H->>P: send the render
    P-->>H: after: previewReady
    H-->>T: after: page shows the current render
    T->>P: after: look for the frame
```

| First render wait | Before | After |
| --- | --- | --- |
| Condition | host render ready, with checkboxes | the same, and the page reported ready for it |
| Bound | 10 s | 30 s |
| On timeout | no host state | phase, status, versions, request ids, page readiness, HTML assignments, panel state |

## Changes

- The checkbox step waits for `webviewReady` and `shownRequestId === requestId` on all four of its
  render waits. The three later renders are in-place content patches; the page reports ready for
  those too, checked in the code and in a local VS Code window.
- A new build test fails if the step goes back to waiting for the host only.
- The requirement of the checkbox toggle no longer lists this flake as a known issue; its
  verification notes say what the wait does and what is still unknown.

Two failures were on record:

- CI run 43079731969: the step hung 180 s in the lookup of the preview frame. Each browser call of
  that lookup is now time-limited (commit `fef0731e`), so that hang cannot recur as such.
- CI run 47280337900: the host's render was ready but the page had not started 10 s later. The step
  now waits up to 30 s for the page before it looks for the frame.

Why that page was slow to start is not known.

## Impacts

No visual change: only tests and requirement notes change.

## Blast radius

Grade: 1. One integration step and its notes; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code): the new build test failed on the
      unchanged step with `the render wait asks that the page reported ready`.
- [x] Requirements: SwRS-MDOKFSTUDIO-BLOCK-058 notes updated, markers unchanged,
      `just requirements-update`
- [x] Changelog: No user-facing change
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green: including a heavy run with 30 rounds of the step alone

## Known gaps

- A page that takes more than 30 s to start would still fail the step; the failure now reports the
  host state.
- The cause of the slow page start is not established.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
