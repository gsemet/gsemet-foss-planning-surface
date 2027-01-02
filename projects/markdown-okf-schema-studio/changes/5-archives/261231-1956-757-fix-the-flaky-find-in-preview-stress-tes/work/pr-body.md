## Summary

The find-in-preview scenario of the stress job failed now and then with "Frame was detached", which blocks a release tag. The cause is in the test: a webview can replace its frame just after a preview opens, and the test kept a frame from one step to the next. Its wait helper also rethrew that error instead of polling again.

## Deliverables

| Step of the scenario | Before | After |
| --- | --- | --- |
| Wait for a page state | A detached frame ended the test | The wait polls again until its deadline, and a timeout names the last frame error |
| Read or action on the preview | Frame held across steps | Live frame resolved for each step, again when it was replaced |
| Timeout diagnostics | No page load count | `htmlAssignments` printed |

No scenario, round, assertion or timeout is skipped or removed.

## Changes

- `test/integration/findInPreview.test.ts`: `waitFor` retries on frame errors only and throws any other error at once; `onLiveFrame` wraps each read and action outside a wait; `setEditMode` replaces three copies of the toggle step.

## Impacts

No visual change. No product change.

## Blast radius

One integration test file; a plain `git revert` restores it.

Grade: 1

## Test plan

- [ ] New or changed tests (they fail on the previous code): the failure is intermittent and seen on CI only, so it was not reproduced locally
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed at 9201ec0
- [x] Review: approved, committed as 9201ec0
- [x] CI green at 9201ec0

Known gaps:
- The fix was not run in a real VS Code window, and the `stress` job does not run on pull requests: the proof is the heavy run of `main` before the version commit.
- What replaces the frame is not proven. A replacement between an input the old page already took and its effect can still end red; an input sent again on the fresh page can also let the run pass.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
