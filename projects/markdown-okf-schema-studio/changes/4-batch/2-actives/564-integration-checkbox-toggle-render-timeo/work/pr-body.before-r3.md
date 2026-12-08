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
    Note over T,P: Before
    H->>P: send the render (page still loading)
    H-->>T: host render ready
    T->>P: look for the frame (gives up after 10 s)
    Note over T,P: After
    H->>P: send the render
    P-->>H: previewReady
    H-->>T: page shows the current render
    T->>P: look for the frame
```

| First render wait | Before | After |
| --- | --- | --- |
| Condition | host render ready, with checkboxes | the same, and the page reported ready for it |
| Bound | 10 s | 30 s |
| On timeout | no host state | phase, status, versions, request ids, page readiness, HTML assignments, panel state |

## Changes

- The checkbox step waits for `webviewReady` and `shownRequestId === requestId` on all four of its
  render waits. The three later renders are in-place content patches; the page reports ready for
  those too, checked in the code and passed in the 30 CI rounds at 46d9340.
- A new build test fails if the step goes back to waiting for the host only.
- The requirement of the checkbox toggle no longer lists this flake as a known issue; its
  verification notes say what the wait does and what is still unknown.

Two failures were on record:

- CI run 43079731969: the step hung 180 s in the lookup of the preview frame. Each browser call of
  that lookup is now time-limited (the step has used the bounded lookup since commit `e05f0b51`),
  so that hang cannot recur as such.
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
      `just requirements-update`. Its sources, none changed: `src/session/features/blockEdits.ts`,
      `src/session/features/frontmatter.ts`, `src/session/features/sourceEdits.ts`. Its tests
      changed here: `test/integration/checkboxToggle.test.ts` (carries the markers) and
      `test/build/checkboxToggleRenderWait.test.ts` (new, listed as a verification method).
- [x] Changelog: No user-facing change
- [x] Local gates: `just preflight` passes on Windows at 46d9340 (`just check`, all 15 steps, and
      the security stage); an earlier run had one timing failure in an untouched render worker test
- [x] Review: independent review approved at 46d9340
- [ ] CI green: at 46d9340 the heavy run is green on its first attempt, with 30 of 30 rounds of the
      step alone and the three integration jobs; the pull request run is red in `viewer-graph`
      (three attempts), on a site layout test this change does not touch

## Known gaps

- A page that takes more than 30 s to start would still fail the step; the failure now reports the
  host state.
- The cause of the slow page start is not established.
- The new build test checks the two page conditions of the wait and that the step no longer uses
  the host-only wait; it does not check the 30 s and 10 s bounds that the requirement note states.
- The `viewer-graph` job of the pull request is red: the test of the README picture table times out
  loading its page, while the same job passed at the same commit in the heavy run.
- The local gate ran on Windows only, where the real-window stages are skipped.

## Autonomous decisions

- Only the checkbox step is fixed; the shared host-only render wait that other steps use is left
  for a later change.
- The first render wait gets 30 s, as the acceptance tests do; the later waits keep 10 s.
- No timing log of the page load is added.
- 30 rounds of the step alone are the proof on CI.
- The known issue of the requirement is closed in this change, on condition that those rounds pass.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
